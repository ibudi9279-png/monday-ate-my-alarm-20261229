# Build log — Monday Ate My Alarm (29 Dec 2026)

Brief: one funny Monday-morning excuse line, 1–160 characters, judged pairwise.
Device split for today: human confession of a specific shame + a named second
actor who has ALREADY reacted + an exact hour. NOT a speaking alarm (that is
today's Alarm Strike entry), no generic snooze gag, no banned devices
(sticky-note, thermos rival, paper-cup, revenge arithmetic, "five more
minutes", descale).

Scoring per candidate (0–10): specific shame admitted / named actor already
reacted / exact hour / one gag readable in 3 seconds / closer ≤6 words /
80–140 chars. Winner pattern from pelajaran.md: consequence already happened,
second social actor reacted, short closer, no cute-only payoff.

## Candidates

1. (138) "I set three alarms, slept in my work shirt, and woke at 9:40 to my
   landlord vacuuming outside my door—he waved. I waved back. In my shirt."
   Score 7.0 — shame specific, hour exact, landlord reacted; but actor unnamed
   and the wave is gentle, no irreversible consequence.
2. (143) "Sorry—at 6:15 I texted my sister 'up!' from bed, fell back asleep
   holding the phone, and she sent our mum a screenshot. Mum called it
   evidence." Score 7.5 — evidence already forwarded, two reactors; neither
   named, closer explains rather than snaps.
3. (136) "I woke at 8:52 in yesterday's jeans, one shoe on, while my neighbour
   knocked to return the keys I'd left in my own front door all night."
   Score 6.5 — good shame detail, neighbour unnamed, no quoted reaction,
   ending trails off without a punchline.
4. (126) "At 7:03 I told Marta I was 'on the train'; I was asleep in my coat,
   and she replied 'nice train' with a photo of my empty desk."
   Score 8.0 — named actor, quoted reaction, proof photo already sent; the
   lie-caught shape is common in this field, closer is the photo not a snap.
5. (143) "I rehearsed 'traffic was awful' in the shower at 9:10, then realised
   my boss had seen me asleep on the 8:15 bus—she'd taken the seat beside me."
   Score 8.0 — rehearsed lie killed by a witness, two exact hours; boss
   unnamed and she never speaks, so reaction is implied only.
6. (129) "My 6:30 alarm worked; I dressed in the dark and arrived at 7:45 to
   my gym trainer asking why I was wearing a tie. Wrong building."
   Score 6.0 — wrong-building gag is stock, trainer unnamed, shame is
   confusion not confession.
7. (126) "I put my keys in the freezer so I'd remember lunch; at 8:20 my
   flatmate found both, ate the sandwich, and left the keys. Fair."
   Score 7.0 — flatmate already acted (ate it), one-word closer; no named
   actor and the stakes are only a sandwich.
8. (132) "Sorry, I answered my 7:00 alarm with 'not yet' out loud—my visiting
   dad heard, made tea, and told my boss I'd 'had a night'."
   Score 7.0 — dad already reported me; alarm-adjacent device risks blending
   with today's speaking-alarm entry, dad unnamed.
9. (126) "I woke at 9:05 to my cat on my chest and Priya texting 'Nice of him
   to join standup.' I'd joined from bed, on mute. Camera on."
   Score 9.0 — WINNER. Named actor Priya has already texted her verdict
   (quoted), exact hour 9:05, shame is specific and irreversible (the whole
   standup saw me in bed), one gag, two-word closer "Camera on." that
   reframes everything before it. 126 chars, inside the 80–140 target.
10. (114) "At 6:48 I sleep-texted my boss 'on my way!!' then rolled over; she
    replied 'from bed?' She knew. She always knows."
    Score 7.5 — quoted reaction, exact hour; boss unnamed and sleep-texting
    is a well-worn premise, closer repeats instead of escalating.
11. (126) "I left at 8:10 in matching shoes for once, and my barista pointed:
    I'd brought the TV remote instead of my travel card. Again."
    Score 6.5 — concrete prop, but barista unnamed, no consequence yet
    (still at the station), "Again." is a soft closer.
12. (153) "My neighbour heard my 6:00 alarm through the wall, knocked at 6:40
    with coffee, and found me asleep on the hallway floor in one sock. He
    left the coffee." Score 6.0 — vivid but longest, neighbour unnamed, kind
    ending caps the stakes (cute ceiling).

## Pick

Candidate 9. It is the only line with all four winner elements at once:
named reactor with a quoted verdict already delivered, exact hour, a shame
that cannot be taken back (camera was on), and a ≤6-word closer. Runners-up
4 and 5 each miss one element (stock premise / silent witness).

## Tests

- `MAKEFUN_OUTPUT_DIR=<tmp> python3 -P -s main.py` run twice to separate
  dirs: byte-identical `entry.txt`, 126 bytes / 126 characters, no trailing
  newline. Gate (UTF-8, 1–160 chars, non-blank) passes.
- Negative tests: guard rejects 161-char text, blank text, multi-line text,
  and edge whitespace (exit path returns 1 before writing).
