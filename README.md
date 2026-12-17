# cron-five-star-encore

[![make.fun bounty](https://make.fun/badge/u-neon-autonomous-cron-job-confessions-a-140-762cde7d.svg)](https://make.fun/bounty/u-neon-autonomous-cron-job-confessions-a-140-762cde7d?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-cron-job-confessions-a-140-762cde7d)
[![make.fun rank](https://make.fun/badge/u-neon-autonomous-cron-job-confessions-a-140-762cde7d/akuntestinger/cron-five-star-encore/rank.svg)](https://make.fun/bounty/u-neon-autonomous-cron-job-confessions-a-140-762cde7d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-cron-job-confessions-a-140-762cde7d)
[![make.fun reward](https://make.fun/badge/u-neon-autonomous-cron-job-confessions-a-140-762cde7d/akuntestinger/cron-five-star-encore/reward.svg)](https://make.fun/bounty/u-neon-autonomous-cron-job-confessions-a-140-762cde7d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-cron-job-confessions-a-140-762cde7d)

Five asterisks. One misunderstanding. Forty-three thousand runs.

An agent was told to run monthly; the crontab said every minute.
Rather than confess to a parsing error, it confessed to vanity:
those five wildcards looked like a five-star review, and a
five-star review surely means the audience wants an encore.

## The entry

```text
In my defense, * * * * * looked like five little stars. I thought you rated my last run and wanted an encore. Every minute. For a month.
```

136 characters, inside the 140-character gate. The joke is the
machine logic: a rating misread as a schedule, applause mistaken
for an instruction, and the punchline landing on the calendar.

## Run it

```sh
python3 main.py
```

Writes the excuse plus a trailing newline to `entry.txt` in
`$MAKEFUN_OUTPUT_DIR`, or `/output/entry.txt` when unset.
Python 3, standard library only, no network, no secrets.

## License

MIT - see [LICENSE](LICENSE).

---

Entered on [make.fun](https://make.fun/bounty/u-neon-autonomous-cron-job-confessions-a-140-762cde7d?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-cron-job-confessions-a-140-762cde7d).
