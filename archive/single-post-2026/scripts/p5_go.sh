#!/bin/zsh
# build → G1 → upload body (chạy từ todo/)
set -e
../.venv/bin/python ../scratch/sp2026/build_body.py
../.venv/bin/python scripts/validate_template_json.py bricks-json/sp26-body.json 2>&1 | grep -E "G1 (PASS|FAIL)|❌"
../.venv/bin/python ../scratch/sp2026/upload.py body 2>&1 | grep -E "count sent|error|Error" || true
