import unittest
from receipt import classify

class ReceiptTest(unittest.TestCase):
    def test_cases(self):
        row = dict(candidate="A", revision="R2", criterion="S1", executed=True, evidence="example.log", outcome="pass")
        variants = [
            ([row], "pass"),
            ([dict(row, outcome="fail")], "fail"),
            ([dict(row, candidate="B")], "unverified"),
            ([dict(row, revision="R1")], "unverified"),
            ([dict(row, executed=False)], "unverified"),
            ([dict(row, evidence="")], "unverified"),
            ([row, row], "unverified"),
            ([], "unverified"),
        ]
        for rows, expected in variants:
            with self.subTest(rows=rows):
                self.assertEqual(classify("A", "R2", ["S1"], rows), {"S1": expected})
    def test_empty_requirements_do_not_pass(self):
        with self.assertRaises(ValueError):
            classify("A", "R2", [], [])

