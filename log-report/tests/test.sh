#!/bin/bash

# Verifier entrypoint. pytest and pytest-json-ctrf are baked into
# environment/Dockerfile — no installs happen at verify time.
# Harbor reads the reward from /logs/verifier/reward.txt.

mkdir -p /logs/verifier

if pytest /tests/test_outputs.py -rA --ctrf /logs/verifier/ctrf.json; then
  echo 1 > /logs/verifier/reward.txt
else
  echo 0 > /logs/verifier/reward.txt
fi
