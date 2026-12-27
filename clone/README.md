# A clone of you that reviews your agents

Before an agent's message reaches me, a clone built from my real replies reads the draft. If I'd push back, it rejects the draft in my words and the agent rewrites it, up to two times. After that the draft reaches me with the complaint attached. If the review itself fails, the draft goes through unreviewed. That happened 52 times and isn't counted below.

From December 18 to 27, 2026 it did 1,863 reviews and rejected 1,505 of them. On first drafts alone: 691 of 947.

This folder has a small version you can run on your own logs. It's a rewrite for sharing, not the code from my system.

## Use it

Paste this into Claude Code or Codex:

```
Read clone/README.md in https://github.com/smekhov/aion-blueprint and set it up for me.
Read clone.py before you run it. Build the clone from my logs, run the eval, show me the numbers.
Then show me where you'd plug it in and wait for my yes.
```

Or by hand. You need Python 3.9+ and a signed-in `claude` CLI (or `codex`, with `CLONE_ENGINE=codex`; that path is untested).

```
python3 clone.py build --exclude work-project    # learn from your past replies
python3 clone.py eval                            # test it on replies it hasn't seen
echo "All tests passed." | python3 clone.py check --channel chat --ask "fix the login"
python3 clone.py stats
```

`check` prints the verdict and sets the exit code: `0` pass, `3` rejected, `4` the review itself failed. Treat `4` as "not reviewed", never as a yes.

## Plug it in

Put it at the one place where agent text reaches you: the function that sends the message, or a hook.

1. The agent writes a draft. Run `check` with your last request in `--ask` and a stable id in `--ref`.
2. On `3`, give the agent `claim` and `fix`, let it rewrite, run `check` again with `--attempt 1`, then `--attempt 2`.
3. Still rejected after that: deliver it with the complaint on top. A clone that blocks forever hides problems from you.

A pass means "you'd probably be fine reading this". It doesn't allow anyone to send, pay, delete or publish. That needs your own yes.

## How good is it

It misses things. Run `eval` before you trust it.

| | Caught my pushbacks | False alarms |
|---|---|---|
| My tuned version, chat, 178 held-out replies | 58% | 20% |
| This version out of the box on my logs, 36 replies | 8 of 18 | 6 of 18 |

So a rejection means "the clone thinks I'd complain". It isn't proof the draft was bad. To improve it, delete junk lines from `~/.agent-clone/examples.jsonl`, add your sharpest replies, and move `CLONE_THRESHOLD` (default 50).

## Your data

Examples and the log stay in `~/.agent-clone`, readable only by you. `check` and `eval` send the draft and a sample of your examples to the model through your own CLI account. Common key and password patterns are masked, but masking isn't perfect. Use `--exclude` for client or work folders.

## The video

[`film.html`](film.html) replays the log. Open it in a browser. One dot is one review: red is rejected, white is passed. The six exchanges are translated from Russian, and the agent lines are shortened. `film-data.js` holds times, channels and verdicts from my log, with no message text beyond those six.

The control room film in my post is in [`control-room/`](control-room/film.html). Open it in a browser: everything is drawn live by one HTML file, no AI video. It replays the same log.

- Every bright dot in a cluster is one review. Red is rejected, pale blue is passed. The faint dust and the flying cards are decoration.
- The five exchanges and the "my clone says" lines are real rejections, translated from Russian and shortened.
- The raw log, the tries, the histogram and the counters come straight from `film-data.js`.

To render it to 2160x2700 at 60 fps you need Node, `playwright-core`, a headless Chromium, ffmpeg and Python with numpy:

```
cd clone/control-room
python3 sound.py
AUDIO=mix.wav B=8 PW=/path/to/playwright-core CHROME=/path/to/chromium node render.cjs film.mp4
```

Make one from your own log with `python3 clone.py film`. The cards quote your real messages, so read them before you post.
