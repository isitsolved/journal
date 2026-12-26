#!/usr/bin/env python3
"""Run all checks from any directory. Requires Python 3.10+ and Node.js 18+."""
import json
from fractions import Fraction as Q
from pathlib import Path
import subprocess
import unittest

import check
import direct
import packet


class QuarticTests(unittest.TestCase):
    def test_normalization_and_resonance(self):
        cube = check.triple({1: 1}, {1: 1}, {1: 1})
        self.assertEqual(cube, {1: Q(3, 2), 3: -Q(1, 2)})
        self.assertEqual(check.triple({100: 1}, {100: 1}, {201: 1})[1], -Q(1, 2))
        self.assertGreater(check.lfa(), Q(2242, 10**7))
        control = {1: 1, 100: 6, 202: 6}
        self.assertEqual(check.triple(control, control, control)[1], Q(435, 2))

    def test_ordered_laurent_crosscheck(self):
        expected = check.report()
        program = Path(__file__).with_name("verify.mjs")
        independent = json.loads(subprocess.check_output(["node", str(program), "--json"]))
        self.assertEqual(set(independent), set(check.CASES))
        for name in check.CASES:
            with self.subTest(name=name):
                self.assertEqual(expected[name], independent[name])

    def test_control_changes_the_sign_of_the_sextic(self):
        for m, v in [(3003, Q(1, 30)), (3002, -Q(1, 30))]:
            coeff = sum(check.ordered(check.STEPS[:2] + [(m, v)]))
            self.assertLess(coeff, 0)
        with self.assertRaises(ValueError):
            check.ordered([(2, 1), (1, 1)])

    def test_nonlinear_fixed_point(self):
        for label in direct.cases:
            with self.subTest(name=label):
                val, error, residual = direct.certify(label)
                self.assertGreater(val-error, 0)
                self.assertLess(residual, Q(1, 10**36))
                scaled = val/direct.rho**6
                series = sum(check.ordered(check.STEPS, *check.CASES[label][:2]))
                self.assertLess(abs(scaled-series), Q(1, 10**15))

    def test_packet_with_cosine_orthogonality(self):
        # Independent check at bracket midpoints, using all cosines, including
        # frequency differences. This checks the combinatorial prefactor.
        _, _, lo, hi = packet.enclose()
        neg = {256,257,258,259,260,261,279,302,312,353,379,393,404,447,455,
               464,475,482,504,505}
        f = {m: m*(-4 if m in neg else 1) for m in range(256, 512)}
        g = {m: v*(66603573 if m in neg else 11751565) for m, v in f.items()}
        scale = 10**9
        f = {m: v*(scale//5) for m,v in f.items()}
        ff, gg, fg = (direct.cosines(x, y) for x, y in [(f, f), (g, g), (f, g)])
        kin = Q(sum(m*m*(g[m]**2 - f[m]**2) for m in f), 2*scale**2)
        pot = Q(sum(w*(gg.get(k, 0)-ff.get(k, 0))*(1 if k else 2)
                    for k, w in fg.items()), scale**4)
        self.assertLess(lo, (kin+pot)/256**4)
        self.assertLess((kin+pot)/256**4, hi)


if __name__ == "__main__":
    unittest.main(verbosity=2)
