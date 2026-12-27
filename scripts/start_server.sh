#!/usr/bin/env bash
# Starts the local model server on port 8099. Leave it running in its own terminal.
set -euo pipefail
cd "$(dirname "$0")/.."
BIN=$(ls -d vendor/llama-b*/ | head -1)
exec "${BIN}llama-server" \
  -m models/qwen2.5-1.5b-instruct-q4_k_m.gguf \
  -c 2048 -t 1 --host 127.0.0.1 --port 8099 -np 1
