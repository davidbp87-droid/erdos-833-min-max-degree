#!/bin/sh
set -e
cd "$(dirname "$0")"
nice -n 10 python3 code/solve833.py
nice -n 10 python3 code/verify833.py
