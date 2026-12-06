from __future__ import annotations

import io
import json
import unittest
from unittest.mock import patch
from urllib.error import HTTPError

from no3214_grok_eval.client import API_URL, MAX_RESPONSE_BYTES, ProviderError, call_xai


class FakeResponse:
    def __init__(self, body: bytes) -> None:
        self.body = body

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc, tb):
        return False

    def read(self, size: int = -1) -> bytes:
        return self.body[:size]


class ClientTests(unittest.TestCase):
    def test_uses_responses_endpoint_and_disables_storage(self) -> None:
        payload = {
            "status": "completed",
            "output": [{"type": "message", "content": [{"type": "output_text", "text": '{"ok":true}'}]}],
        }
        with patch("no3214_grok_eval.client.urlopen", return_value=FakeResponse(json.dumps(payload).encode())) as mocked:
            result = call_xai(
                api_key="unit-test-secret",
                model="grok-test",
                system_prompt="system",
                user_prompt="user",
            )
        request = mocked.call_args.args[0]
        body = json.loads(request.data.decode())
        self.assertEqual(request.full_url, API_URL)
        self.assertEqual(request.get_header("Authorization"), "Bearer unit-test-secret")
        self.assertFalse(body["store"])
        self.assertEqual(body["model"], "grok-test")
        self.assertIn("ok", result)

    def test_http_error_body_and_secret_are_not_exposed(self) -> None:
        error = HTTPError(
            API_URL, 401, "Unauthorized", hdrs=None,
            fp=io.BytesIO(b"unit-test-secret leaked"),
        )
        with (
            patch("no3214_grok_eval.client.urlopen", side_effect=error),
            self.assertRaises(ProviderError) as raised,
        ):
            call_xai(
                api_key="unit-test-secret",
                model="grok-test",
                system_prompt="system",
                user_prompt="user",
            )
        self.assertIn("HTTP 401", str(raised.exception))
        self.assertNotIn("unit-test-secret", str(raised.exception))
        self.assertNotIn("leaked", str(raised.exception))

    def test_oversized_response_is_rejected(self) -> None:
        huge = b"{" + b"x" * (MAX_RESPONSE_BYTES + 10)
        with (
            patch("no3214_grok_eval.client.urlopen", return_value=FakeResponse(huge)),
            self.assertRaisesRegex(ProviderError, "2 MB safety limit"),
        ):
            call_xai(api_key="unit-test-secret", model="grok-test", system_prompt="s", user_prompt="u")

    def test_missing_api_key_fails_before_network(self) -> None:
        with (
            patch("no3214_grok_eval.client.urlopen") as mocked,
            self.assertRaisesRegex(ProviderError, "XAI_API_KEY is required"),
        ):
            call_xai(api_key="", model="grok-test", system_prompt="system", user_prompt="user")
        mocked.assert_not_called()


if __name__ == "__main__":
    unittest.main()
