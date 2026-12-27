#!/usr/bin/env bash
# Fetches the model and the llama.cpp binaries this project was tested with.
# About 1.1 GB of downloads. Skip it if you already have both.
set -euo pipefail
cd "$(dirname "$0")/.."
mkdir -p models vendor

MODEL=models/qwen2.5-1.5b-instruct-q4_k_m.gguf
if [ ! -f "$MODEL" ]; then
  echo "downloading model (~1.1 GB)..."
  curl -L --fail -o "$MODEL" \
    "https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct-GGUF/resolve/main/qwen2.5-1.5b-instruct-q4_k_m.gguf"
fi

BIN=vendor/llama-b13729
if [ ! -x "$BIN/llama-server" ]; then
  echo "downloading llama.cpp b13729..."
  case "$(uname -s)-$(uname -m)" in
    Linux-x86_64)  ASSET=llama-b13729-bin-ubuntu-x64.tar.gz ;;
    Linux-aarch64) ASSET=llama-b13729-bin-ubuntu-arm64.tar.gz ;;
    Darwin-*)      ASSET=llama-b13729-bin-macos-arm64.tar.gz ;;
    *) echo "no prebuilt binary for $(uname -s)-$(uname -m); build llama.cpp yourself and put it on PATH"; exit 1 ;;
  esac
  curl -L --fail -o /tmp/llama.tar.gz \
    "https://github.com/ggml-org/llama.cpp/releases/download/b13729/$ASSET"
  mkdir -p vendor && tar xzf /tmp/llama.tar.gz -C vendor
fi
echo "ready: $MODEL and $BIN/llama-server"
