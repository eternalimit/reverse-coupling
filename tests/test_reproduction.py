import hashlib
import pathlib
import subprocess
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]

class Reproduction(unittest.TestCase):
    def test_original_receipt(self):
        actual = subprocess.check_output([sys.executable, str(ROOT / 'reverse_coupling.py')])
        self.assertEqual(actual, (ROOT / 'evidence/reverse_coupling_receipt.txt').read_bytes())

    def test_independent_construction(self):
        seed = '13883379999566983'
        base = seed + seed[::-1]
        for k in range(11):
            s = base * (2 ** k)
            self.assertEqual(len(s), 34 * 2 ** k)
            self.assertEqual(s, s[::-1])
            remainder = 0
            for d in s:
                remainder = (10 * remainder + int(d)) % 11
            self.assertEqual(remainder, 0)
        self.assertEqual(hashlib.sha256(s.encode('ascii')).hexdigest(), 'dfdc655675175cf66714aeb725dd761bca089bf46b90686bc365a7dacbf5454b')
