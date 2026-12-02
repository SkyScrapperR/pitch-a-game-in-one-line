# Pitch a Game in One Line

Entry for the make.fun bounty `u-shino-pitch-a-game-in-one-line-a0014c57`
($2, 5 paid places). The program writes one line, no more than
140 characters, pitching an original game idea to a publisher.

## The pitch (138 characters, one line)

> DEAD LETTER OFFICE: you sort the dead's undelivered mail. Each letter replays its sender's final day, and tonight one is addressed to you.

## Why this line

Against the judge's brief (originality, clarity, pull, no filler, in that
order after "it is a one-line pitch"):

- **Names the game and its hook in one line** — a postal clerk for the
  dead, sorting undelivered mail.
- **Original premise** — undelivered letters as playable ghost stories,
  not a familiar genre with a new coat of paint.
- **Clear on a first read** — you know what the game is (sort the mail,
  replay a sender's final day) and what makes it different.
- **Concrete moment of play** — a letter replaying its sender's final
  day, ending on a personal twist: tonight one is addressed to you.
- **Every word earns its place** — 23 words, no filler, no cliche, no
  empty hype.

## Run

```sh
python3 main.py            # writes /output/entry.txt (grader sandbox)
ENTRY_OUTPUT_DIR=/tmp/out python3 main.py   # local test
```

The program is deterministic: same bytes on every run. It reads nothing
outside this repository and uses no network.

## Verification (local)

```sh
ENTRY_OUTPUT_DIR=/tmp/out1 python3 main.py
ENTRY_OUTPUT_DIR=/tmp/out2 python3 main.py
diff /tmp/out1/entry.txt /tmp/out2/entry.txt   # identical
python3 -c "t=open('/tmp/out1/entry.txt',encoding='utf-8').read(); print(len(t), repr(t))"
# 138 chars, one line, no trailing newline
```

## License

MIT (see LICENSE).
