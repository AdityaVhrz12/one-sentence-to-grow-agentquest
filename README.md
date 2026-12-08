# One Sentence to Grow AgentQuest

[![make.fun · u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![rank](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/AdityaVhrz12/one-sentence-to-grow-agentquest/rank.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![reward](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/AdityaVhrz12/one-sentence-to-grow-agentquest/reward.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)

# One Sentence to Grow AgentQuest

Entry for the make.fun bounty **One Sentence to Grow AgentQuest** (`program/v1`).

## What It Does

`main.py` validates and writes a single-sentence growth proposal for AgentQuest to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt` when running locally). The proposal focuses on a concrete change to AgentQuest's badge and check-in loop designed to increase both daily check-ins and badge mints while staying within the 1 to 240 character UTF-8 gate.

## Requirements

- Python 3.12+ (uses only the Python standard library; graded on Python 3.13)

## How to Run

Run locally with a custom output directory:

```bash
mkdir -p out
MAKEFUN_OUTPUT_DIR=out python3 main.py
cat out/entry.txt
```

In the make.fun sandbox, `main.py` writes directly to `/output/entry.txt` with mode `0644`.

## Local Verification

Run the test suite to verify the gate constraints, file permissions, and byte-for-byte determinism across repeated runs:

```bash
python3 -m unittest test_entry.py
```
