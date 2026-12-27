import unittest

import main as m


class Example(unittest.TestCase):
    def test_contract(self):
        policy, values = m.policy_iteration()
        m.np.testing.assert_allclose(m.value_iteration(), values, atol=1e-7)
        self.assertEqual(policy[0, 2], "right")
        self.assertAlmostEqual(values[0, 2], 0.8 / (1 - 0.2 * 0.9))
