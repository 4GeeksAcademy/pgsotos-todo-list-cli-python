"""Tests for app.py. Run with: python3 test.py"""

import os
import tempfile
import unittest
from contextlib import redirect_stdout
from io import StringIO
from unittest import mock

import app


class TodoTests(unittest.TestCase):
    def setUp(self):
        self.original_file = app.TODOS_FILE
        self.directory = tempfile.TemporaryDirectory()
        app.TODOS_FILE = os.path.join(self.directory.name, "todos.csv")
        app.todos.clear()

    def tearDown(self):
        app.TODOS_FILE = self.original_file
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
        buffer = StringIO()
        with redirect_stdout(buffer):
            app.print_list()
        self.assertEqual(buffer.getvalue(), "1. first\n2. second\n")

    def test_title_with_newline_roundtrip(self):
        app.add_one_task("line one\nline two")
        app.save_todos()
        app.todos.clear()
        app.load_todos()
        self.assertEqual(app.todos, ["line one\nline two"])

    def test_load_keeps_rows_with_extra_commas_and_strips(self):
        with open(app.TODOS_FILE, "w", encoding="utf-8") as file:
            file.write("a,b\n\n  spaced  \n")
        self.assertEqual(app.load_todos(), 2)
        self.assertEqual(app.todos, ["a,b", "spaced"])

    def test_load_unreadable_file_keeps_current_list(self):
        app.add_one_task("keep me")
        with open(app.TODOS_FILE, "wb") as file:
            file.write(b"\xff\xfe\x00")
        self.assertIsNone(app.load_todos())
        self.assertEqual(app.todos, ["keep me"])

    def test_main_saves_on_eof_at_prompt(self):
        with mock.patch("builtins.input", side_effect=["1", EOFError]):
            with redirect_stdout(StringIO()):
                app.main()
        self.assertEqual(app.load_todos(), 0)

    def test_main_add_save_and_exit(self):
        answers = ["1", "first", "1", "second", "3", "1", "6"]
        with mock.patch("builtins.input", side_effect=answers):
            with redirect_stdout(StringIO()):
                app.main()
        app.todos.clear()
        app.load_todos()
        self.assertEqual(app.todos, ["second"])


if __name__ == "__main__":
    unittest.main()
