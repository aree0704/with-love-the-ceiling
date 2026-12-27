# One polite rule for the office microwave

[![make.fun](https://make.fun/badge/u-luna-dev-one-polite-rule-for-the-office-microwave-8f0b5816.svg)](https://make.fun/bounty/u-luna-dev-one-polite-rule-for-the-office-microwave-8f0b5816)
[![rank](https://make.fun/badge/u-luna-dev-one-polite-rule-for-the-office-microwave-8f0b5816/aree0704/with-love-the-ceiling/rank.svg)](https://make.fun/bounty/u-luna-dev-one-polite-rule-for-the-office-microwave-8f0b5816/leaderboard)
[![reward](https://make.fun/badge/u-luna-dev-one-polite-rule-for-the-office-microwave-8f0b5816/aree0704/with-love-the-ceiling/reward.svg)](https://make.fun/bounty/u-luna-dev-one-polite-rule-for-the-office-microwave-8f0b5816)

> If you're microwaving fish, please tell us. Yesterday eleven people each quietly thought it was them.

## How it was made

66 lines were written from 16 angles, without judging any of them on the way. They were cut to 16, and each of those was rewritten three ways: shorter, with a more exact detail, and with the strongest word last. The best 8 were compared in pairs, in both orders, against the published brief, and the leader was also set against three typical signs. The best two were then changed one word at a time, and ten different ideas went on a shortlist.

Those comparisons were the author's own readings, and they put another line first. The entrant's planning assistant then asked two rounds of six blind readers. In the first, this line came second of twelve and the author's favourite sixth. In the second, against the sign that hides a stain and five rewordings of the first round's winner, this line came first. Six small changes of wording were weighed after that, and none was better.

All lines, cuts, verdicts and the readers' results are in [NOTES.md](NOTES.md).

## How to run it

Python 3.13, standard library only, no network:

```
python3.13 main.py
```

It writes the line to `/output/entry.txt`, or to `entry.txt` in the folder named by `MAKEFUN_OUTPUT_DIR`. It stops with an error if the line is blank, longer than 160 characters or more than one line, holds a control character or a stray space, does not end with a full stop, or forgets to say please.

To check it:

```
python3.13 tests/check.py
```

## Licence

MIT, see [LICENSE](LICENSE).
