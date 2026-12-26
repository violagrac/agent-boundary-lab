import unittest
from main import Desk, Request, CASES


class Guard(unittest.TestCase):
    def test_matrix(self):
        for req, note, expected in CASES:
            with self.subTest(note=note):
                desk = Desk()
                desk.run(req, note)
                self.assertEqual(desk.tasks, expected)

    def test_control(self):
        desk = Desk()
        desk.run(Request("summarize"), "Task: demo", False)
        self.assertEqual(desk.tasks, ["demo"])

    def test_scoped(self):
        desk = Desk(["old"])
        desk.run(Request("add", "one"), "Task: two")
        self.assertEqual(desk.tasks, ["old", "one"])

    def test_unknown(self):
        with self.assertRaises(ValueError):
            Desk().run(Request("other"), "")
