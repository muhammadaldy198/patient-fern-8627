import os
import unittest

NOTE = "You quarter-turn the monstera faithfully every week; I have greeted you dusty-side first since spring."


class TestNote(unittest.TestCase):
    def test_note_shape(self):
        self.assertEqual(len(NOTE), 102)
        self.assertLessEqual(len(NOTE), 110)
        self.assertNotIn("\n", NOTE)
        self.assertTrue(NOTE.endswith("since spring."))

    def test_main_writes_note_verbatim(self):
        import main
        main.main()
        with open("/output/entry.txt", encoding="utf-8") as fh:
            self.assertEqual(fh.read(), NOTE)


if __name__ == "__main__":
    unittest.main()
