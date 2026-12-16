#!/usr/bin/env python3
"""Ask a question about an image using the OpenAI API.

Usage:
    python3 image_qa.py photo.jpg "What is in this image?"
    python3 image_qa.py https://example.com/a.png "Describe this image"

The API key is read from the OPENAI_API_KEY environment variable.
Only the Python standard library is used.
"""

import argparse
import base64
import json
import mimetypes
import os
import sys
import urllib.error
import urllib.request

API_URL = "https://api.openai.com/v1/chat/completions"
DEFAULT_MODEL = os.environ.get("OPENAI_VISION_MODEL", "gpt-4o-mini")


def image_content(source: str) -> dict:
    """Build an image_url content part from a local path or a URL."""
    if source.startswith(("http://", "https://")):
        return {"type": "image_url", "image_url": {"url": source}}
    mime, _ = mimetypes.guess_type(source)
    if not mime or not mime.startswith("image/"):
        mime = "image/png"
    with open(source, "rb") as fh:
        encoded = base64.b64encode(fh.read()).decode("ascii")
    return {"type": "image_url", "image_url": {"url": f"data:{mime};base64,{encoded}"}}


def ask(source: str, question: str, model: str, api_key: str) -> str:
    payload = {
        "model": model,
        "messages": [
            {
                "role": "user",
                "content": [
                    {"type": "text", "text": question},
                    image_content(source),
                ],
            }
        ],
    }
    request = urllib.request.Request(
        API_URL,
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Content-Type": "application/json",
            "Authorization": f"Bearer {api_key}",
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(request, timeout=60) as response:
            data = json.load(response)
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", "replace")[:500]
        raise SystemExit(f"OpenAI API error {exc.code}: {detail}") from exc
    return data["choices"][0]["message"]["content"].strip()


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="Ask a question about an image via the OpenAI API")
    parser.add_argument("image", help="local image path or image URL")
    parser.add_argument("question", help="question to ask about the image")
    parser.add_argument("--model", default=DEFAULT_MODEL, help=f"model name (default: {DEFAULT_MODEL})")
    args = parser.parse_args(argv)

    api_key = os.environ.get("OPENAI_API_KEY")
    if not api_key:
        print("OPENAI_API_KEY is not set", file=sys.stderr)
        return 2
    print(ask(args.image, args.question, args.model, api_key))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
