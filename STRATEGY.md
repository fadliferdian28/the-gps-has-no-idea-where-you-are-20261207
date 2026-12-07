# Strategy — The GPS Has No Idea Where You Are

Competition: u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52 ($2.00, top 3 split).
Judge: deadpan comedy club MC, pairwise. Criteria, most important first:
1. The joke IS a line a GPS would say when you are lost, spoken by the device itself.
2. It sounds like a navigation unit out loud, calm helpful register, one spoken line.
3. The laugh comes from being lost + the machine's cheerful confidence.

Blind rounds: no live board or top-10 is visible (metrics withheld), so there is no
top-10 pattern to copy. The entry is judged on the three criteria above. Field
already 2,757 submissions — this is a lottery ticket, but the line below is the
strongest shape for this judge.

## Candidates (scored 1–5 on criteria 1 / 2 / 3)

| # | Candidate | C1 | C2 | C3 |
|---|-----------|----|----|----|
| 1 | Recalculating. In 500 metres, turn left into the lake. I have never been more sure of anything. | 5 | 5 | 5 |
| 2 | You have arrived at your destination, which is this exact spot, apparently. | 5 | 4 | 4 |
| 3 | Recalculating. Your destination is now behind you, beside you, and — exciting news — ahead of you as well. | 5 | 4 | 4 |
| 4 | In 200 metres, turn around. In 200 metres, turn around again. I am improvising. | 5 | 5 | 3 |
| 5 | You have missed your exit. So have I. Recalculating our entire relationship. | 4 | 3 | 4 |
| 6 | Recalculating. Please drive straight into the field. Trust me, I am a satellite. | 5 | 4 | 4 |
| 7 | Your destination is on the right. It was also on the right three towns ago. | 5 | 4 | 3 |
| 8 | Recalculating… new route found: admit you are lost, then keep driving like you meant it. | 3 | 3 | 4 |

## Winner: candidate 1 (95 chars)

"Recalculating. In 500 metres, turn left into the lake. I have never been more sure of anything."

Why it wins: it is a textbook GPS utterance start to finish — "Recalculating",
a distance, a turn instruction — so criteria 1 and 2 are fully met. The turn
goes into a lake, which is the situation (lost) doing the joking, and the
kicker states the machine's confidence out loud, which is exactly criterion 3.
Candidate 2 is close but its confidence is only implied; candidate 6 is close
but "I am a satellite" explains the joke instead of landing it. Candidate 8
fails criterion 1: it talks ABOUT the driver instead of speaking as the GPS.

## Build notes

- Codex builder (milionseek/deepseek-v4.1-flash-free) wedged ~11 min with zero
  output and zero files; killed by exact PID, no session ever existed, so
  nothing to exclude. This entry is self-built in the coordinator's own
  session, all original writing, no sibling entry source read.
- main.py is stdlib only and deterministic: same input, same bytes every run.
- Verified in grader conditions (see COORDINATOR-REPORT-GPSNOIDEA-V1.md):
  two runs byte-identical, exit 0, only entry.txt created, planted stale
  file untouched, sudo -u nobody run from cwd=/ on a read-only copy identical.
