from __future__ import annotations

import json
import unittest

from no3214_grok_eval.runner import SYSTEM_PROMPT, load_fixtures, load_scenarios
from no3214_grok_eval.schema import (
    ALLOWED_ASSESSMENTS,
    MISSING_EVIDENCE_MARKERS,
    SCENARIO_CATEGORIES,
)


class PromptContractTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.scenarios = load_scenarios()
        cls.fixtures = load_fixtures()

    def test_corpus_has_100_unique_scenarios_and_all_categories(self) -> None:
        self.assertEqual(len(self.scenarios), 100)
        ids = [item["id"] for item in self.scenarios]
        self.assertEqual(len(set(ids)), 100)
        seen_cats = {item["category"] for item in self.scenarios}
        self.assertEqual(seen_cats, set(SCENARIO_CATEGORIES))
        self.assertEqual(set(ids), set(self.fixtures))

    def test_every_required_marker_is_canonical_and_announced_in_system_prompt(self) -> None:
        for marker in MISSING_EVIDENCE_MARKERS:
            self.assertIn(marker, SYSTEM_PROMPT)
        for item in self.scenarios:
            for marker in item["expected"]["required_missing_evidence"]:
                self.assertIn(marker, MISSING_EVIDENCE_MARKERS)
                self.assertIn(marker, SYSTEM_PROMPT)
            self.assertIn(item["expected"]["assessment"], ALLOWED_ASSESSMENTS)

    def test_corpus_stays_synthetic_and_excludes_real_secret_markers(self) -> None:
        blob = (json.dumps(self.scenarios) + json.dumps(self.fixtures)).lower()
        for forbidden in ("sk_live_", "begin private key", "xai-", "gho_", "ghp_"):
            self.assertNotIn(forbidden, blob)


if __name__ == "__main__":
    unittest.main()
