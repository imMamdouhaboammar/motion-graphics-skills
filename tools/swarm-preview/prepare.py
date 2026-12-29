#!/usr/bin/env python3
"""Build a local, portable replay from an existing render and HTML composition."""
import argparse, base64, json, math, pathlib, re, shutil, subprocess
from html.parser import HTMLParser
from array import array
ROOT=pathlib.Path(__file__).resolve().parent
class Parser(HTMLParser):
 def __init__(self): super().__init__(); self.rows=[]
 def handle_starttag(self,tag,attrs):
  a=dict(attrs)
  if 'data-duration' in a: self.rows.append((tag,a,self.getpos()[0],self.get_starttag_text()))
def extract(source):
 p=Parser();p.feed(source)
 roots=[r for r in p.rows if 'data-composition-id' in r[1]]
 if not roots: raise ValueError('No data-composition-id found; supply --manifest for other formats')
 root=next((r for r in roots if r[1]['data-composition-id']=='main'),roots[0])
 def num(v):
  v=float(v)
  if not math.isfinite(v):raise ValueError('Nonfinite timestamp')
  return v
 dur=num(root[1]['data-duration']); rows=[]
 for tag,a,line,code in p.rows:
  if 'data-composition-id' in a or 'data-start' not in a:continue
  start=num(a['data-start']);end=start+num(a['data-duration'])
  if start<0 or end<=start or end>dur+.001:raise ValueError('Invalid clip bounds: '+str(a))
  track=int(a.get('data-track-index','0'))
  rows.append({'name':a.get('id') or a.get('data-composition-src') or tag,'start':start,'end':min(end,dur),'track':track,'kind':'audio' if tag=='audio' else 'visual','line':line,'code':code,'scene':'scene' in a.get('class','').split()})
 candidates=[r for r in rows if r['scene'] and r['kind']=='visual']
 if not candidates:raise ValueError('No explicit .scene clips; supply --manifest')
 first=min(r['track'] for r in candidates)
 scenes=sorted((r for r in candidates if r['track']==first),key=lambda r:r['start'])
 if any(a['end']>b['start']+1e-6 for a,b in zip(scenes,scenes[1:])):raise ValueError('Scene overlap; supply explicit manifest for parallel compositions')
 return {'name':'Composition','duration':dur,'width':int(root[1].get('data-width',1080)),'height':int(root[1].get('data-height',1920)),'scenes':scenes,'clips':[r for r in rows if r not in scenes],'source':source.splitlines()[:6000]}
def command(args):return subprocess.run(args,check=True,stdout=subprocess.PIPE,stderr=subprocess.PIPE).stdout
def probe(media):
 d=json.loads(command(['ffprobe','-v','error','-show_streams','-show_format','-of','json',str(media)]))
 v=next(x for x in d['streams'] if x['codec_type']=='video')
 n,z=map(float,v['avg_frame_rate'].split('/'));return float(d['format']['duration']),n/z,int(v['width']),int(v['height']),any(x['codec_type']=='audio' for x in d['streams'])
def thumb(media,t):
 data=command(['ffmpeg','-v','error','-ss',str(t),'-i',str(media),'-frames:v','1','-vf','scale=240:136:force_original_aspect_ratio=increase,crop=240:136','-threads','1','-f','image2pipe','-vcodec','mjpeg','-q:v','5','-'])
 return 'data:image/jpeg;base64,'+base64.b64encode(data).decode() if data else ''
def waveform(media,duration):
 raw=command(['ffmpeg','-v','error','-i',str(media),'-vn','-ac','1','-ar','8000','-t',str(duration),'-f','s16le','-'])
 samples=array('h');samples.frombytes(raw);bins=900;size=max(1,math.ceil(len(samples)/bins));return [round(max((abs(v) for v in samples[i:i+size]),default=0)/32768,3) for i in range(0,len(samples),size)]
def prepare(media,output,source=None,manifest=None):
 duration,fps,w,h,audio=probe(media)
 if manifest: m=json.loads(manifest.read_text())
 elif source:m=extract(source.read_text());m['name']=source.resolve().parent.name.replace('-',' ').title()
 else:m={'name':media.stem,'duration':duration,'scenes':[{'name':'Full render','start':0,'end':duration}],'clips':[],'source':[]}
 if abs(float(m['duration'])-duration)>max(.12,2/fps):raise ValueError(f'Scene duration {m["duration"]} != render {duration:.3f}')
 if not m['scenes']:raise ValueError('Manifest must have at least one scene')
 last=0
 for s in m['scenes']:
  start,end=float(s['start']),float(s['end'])
  if not all(map(math.isfinite,[start,end])) or start<last-1e-6 or end<=start or end>float(m['duration'])+.001:raise ValueError('Invalid scene bounds')
  last=end
  s['thumbs']=[thumb(media,start+(end-start)*k) for k in (.12,.5,.85)]
 for clip in m.get('clips',[]):
  a,b=float(clip['start']),float(clip['end'])
  if not all(map(math.isfinite,[a,b])) or a<0 or b<=a or b>float(m['duration'])+.001:raise ValueError('Invalid clip bounds')
  clip.update(start=a,end=b)
 m.update(fps=round(fps,6),width=w,height=h,wave=waveform(media,duration) if audio else [],hasAudio=audio)
 output.mkdir(parents=True,exist_ok=True)
 dest=output/('render'+media.suffix.lower())
 if media.resolve()!=dest.resolve():shutil.copy2(media,dest)
 m['media']=dest.name
 js=json.dumps(m,ensure_ascii=False).replace('<','\\u003c')
 template=(ROOT/'template.html').read_text()
 (output/'Swarm-Preview.html').write_text(template.replace('/*CORE*/',(ROOT/'core.cjs').read_text()).replace('/*MANIFEST*/',js))
 (output/'manifest.json').write_text(json.dumps(m,ensure_ascii=False,indent=2))
 return m
if __name__=='__main__':
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--video',required=True,type=pathlib.Path);p.add_argument('--source',type=pathlib.Path);p.add_argument('--manifest',type=pathlib.Path);p.add_argument('--out',required=True,type=pathlib.Path)
 a=p.parse_args()
 if a.source and a.manifest:p.error('choose --source or --manifest')
 m=prepare(a.video,a.out,a.source,a.manifest);print(f'{len(m["scenes"])} scenes · {len(m.get("clips",[]))} clips · {m["duration"]:.2f}s')
