# sandbox

A small playground for trying the Grok API with plain Python — no frameworks,
no dependencies beyond the standard library.

## What it does

`grok_sandbox.py` is a tiny CLI with two commands:

- `chat` — send one prompt to Grok and print the reply.
- `models` — list the models available to your API key.

## Setup

```bash
export XAI_API_KEY="xai-..."
```

The model is picked up from `GROK_MODEL` (default: `grok-4-fast`).

## Usage

```bash
# Ask Grok something (needs an API key)
python3 grok_sandbox.py chat "Explain MASLD in one sentence."

# List models
python3 grok_sandbox.py models

# Dry run: show the request that would be sent, without calling the API
python3 grok_sandbox.py chat "Hello" --dry-run
```

## Why this exists

A scratch repo for experimenting with Grok calls before wiring them into a
real tool. Nothing here is production code — it is meant to be read, run,
and thrown away.
```

## License

MIT — see `LICENSE`.
