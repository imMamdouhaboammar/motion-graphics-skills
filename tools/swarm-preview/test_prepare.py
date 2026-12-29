import unittest
from prepare import extract
class TestExtract(unittest.TestCase):
 def test_tracks(self):
  p=extract('<div data-composition-id="main" data-duration="10" data-width="1080" data-height="1920"><div class="scene clip" id="hook" data-start="0" data-duration="4" data-track-index="1"></div><div class="scene clip" id="main" data-start="4" data-duration="6" data-track-index="1"></div><div class="scene clip" id="overlay" data-start="0" data-duration="10" data-track-index="2"></div><audio id="sound" data-start="1" data-duration="2" data-track-index="3"></audio></div>')
  self.assertEqual([(x['name'],x['start'],x['end']) for x in p['scenes']],[('hook',0,4),('main',4,10)])
  self.assertEqual([(x['name'],x['track']) for x in p['clips']],[('overlay',2),('sound',3)])
 def test_overlap(self):
  with self.assertRaises(ValueError): extract('<div data-composition-id="main" data-duration="4"><div class="scene" data-start="0" data-duration="3"></div><div class="scene" data-start="1" data-duration="3"></div></div>')
if __name__=='__main__':unittest.main()
