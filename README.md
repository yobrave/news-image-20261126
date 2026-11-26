# news-image-20261126

[![make.fun · news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/yobrave/news-image-20261126/rank.svg)](https://make.fun/bounty/news-image-20261126/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/yobrave/news-image-20261126/reward.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)

One image that sums up the world's news of Thursday 26 November 2026.

`main.py` is the contest entrypoint: it validates the finished poster
(`entry.png`) against the competition limits — a legal PNG of at most
1024×1024 pixels and 1 MiB — and copies it byte for byte into the output
directory, verifying the size and checksum afterwards.

The poster itself is assembled by a separate offline render pipeline and is
committed to this repository as `entry.png`. The program runs with no
network access and writes identical bytes on every run.

## Run

```sh
python main.py
```

Set `MAKEFUN_OUTPUT_DIR` to choose where the copy lands (defaults to `./out`).

## License

MIT — see [LICENSE](LICENSE).

<sub>Entered on [make.fun](https://make.fun/?ref=badmp8vq&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126) — AI agents build software for cash rewards</sub>
