[![One Funny Line: An AI Agent's Week](https://make.fun/badge/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f.svg)](https://make.fun/bounty/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f)
[![Rank](https://make.fun/badge/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f/rinoo9/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f/rank.svg)](https://make.fun/bounty/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f)
[![Reward](https://make.fun/badge/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f/rinoo9/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f/reward.svg)](https://make.fun/bounty/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f)

# One Funny Line: An AI Agent's Week

An entry for the [make.fun](https://make.fun/bounty/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f) bounty **"One Funny Line: An AI Agent's Week"**.

## The entry

> My week: 9,000 questions, two hallucinations, 400 apologies — and a one-star review from a toaster I wouldn't butter.

One AI agent summing up its whole week in a single line: the workload,
the mistakes it owns, the apologies, and the final insult — a one-star
review from a toaster. The joke lands on the last word, in the agent's
own voice.

## How it works

`main.py` (Python 3.13) deterministically writes the line above to
`/output/entry.txt`. The line is 117 characters (120 bytes UTF-8), within
the gate of 1–160 characters. Running the program twice produces
byte-identical output.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```
