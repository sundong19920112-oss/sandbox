#!/usr/bin/env python3
"""Tiny Grok API playground — standard library only.

Commands:
    chat <prompt> [--dry-run]   Send one prompt to Grok, print the reply.
    models                       List models available to your API key.

Setup:
    export XAI_API_KEY="xai-..."
    export GROK_MODEL="grok-4-fast"   # optional, this is the default
"""

import json
import os
import sys
import urllib.request

API_BASE = "https://api.x.ai/v1"
DEFAULT_MODEL = "grok-4-fast"


def _api_key():
    key = os.environ.get("XAI_API_KEY", "").strip()
    if not key:
        sys.exit("XAI_API_KEY is not set. Export it first: export XAI_API_KEY=\"xai-...\"")
    return key


def _request(method, path, payload=None, dry_run=False):
    url = f"{API_BASE}{path}"
    headers = {
        "Authorization": f"Bearer {_api_key()}",
        "Content-Type": "application/json",
    }
    data = json.dumps(payload).encode() if payload is not None else None
    req = urllib.request.Request(url, data=data, headers=headers, method=method)
    if dry_run:
        print(f"[dry-run] {method} {url}")
        if payload is not None:
            print(json.dumps(payload, indent=2, ensure_ascii=False))
        return None
    with urllib.request.urlopen(req, timeout=60) as resp:
        return json.load(resp)


def cmd_chat(prompt, dry_run=False):
    payload = {
        "model": os.environ.get("GROK_MODEL", DEFAULT_MODEL),
        "messages": [{"role": "user", "content": prompt}],
        "temperature": 0.7,
    }
    result = _request("POST", "/chat/completions", payload, dry_run=dry_run)
    if result is None:
        return
    print(result["choices"][0]["message"]["content"])


def cmd_models():
    result = _request("GET", "/models")
    for model in result.get("data", []):
        print(model["id"])


def main(argv):
    if len(argv) < 2 or argv[1] not in ("chat", "models"):
        print(__doc__)
        return 2
    if argv[1] == "models":
        cmd_models()
        return 0
    # chat
    dry_run = "--dry-run" in argv
    prompt = " ".join(a for a in argv[2:] if a != "--dry-run")
    if not prompt:
        sys.exit("Usage: grok_sandbox.py chat \"your prompt\" [--dry-run]")
    cmd_chat(prompt, dry_run=dry_run)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
