import unittest
import os
from src.parser import ForumParser
from src.database import DatabaseRepository


class TestForumParser(unittest.TestCase):
    def setUp(self):
        self.parser = ForumParser()
        self.db = DatabaseRepository(":memory:")

        fixture_path = os.path.join(os.path.dirname(__file__), "fixtures", "sample.html")
        with open(fixture_path, "r", encoding="utf-8") as f:
            self.html_content = f.read()

    def tearDown(self):
        self.db.close()

    def test_parse_page_extracts_data_correctly(self):

        data = self.parser.parse_page(html_content=self.html_content)

        self.assertEqual(len(data), 2)


        self.assertEqual(data[0]["id"], 101)
        self.assertEqual(data[0]["name"], "Ivan")
        self.assertIn("<b>мир</b>", data[0]["message"])

    def test_save_to_db_saves_parsed_data(self):
        data = self.parser.parse_page(html_content=self.html_content)
        self.parser.save_to_db(data, self.db)


        self.assertEqual(self.db.get_by_id(101)["name"], "Ivan")
        self.assertEqual(self.db.get_by_id(102)["name"], "Petr")