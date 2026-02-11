import unittest

from naver_hanja_radical import parse_hanja_list


class ParseHanjaListTest(unittest.TestCase):
    def test_extract_unique_hanja_from_anchor_text(self):
        html = """
        <html><body>
          <a href="/entry">水</a>
          <a href="/entry">火</a>
          <a href="/entry">水</a>
        </body></html>
        """

        self.assertEqual(parse_hanja_list(html), ["水", "火"])

    def test_extract_hanja_even_with_nested_tags(self):
        html = """
        <html><body>
          <a href="/entry"><span>木</span></a>
          <a href="/entry"><strong>金</strong></a>
        </body></html>
        """

        self.assertEqual(parse_hanja_list(html), ["木", "金"])


if __name__ == "__main__":
    unittest.main()
