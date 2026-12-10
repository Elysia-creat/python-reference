import sys
import unittest
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

import app as pyref  # noqa: E402
from content import ENTRIES  # noqa: E402
from search import code_preview, highlight, search_entries  # noqa: E402


class ContentTest(unittest.TestCase):
    def test_entry_count(self):
        self.assertGreaterEqual(len(ENTRIES), 50)

    def test_ids_are_unique(self):
        ids = [entry["id"] for entry in ENTRIES]
        self.assertEqual(len(ids), len(set(ids)))

    def test_required_fields_and_values(self):
        required = {
            "id",
            "title",
            "subtitle",
            "category",
            "kind",
            "level",
            "summary",
            "syntax",
            "description",
            "code",
            "output",
            "tags",
        }
        categories = set(pyref.CATEGORIES[1:])
        kinds = set(pyref.KINDS[1:])

        for entry in ENTRIES:
            with self.subTest(entry=entry["id"]):
                self.assertTrue(required <= entry.keys())
                self.assertIn(entry["category"], categories)
                self.assertIn(entry["kind"], kinds)
                self.assertIn(entry["level"], {"基础", "进阶"})
                self.assertTrue(entry["summary"].strip())
                self.assertTrue(entry["code"].strip())
                self.assertTrue(entry["tags"])
                self.assertTrue(entry["description"])

    def test_related_entries_exist(self):
        ids = {entry["id"] for entry in ENTRIES}
        for entry in ENTRIES:
            for related_id in entry.get("related", []):
                with self.subTest(entry=entry["id"], related=related_id):
                    self.assertIn(related_id, ids)

    def test_all_code_examples_compile(self):
        for entry in ENTRIES:
            with self.subTest(entry=entry["id"]):
                compile(entry["code"], f"<{entry['id']}>", "exec")


class SearchTest(unittest.TestCase):
    def test_empty_query_returns_everything(self):
        self.assertEqual(len(search_entries(ENTRIES)), len(ENTRIES))

    def test_chinese_title_ranks_first(self):
        results = search_entries(ENTRIES, "列表推导式")
        self.assertEqual(results[0]["id"], "list-comprehension")

    def test_function_name_search(self):
        results = search_entries(ENTRIES, "enumerate")
        self.assertEqual(results[0]["id"], "enumerate")

    def test_multi_word_search(self):
        ids = [entry["id"] for entry in search_entries(ENTRIES, "try except")]
        self.assertIn("try-except", ids[:3])

    def test_decorator_search(self):
        results = search_entries(ENTRIES, "装饰器")
        self.assertEqual(results[0]["id"], "decorator")

    def test_category_filter(self):
        results = search_entries(ENTRIES, category="函数")
        self.assertEqual(len(results), 10)
        self.assertTrue(all(entry["category"] == "函数" for entry in results))

    def test_kind_filter(self):
        results = search_entries(ENTRIES, kind="示例")
        self.assertTrue(results)
        self.assertTrue(all(entry["kind"] == "示例" for entry in results))

    def test_combined_filters(self):
        results = search_entries(ENTRIES, "列表", category="数据结构", kind="示例")
        self.assertTrue(results)
        self.assertTrue(
            all(
                entry["category"] == "数据结构" and entry["kind"] == "示例"
                for entry in results
            )
        )

    def test_no_results(self):
        self.assertEqual(search_entries(ENTRIES, "zzzz-not-found"), [])


class HighlightTest(unittest.TestCase):
    def test_escapes_html(self):
        rendered = str(highlight("Use <script> now", "script"))
        self.assertIn("&lt;", rendered)
        self.assertIn("<mark>script</mark>", rendered)
        self.assertNotIn("<script>", rendered)

    def test_does_not_break_entities(self):
        self.assertEqual(str(highlight("A & B", "amp")), "A &amp; B")

    def test_plain_text_is_escaped(self):
        self.assertEqual(str(highlight("<b>x</b>", "")), "&lt;b&gt;x&lt;/b&gt;")

    def test_code_preview(self):
        self.assertEqual(code_preview("a\nb\nc\nd", 3), "a\nb\nc\n...")
        self.assertEqual(code_preview("a\nb", 3), "a\nb")


class RouteTest(unittest.TestCase):
    def setUp(self):
        self.client = pyref.app.test_client()

    def test_homepage(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        html = response.get_data(as_text=True)
        self.assertIn("写 Python 时", html)
        self.assertIn("全部速查", html)
        self.assertIn(str(len(ENTRIES)), html)

    def test_search_page(self):
        response = self.client.get("/?q=装饰器")
        self.assertEqual(response.status_code, 200)
        html = response.get_data(as_text=True)
        self.assertIn("装饰器", html)
        self.assertIn("/entry/decorator", html)

    def test_filter_by_category(self):
        response = self.client.get("/?category=函数")
        html = response.get_data(as_text=True)
        self.assertEqual(response.status_code, 200)
        self.assertIn("共 10 条", html)

    def test_invalid_filter_falls_back(self):
        response = self.client.get("/?category=not-a-category&kind=not-a-kind")
        self.assertEqual(response.status_code, 200)
        self.assertIn("全部速查", response.get_data(as_text=True))

    def test_query_is_escaped(self):
        response = self.client.get("/?q=<script>alert(1)</script>")
        html = response.get_data(as_text=True)
        self.assertIn("&lt;script&gt;alert(1)&lt;/script&gt;", html)

    def test_detail_page(self):
        response = self.client.get("/entry/list-comprehension")
        self.assertEqual(response.status_code, 200)
        html = response.get_data(as_text=True)
        self.assertIn("列表推导式", html)
        self.assertIn("copy-button", html)
        self.assertIn('class="k"', html)

    def test_unknown_entry(self):
        response = self.client.get("/entry/does-not-exist")
        self.assertEqual(response.status_code, 404)
        self.assertIn("这页不在速查里", response.get_data(as_text=True))

    def test_random_entry(self):
        response = self.client.get("/random")
        self.assertEqual(response.status_code, 302)
        self.assertTrue(response.headers["Location"].startswith("/entry/"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
