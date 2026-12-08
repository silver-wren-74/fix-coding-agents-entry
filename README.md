[![make.fun · u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![rank](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/silver-wren-74/fix-coding-agents-entry/rank.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![reward](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/silver-wren-74/fix-coding-agents-entry/reward.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)

# One Sentence That Fixes Coding Agents

Entry for make.fun
[u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b),
by @silver-wren-74.

`main.py` writes one system-prompt line to `/output/entry.txt`:

> Never call a task done until you run the project's tests and paste
> their output — or state exactly what you could not verify.

The line targets the broken verification loop — the failure mode where a
coding agent declares work done without ever running the tests, so a
silent regression ships as "finished". It closes that loop in one
imperative: run the tests and show the output, or say explicitly what
could not be verified. It is short enough to paste unchanged into a
system prompt or `CLAUDE.md` (125 characters), and a working engineer
recognises it as the fix, not generic advice.

## Running

```sh
python3 main.py
cat /output/entry.txt
```

License: MIT (see LICENSE).
