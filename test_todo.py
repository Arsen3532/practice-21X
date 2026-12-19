import unittest, os
from todo import add_task, save_tasks, load_tasks

class TestTodo(unittest.TestCase):
    def tearDown(self):
        if os.path.exists("t.json"): os.remove("t.json")

    def test_1_add(self):
        t = []; add_task(t, "Учёба")
        self.assertEqual(t, ["Учёба"])

    def test_2_empty(self):
        with self.assertRaises(ValueError): add_task([], "  ")

    def test_3_save_load(self):
        save_tasks(["Тест"], "t.json")
        self.assertEqual(load_tasks("t.json"), ["Тест"])

    def test_4_no_file(self):
        with self.assertRaises(FileNotFoundError): load_tasks("no.json")

    def test_5_bad_format(self):
        with open("t.json", "w") as f: f.write("{bad")
        with self.assertRaises(ValueError): load_tasks("t.json")

if __name__ == "__main__":
    unittest.main(verbosity=2)
