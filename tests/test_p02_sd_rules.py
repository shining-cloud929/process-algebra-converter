import unittest

from prototypes.p02_sd_rules import classify_sd_construct


class TestSDRules(unittest.TestCase):

    def test_reference(self):
        result = classify_sd_construct("ref")
        self.assertEqual(result["status"], "direct_candidate")

    def test_weak_sequence(self):
        result = classify_sd_construct("seq")
        self.assertEqual(result["status"], "direct_candidate")

    def test_strict_sequence(self):
        result = classify_sd_construct("strict")
        self.assertEqual(result["status"], "direct_candidate")

    def test_alt(self):
        result = classify_sd_construct("alt")
        self.assertEqual(result["status"], "semantic_review")

    def test_parallel(self):
        result = classify_sd_construct("par")
        self.assertEqual(result["status"], "semantic_review")

    def test_interrupt(self):
        result = classify_sd_construct("interrupt")
        self.assertEqual(result["status"], "requires_lowering")

    def test_history(self):
        result = classify_sd_construct("history")
        self.assertEqual(result["status"], "requires_lowering")

    def test_conditional_join(self):
        result = classify_sd_construct("conditional_join")
        self.assertEqual(result["status"], "requires_lowering")

    def test_activity_final(self):
        result = classify_sd_construct("activity_final")
        self.assertEqual(result["status"], "requires_lowering")

    def test_unknown_construct(self):
        result = classify_sd_construct("unknown_operator")
        self.assertEqual(result["status"], "unsupported")


if __name__ == "__main__":
    unittest.main()