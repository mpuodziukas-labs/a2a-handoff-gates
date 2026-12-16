#!/bin/bash
# Planted-failure demo for the README first screen: runs on a scratch copy or a temp file,
# never edits the tree. Expected exit code: 1.
s=$(mktemp -d "${TMPDIR:-/tmp}/it.XXXXXX") && cp -R . "$s/w" && cd "$s/w" && sed 's/"id":"clean-01",\(.*\)"expect":{"outcome":"COMPLETED"/"id":"clean-01",\1"expect":{"outcome":"REFUSED"/' cases.jsonl > c.new && cat c.new > cases.jsonl && python3 evaluate.py
