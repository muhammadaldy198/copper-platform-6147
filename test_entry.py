import os
import subprocess
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
MAIN = os.path.join(HERE, "main.py")


def run_main(out_path):
    env = dict(os.environ, ENTRY_OUTPUT=out_path)
    subprocess.run([sys.executable, MAIN], check=True, env=env)
    with open(out_path, "rb") as f:
        return f.read()


class EntryTest(unittest.TestCase):
    def test_deterministic_and_valid(self):
        from main import LINE

        with tempfile.TemporaryDirectory() as d:
            a = run_main(os.path.join(d, "a.txt"))
            b = run_main(os.path.join(d, "sub", "b.txt"))

        self.assertEqual(a, b, "two runs must be byte-identical")

        text = a.decode("utf-8")  # must be valid UTF-8
        self.assertEqual(text, LINE + "\n", "file is exactly LINE + newline")

        line = text.rstrip("\n")
        self.assertEqual(line, LINE)
        self.assertNotIn("\n", line, "single line only")
        self.assertTrue(1 <= len(line) <= 140, f"length {len(line)} out of 1..140")


if __name__ == "__main__":
    unittest.main()
