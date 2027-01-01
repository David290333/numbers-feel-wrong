# Learnings (newest first). Read at the start of every run, add to it at the end.

## 2027-01-01 (5 reels in the data, 0 followers, 0 shares, 0 saves: all only hints)
| reel | age | slot | views | reach | avg watch | % of length | skip |
|---|---|---|---|---|---|---|---|
| 05-birthday (imperative, voice4) | 1 d | 18:00 | 98 | 63 | 8.6 s | 82% | 33% |
| 07-deck (imperative, voice0) | <1 d | 01:00 | 165 | 121 | 7.5 s | 65% | 51% |
| 04-pizza (claim, voice1) | 2 d | 01:00 | 204 | 133 | 6.5 s | 69% | 58% |
| 01-billion (question, no voice) | 4 d | 18:00 | 149 | 96 | 8.4 s | 54% | 63% |
| 02-moon (claim, voice0) | 3 d | 18:00 | 76 | 61 | 4.9 s | 38% | 79% |
03-cleopatra is not in the data. 06 was an hour old.

- Hint: hooks that tell the viewer to DO something ("Put 23 people in a room", "Shuffle a deck") are skipped less than claims, and the first frame with many people or cards beats an almost empty one (moon).
- Hint: 01:00 gave more views than 18:00.
- Nobody has shared anything: topics must be about a person the viewer knows.

Changes made: (1) imperative hook plus a first frame full of characters; (2) own character (white bean, red scarf) and topics about friends.
Next: 10-friendship-paradox__story__voice4 (Jan 3 01:00) against 09-say-hi__imperative-hook__voice1 (Jan 4 18:00). Different slots, so compare rates and seconds, not views.

## Facts used
- 10: 92.7% of Facebook users had fewer friends than the average of their friends (Ugander et al. 2011, https://arxiv.org/pdf/1111.4503)
- 09: 8.34 billion people at the start of 2027 (DSW) / 31,556,952 s per year = 264 years, so a start in 1762

## Tools
- gen.py makes takes; voice3.py joins takes, caps pauses, cuts the loop (parts.json); story.py has the character, captions, music and reels 09-10 (`story.py 10 s 0 1.5` = stills, `story.py 10 r` = render; set PYTHONHASHSEED=0); asr.py = speech check.
- Chatterbox at seed 3 sometimes slurs; make two seeds of the short script and keep the one speech recognition reads correctly.
