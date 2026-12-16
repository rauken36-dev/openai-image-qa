# Changelog

## 0.2.0 — 2026-12-16

- Added `examples/README.md` with practical usage recipes (OCR, receipts,
  agent integration, batch processing).
- Added GitHub Actions workflow running the offline unit tests on
  Python 3.10–3.12.
- Added MIT license and contributing guide.

## 0.1.0 — 2026-12-16

- Initial release: `image_qa.py` CLI that asks a question about a local
  image or image URL via the OpenAI API, standard library only.
- Default model `gpt-4o-mini`, overridable with `--model` or
  `OPENAI_VISION_MODEL`.
- Offline unit tests with a mocked HTTP layer.
