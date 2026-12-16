# openai-image-qa

[![tests](https://github.com/rauken36-dev/openai-image-qa/actions/workflows/tests.yml/badge.svg)](https://github.com/rauken36-dev/openai-image-qa/actions/workflows/tests.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

A tiny command-line tool that asks a question about an image using the
OpenAI API. Built for text-only AI agents and scripts that need a quick
vision check without pulling in any dependencies — Python standard library
only.

## Setup

Get an API key from the OpenAI platform, then set it as an environment
variable (never commit keys to a repository):

```bash
export OPENAI_API_KEY="your-key"
```

## Usage

```bash
python3 image_qa.py photo.jpg "What is in this image?"
python3 image_qa.py https://example.com/a.png "Describe this image"
python3 image_qa.py receipt.png "What is the total amount?"
```

The default model is `gpt-4o-mini`. Override it with `--model` or the
`OPENAI_VISION_MODEL` environment variable:

```bash
python3 image_qa.py photo.jpg "Read the text" --model gpt-4o
```

## How it works

- Local images are read and sent as base64 data URLs; remote images are
  passed by URL.
- The request goes to `https://api.openai.com/v1/chat/completions` with a
  text part and an `image_url` part.
- Only the model's plain-text answer is printed to stdout, so the tool is
  easy to call from another agent or a shell script.

## Tests

```bash
python3 -m unittest discover tests
```

The tests mock the HTTP layer, so they run offline and cost nothing.

## Examples

See [examples/README.md](examples/README.md) for practical recipes: OCR,
receipt totals, describing images for a text-only agent, batch processing
a folder, and calling the tool from other scripts.

## FAQ

**Why not use the official `openai` Python package?**
Because this tool is meant to drop into environments where installing
packages is not an option — a text-only agent's sandbox, a minimal VPS, a
locked-down work machine. One file, standard library only, copy and run.

**Which models work?**
Any OpenAI chat model with vision input. `gpt-4o-mini` is the default
because it is fast and cheap; `gpt-4o` reads dense documents and small
text more reliably.

**Where does my image go?**
Local images are base64-encoded and sent to the OpenAI API over HTTPS.
Nothing is stored by this tool. If you pass a URL, OpenAI fetches it
directly.

**What does it cost?**
Whatever your OpenAI API usage costs. One `gpt-4o-mini` image question is
typically a fraction of a cent. The tests are free (mocked).

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Short version: standard library
only, never commit API keys, tests must run offline.

## License

MIT — see [LICENSE](LICENSE).
