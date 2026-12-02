import unittest
import sqlite3
from src.database import DatabaseRepository


class TestDatabaseRepository(unittest.TestCase):
    def setUp(self):
        self.db = DatabaseRepository(":memory:")

    def tearDown(self):
        self.db.close()

    
    def test_add_success(self):
        self.assertTrue(self.db.add(1, "User1", "Hello"))

    def test_add_duplicate_id_raises_exception(self):
        self.db.add(1, "User1", "Hello")
        with self.assertRaises(sqlite3.IntegrityError):
            self.db.add(1, "User2", "Hi")


    def test_get_by_id_success(self):
        self.db.add(1, "User1", "Hello")
        result = self.db.get_by_id(1)
        self.assertIsNotNone(result)
        self.assertEqual(result["name"], "User1")

    def test_get_by_id_not_found_returns_none(self):
        self.assertIsNone(self.db.get_by_id(999))


    def test_get_by_name_returns_list(self):
        self.db.add(1, "User1", "Msg1")
        self.db.add(2, "User1", "Msg2")
        self.db.add(3, "User2", "Msg3")

        results = self.db.get_by_name("User1")
        self.assertEqual(len(results), 2)
        self.assertEqual(results[0]["name"], "User1")

    def test_get_by_name_empty_list_for_unknown_user(self):
        results = self.db.get_by_name("Ghost")
        self.assertEqual(results, [])


    def test_update_success(self):
        self.db.add(1, "User1", "Old")
        self.assertTrue(self.db.update(1, "New"))
        self.assertEqual(self.db.get_by_id(1)["message"], "New")

    def test_update_nonexistent_id_returns_false(self):
        self.assertFalse(self.db.update(999, "New"))


    def test_delete_success(self):
        self.db.add(1, "User1", "To be deleted")
        self.assertTrue(self.db.delete(1))
        self.assertIsNone(self.db.get_by_id(1))

    def test_delete_nonexistent_id_returns_false(self):
        self.assertFalse(self.db.delete(999))