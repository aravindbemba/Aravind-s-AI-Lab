#!/usr/bin/env bash
# Headless invocation wrapper for the weekly tech digest agent.
# Run from anywhere; paths are resolved relative to this script.
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_DIR="$(cd "$SCRIPT_DIR/.." && pwd)"

mkdir -p "$PROJECT_DIR/digests" "$PROJECT_DIR/logs"

cd "$PROJECT_DIR"

claude -p "Run this week's tech digest per CLAUDE.md and sources.md" \
  --output-format json \
  --allowedTools "WebSearch,WebFetch,Read,Write" \
  > "$PROJECT_DIR/logs/last_run.json"

echo "Digest run complete. Log written to $PROJECT_DIR/logs/last_run.json"
