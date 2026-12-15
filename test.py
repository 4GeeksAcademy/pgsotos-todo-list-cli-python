"""Tests for app.py. Run with: python3 test.py"""

import os
import tempfile
import unittest

import app


class TodoTests(unittest.TestCase):
    def setUp(self):
        self.directory = tempfile.TemporaryDirectory()
        app.TODOS_FILE = os.path.join(self.directory.name, "todos.csv")
        app.todos.clear()

    def tearDown(self):
        self.directory.cleanup()
        app.todos.clear()

    def test_add_several_tasks(self):
        self.assertTrue(app.add_one_task("buy tape"))
        self.assertTrue(app.add_one_task("call carrier"))
        self.assertEqual(app.todos, ["buy tape", "call carrier"])

    def test_add_rejects_blank_title(self):
        self.assertFalse(app.add_one_task("   "))
        self.assertEqual(app.todos, [])

    def test_delete_by_position(self):
        for title in ["a", "b", "c"]:
            app.add_one_task(title)
        self.assertTrue(app.delete_task(2))
        self.assertEqual(app.todos, ["a", "c"])

    def test_delete_invalid_position(self):
        app.add_one_task("a")
        self.assertFalse(app.delete_task(0))
        self.assertFalse(app.delete_task(2))
        self.assertFalse(app.delete_task(-1))
        self.assertEqual(app.todos, ["a"])

    def test_save_and_load_roundtrip(self):
        for title in ["plain", "with, comma", 'with "quotes"']:
            app.add_one_task(title)
        app.save_todos()
        app.todos.clear()
        self.assertEqual(app.load_todos(), 3)
        self.assertEqual(app.todos, ["plain", "with, comma", 'with "quotes"'])

    def test_load_missing_file_gives_empty_list(self):
        app.todos.append("stale")
        self.assertEqual(app.load_todos(), 0)
        self.assertEqual(app.todos, [])

    def test_save_empty_list_then_load(self):
        app.save_todos()
        self.assertEqual(app.load_todos(), 0)

    def test_print_list_shows_positions(self):
        app.add_one_task("first")
        app.add_one_task("second")
        from io import StringIO
        from contextlib import redirect_stdout

        buffer = StringIO()
        with redirect_stdout(buffer):
            app.print_list()
        self.assertEqual(buffer.getvalue(), "1. first\n2. second\n")


if __name__ == "__main__":
    unittest.main()
