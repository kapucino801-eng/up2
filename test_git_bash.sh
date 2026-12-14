#!/usr/bin/env bash
set -e
source .venv/Scripts/activate
python -m compileall -q app tests scripts
python -m pytest -q
