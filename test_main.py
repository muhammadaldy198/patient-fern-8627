import os
import unittest

NOTE = "You give the monstera her faithfully kept weekly turn; I have kept my dusty side toward you all spring."


class TestNote(unittest.TestCase):
    def test_note_shape(self):
        self.assertEqual(len(NOTE), 103)
        self.assertLessEqual(len(NOTE), 110)
        self.assertNotIn("\n", NOTE)
        self.assertTrue(NOTE.endswith("all spring."))

    def test_main_writes_note_verbatim(self):
        import main
        main.main()
        with open("/output/entry.txt", encoding="utf-8") as fh:
            self.assertEqual(fh.read(), NOTE)


if __name__ == "__main__":
    unittest.main()
