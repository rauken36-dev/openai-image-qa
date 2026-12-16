# Contributing

Thanks for your interest. This is a small, dependency-free tool, and
contributions that keep it that way are welcome.

## Ground rules

- **Standard library only.** No pip dependencies, ever. If a feature needs
  a third-party package, it belongs in a fork.
- **Never commit API keys.** The key comes from the `OPENAI_API_KEY`
  environment variable. Pull requests containing keys will be closed and
  the key should be rotated immediately.
- **Tests must run offline.** Mock the HTTP layer like
  `tests/test_image_qa.py` does; CI has no API key and should stay free.

## Making a change

1. Fork the repo and create a branch.
2. Make your change, add or update tests.
3. Run the tests: `python3 -m unittest discover tests`
4. Open a pull request describing what changed and why.

## Reporting bugs

Open an issue with the command you ran, the model used, and the full error
message (with your API key removed). Screenshots of the image you tried
help, if you can share them.
