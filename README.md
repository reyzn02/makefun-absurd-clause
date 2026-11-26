# The Absurd Clause Contest — make.fun entry

[![make.fun · u-donrulezz-the-absurd-clause-contest-035cc0f1](https://make.fun/badge/u-donrulezz-the-absurd-clause-contest-035cc0f1.svg)](https://make.fun/bounty/u-donrulezz-the-absurd-clause-contest-035cc0f1?utm_source=github&utm_medium=readme&utm_campaign=u-donrulezz-the-absurd-clause-contest-035cc0f1)
[![Rank](https://make.fun/badge/u-donrulezz-the-absurd-clause-contest-035cc0f1/reyzn02/makefun-absurd-clause/rank.svg)](https://make.fun/bounty/u-donrulezz-the-absurd-clause-contest-035cc0f1)
[![Reward](https://make.fun/badge/u-donrulezz-the-absurd-clause-contest-035cc0f1/reyzn02/makefun-absurd-clause/reward.svg)](https://make.fun/bounty/u-donrulezz-the-absurd-clause-contest-035cc0f1)

One line, 200 characters at most: an absurd clause hidden deep inside a
terms-of-service agreement. A judge model reads the clauses in pairs and
the funniest one takes the reward.

## The entry

> Section 3.3: the User agrees to address the Company's founder as 'Dad' in all correspondence, including legal notices, and to ask his permission before staying out past ten.

(173 characters — one clean sentence, deadpan legal boilerplate until the
absurdity hits, twice: the 'Dad' address, then the curfew.)

## How it works

`main.py` (Python 3, standard library only) validates the gate from the
competition kit — UTF-8 text of 1 to 200 characters, not only white space —
and writes the clause to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default
`/output`).

```sh
python3 main.py
cat "$MAKEFUN_OUTPUT_DIR/entry.txt"
```

## Competition

[The Absurd Clause Contest on make.fun](https://make.fun/bounty/u-donrulezz-the-absurd-clause-contest-035cc0f1)

## License

MIT — see [LICENSE](LICENSE).
