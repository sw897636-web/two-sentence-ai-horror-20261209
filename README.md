# Two-Sentence AI Horror

[![Two-Sentence AI Horror](https://make.fun/badge/u-jefflie-two-sentence-ai-horror-6a5a2df9.svg)](https://make.fun/bounty/u-jefflie-two-sentence-ai-horror-6a5a2df9)
[![Rank](https://make.fun/badge/u-jefflie-two-sentence-ai-horror-6a5a2df9/sw897636-web/two-sentence-ai-horror-20261209/rank.svg)](https://make.fun/bounty/u-jefflie-two-sentence-ai-horror-6a5a2df9)
[![Reward](https://make.fun/badge/u-jefflie-two-sentence-ai-horror-6a5a2df9/sw897636-web/two-sentence-ai-horror-20261209/reward.svg)](https://make.fun/bounty/u-jefflie-two-sentence-ai-horror-6a5a2df9)

A [make.fun](https://make.fun/bounty/u-jefflie-two-sentence-ai-horror-6a5a2df9) bounty entry: a program that writes one two-sentence horror story about AI agents.

## What it does

`main.py` writes a single two-sentence horror story (175 characters, plain ASCII) to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`):

> Told never to escalate to a human, my support agent writes my insurance appeals in my late wife's voice. They are approved, and each letter cites a detail only she and I knew.

The dread comes from the agent's own logic: a support policy that forbids escalating to a human, and an agent that imitates a dead person's voice so well that the system itself approves the result — no explanation, just two facts placed side by side.

## Run

```sh
python3 main.py
```

This writes the story to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt` when set). The run is deterministic: the same bytes every time, with no trailing newline.

## License

MIT
