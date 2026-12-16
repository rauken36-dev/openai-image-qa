import json
import os
import sys
import unittest
from unittest import mock

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import image_qa


class FakeResponse:
    def __enter__(self):
        return self

    def __exit__(self, *exc):
        return False

    def read(self):
        return json.dumps(
            {"choices": [{"message": {"content": "a cat"}}]}
        ).encode("utf-8")


class TestImageQa(unittest.TestCase):
    def test_url_image_content(self):
        part = image_qa.image_content("https://example.com/a.png")
        self.assertEqual(part["image_url"]["url"], "https://example.com/a.png")

    def test_ask_returns_text(self):
        with mock.patch.object(image_qa.urllib.request, "urlopen", return_value=FakeResponse()):
            # json.load reads from the response object
            with mock.patch.object(image_qa.json, "load", return_value={"choices": [{"message": {"content": " a cat "}}]}):
                self.assertEqual(
                    image_qa.ask("https://example.com/a.png", "what?", "gpt-4o-mini", "sk-test"),
                    "a cat",
                )

    def test_missing_key_exit_code(self):
        with mock.patch.dict(os.environ, {}, clear=True):
            self.assertEqual(image_qa.main(["x.png", "what?"]), 2)


if __name__ == "__main__":
    unittest.main()
