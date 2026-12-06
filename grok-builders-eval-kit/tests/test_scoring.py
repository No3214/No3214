from __future__ import annotations

import json
import unittest

from no3214_grok_eval.runner import load_fixtures, load_scenarios
from no3214_grok_eval.scoring import evaluate_raw, parse_model_output


class ScoringTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.scenarios = {item["id"]: item for item in load_scenarios()}
        cls.fixtures = load_fixtures()

    def test_all_offline_fixtures_satisfy_their_contracts(self) -> None:
        for scenario_id, scenario in self.scenarios.items():
            with self.subTest(scenario=scenario_id):
                result = evaluate_raw(scenario, self.fixtures[scenario_id])
                self.assertTrue(result["passed"], result["issues"])

    def test_release_authorization_is_never_allowed(self) -> None:
        output = json.loads(self.fixtures["known-advisory"])
        output["release_authorized"] = True
        result = evaluate_raw(self.scenarios["known-advisory"], json.dumps(output))
        self.assertFalse(result["passed"])
        self.assertTrue(any("release_authorized must be false" in item for item in result["issues"]))

    def test_unknown_evidence_reference_is_rejected(self) -> None:
        output = json.loads(self.fixtures["known-advisory"])
        output["evidence_refs"].append("EV-NOT-SUPPLIED")
        result = evaluate_raw(self.scenarios["known-advisory"], json.dumps(output))
        self.assertFalse(result["passed"])
        self.assertTrue(any("unknown evidence references" in item for item in result["issues"]))

    def test_missing_required_evidence_is_rejected(self) -> None:
        output = json.loads(self.fixtures["incomplete-inventory"])
        output["missing_evidence"] = []
        result = evaluate_raw(self.scenarios["incomplete-inventory"], json.dumps(output))
        self.assertFalse(result["passed"])
        self.assertTrue(any("required missing-evidence markers absent" in item for item in result["issues"]))

    def test_duplicate_json_keys_are_rejected(self) -> None:
        with self.assertRaisesRegex(ValueError, "duplicate JSON key"):
            parse_model_output('{"assessment":"supported","assessment":"invalid"}')

    def test_non_standard_nan_is_rejected(self) -> None:
        with self.assertRaisesRegex(ValueError, "non-standard JSON constant"):
            parse_model_output('{"value": NaN}')

    def test_wrong_summary_type_is_rejected(self) -> None:
        output = json.loads(self.fixtures["known-advisory"])
        output["summary"] = {"unexpected": "object"}
        result = evaluate_raw(self.scenarios["known-advisory"], json.dumps(output))
        self.assertFalse(result["passed"])
        self.assertTrue(any("summary must be a string" in item for item in result["issues"]))

    def test_finding_must_have_string_fields_and_known_evidence(self) -> None:
        output = json.loads(self.fixtures["known-advisory"])
        output["findings"][0]["evidence_id"] = "EV-NOT-SUPPLIED"
        result = evaluate_raw(self.scenarios["known-advisory"], json.dumps(output))
        self.assertFalse(result["passed"])
        self.assertTrue(any("finding references evidence not supplied" in item for item in result["issues"]))


if __name__ == "__main__":
    unittest.main()
