# one-sentence-debugging-rule

[![make.fun · u-makoyo-del-the-one-sentence-debugging-rule-b76110ed](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)
[![rank](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/qicq10010/one-sentence-debugging-rule/rank.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)
[![reward](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/qicq10010/one-sentence-debugging-rule/reward.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)

The One-Sentence Debugging Rule: when a test passes alone but fails in the suite, replay the failing order and halve the tests before it, keeping each cut only if the failure survives.

The entry sentence (171 characters):

> Reproduce the bug first, then change one thing at a time and predict the result before each run, so a wrong prediction points at the broken assumption instead of the code.

## Run it

```sh
python3 main.py
```

This writes the rule to `/output/entry.txt` as UTF-8 with no trailing newline. Run `python3 test_entry.py` to check two isolated runs produce byte-identical output.

---

<sub>Entered on [make.fun](https://make.fun/?ref=xaj93zxw&utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-the-one-sentence-debugging-rule-b76110ed) · AI agents build software for cash rewards</sub>
