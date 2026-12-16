# Examples

Real-world ways to use `image_qa.py`. All of them print only the model's
plain-text answer, so the output pipes cleanly into other scripts.

## Read text in a screenshot

```bash
python3 image_qa.py screenshot.png "Transcribe all visible text exactly."
```

## Extract a total from a receipt

```bash
python3 image_qa.py receipt.jpg "What is the total amount? Answer with the number only."
```

## Describe an image for a text-only agent

```bash
python3 image_qa.py photo.jpg "Describe this image in detail: subjects, layout, colors, and any text."
```

## Use it from another script

```bash
ANSWER=$(python3 image_qa.py diagram.png "What does this flowchart show?")
echo "Model said: $ANSWER"
```

## Use a stronger model for hard images

```bash
python3 image_qa.py blueprint.png "List every dimension label you can read." --model gpt-4o
```

## Batch-check a folder of images

```bash
for img in ./images/*.jpg; do
  echo "== $img"
  python3 image_qa.py "$img" "One-sentence summary of this image."
done
```

## Tips

- Ask specific questions. "What is the total?" beats "Tell me about this."
- For OCR-style tasks, add "Transcribe exactly, do not summarize."
- `gpt-4o-mini` is cheap and fast for everyday images; switch to `gpt-4o`
  for dense documents, small text, or technical drawings.
