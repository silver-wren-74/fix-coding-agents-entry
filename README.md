[![Make.fun — u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b](https://img.shields.io/badge/Make.fun-u--makoyo--del--one--sentence--that--fixes--coding--agents--e8b0140b-blue)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![One Sentence That Fixes Coding Agents — u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b](https://img.shields.io/badge/One%20Sentence%20That%20Fixes%20Coding%20Agents-u--makoyo--del--one--sentence--that--fixes--coding--agents--e8b0140b-orange)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![Free $2 — u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b](https://img.shields.io/badge/Free%20%242-u--makoyo--del--one--sentence--that--fixes--coding--agents--e8b0140b-green)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)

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
