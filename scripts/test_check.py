import unittest

from check import Scan, srcset_urls


class ScanUrls(unittest.TestCase):
    def test_source_and_img_srcset_are_collected(self):
        scan = Scan()
        scan.feed('<picture><source srcset="/a.avif 960w"><img src="/a.jpg" srcset="/a.jpg 960w, /b.jpg 1600w"></picture>')
        self.assertEqual(scan.urls, ["/a.avif", "/a.jpg", "/a.jpg", "/b.jpg"])


class SrcsetUrls(unittest.TestCase):
    def test_width_candidates(self):
        self.assertEqual(srcset_urls("/a-960.avif 960w, /a-1600.avif 1600w"), ["/a-960.avif", "/a-1600.avif"])

    def test_density_and_bare_candidates(self):
        self.assertEqual(srcset_urls("/a.jpg, /a@2x.jpg 2x"), ["/a.jpg", "/a@2x.jpg"])

    def test_extra_whitespace_and_trailing_comma(self):
        self.assertEqual(srcset_urls("  /a.jpg   1x ,\n  /b.jpg 2x ,"), ["/a.jpg", "/b.jpg"])

    def test_missing_or_empty(self):
        self.assertEqual(srcset_urls(None), [])
        self.assertEqual(srcset_urls(""), [])


if __name__ == "__main__":
    unittest.main()
