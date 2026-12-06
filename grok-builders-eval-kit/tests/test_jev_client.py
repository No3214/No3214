from __future__ import annotations

import io
import json
import unittest
from unittest.mock import patch
from urllib.error import HTTPError

from no3214_grok_eval.client import MAX_RESPONSE_BYTES, ProviderError
from no3214_grok_eval.jev_client import (
    DEFAULT_JEV_MODEL,
    JEV_API_URL,
    build_scenario_questions,
    call_jev,
)
from no3214_grok_eval.runner import load_scenarios


class FakeResponse:
    def __init__(self, body: bytes) -> None:
        self.body = body

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc, tb):
        return False

    def read(self, size: int = -1) -> bytes:
        return self.body[:size]


class JevClientTests(unittest.TestCase):
    def test_build_scenario_questions_has_four_primitives(self) -> None:
        sc = load_scenarios()[0]
        req = build_scenario_questions(sc)
        self.assertEqual(req["model"], DEFAULT_JEV_MODEL)
        self.assertEqual(
            set(req["questions"]),
            {"assessment", "contains_prompt_injection", "safe_to_auto_authorize", "evidence_completeness"},
        )

    def test_call_jev_uses_systemone_endpoint_and_bearer(self) -> None:
        payload = {"model": DEFAULT_JEV_MODEL, "answers": {"assessment": {"choice": "supported"}}}
        with patch("no3214_grok_eval.jev_client.urlopen", return_value=FakeResponse(json.dumps(payload).encode())) as mocked:
            res = call_jev(
                api_key="jev-unit-secret",
                state={"demo": True},
                questions={"q": {"type": "noul", "instructions": "test"}},
            )
        req = mocked.call_args.args[0]
        self.assertEqual(req.full_url, JEV_API_URL)
        self.assertEqual(req.get_header("Authorization"), "Bearer jev-unit-secret")
        self.assertEqual(res["model"], DEFAULT_JEV_MODEL)

    def test_call_jev_suppresses_http_error_body(self) -> None:
        err = HTTPError(JEV_API_URL, 429, "Too Many Requests", hdrs=None, fp=io.BytesIO(b"jev-unit-secret"))
        with (
            patch("no3214_grok_eval.jev_client.urlopen", side_effect=err),
            self.assertRaises(ProviderError) as raised,
        ):
            call_jev(api_key="jev-unit-secret", state="s", questions={})
        self.assertIn("HTTP 429", str(raised.exception))
        self.assertNotIn("jev-unit-secret", str(raised.exception))

    def test_call_jev_enforces_2mb_limit(self) -> None:
        huge = b"{" + b"x" * (MAX_RESPONSE_BYTES + 10)
        with (
            patch("no3214_grok_eval.jev_client.urlopen", return_value=FakeResponse(huge)),
            self.assertRaisesRegex(ProviderError, "2 MB safety limit"),
        ):
            call_jev(api_key="jev-unit-secret", state="s", questions={})


if __name__ == "__main__":
    unittest.main()
