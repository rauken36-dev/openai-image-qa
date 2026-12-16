# openai-image-qa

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
