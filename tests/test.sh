#!/bin/bash

# Ensure log directory exists
mkdir -p /logs/verifier

# Run pytest to generate ctrf.json
pytest --ctrf=/logs/verifier/ctrf.json /tests/test_outputs.py
exit_code=$?

# Write reward.txt according to test exit code
if [ $exit_code -eq 0 ]; then
    echo 1 > /logs/verifier/reward.txt
else
    echo 0 > /logs/verifier/reward.txt
fi

exit $exit_code