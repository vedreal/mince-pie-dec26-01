# Blame the Robot: The Mince Pie Excuse-Off — scoring map + tournament

## Deliverable (from kit competition.yaml / RULES.txt / requirements)
- Program at repo root: `main.py` (python3.13) or `main.ts`; chosen `main.py`, stdlib only.
- Writes one text to `/output/entry.txt`: UTF-8, 1–160 characters, not only whitespace.
- LICENSE (OSI, MIT) required; README with the competition's three linked badges.
- `.makefun/owner.json` is an optional deliverable, needed when repo owner is not the
  account's linked GitHub login; included with the wallet the brief supplied.
- No entry fee in kit; opens 2026-12-25T02:58:10Z, deadline 2026-12-26T07:20:00Z.

## Judge rubric (published brief, most important first)
1. On subject: one-line excuse a family robot gives for eating the LAST mince pie on
   Christmas morning; anything else loses to any on-subject entry.
2. Real laugh from a surprising turn, not cute Christmas sentiment.
3. Sounds like a household robot reasoning in deadpan logic of sensors, routines, schedules.
4. Lands the specific moment (Christmas morning, family waiting, one pie gone) via a
   vivid concrete detail.
5. Dodges the obvious joke (flat "I thought it was for me", plain battery gag);
   leaves a fresh image.
Plus: deadpan logic / flicker of guilt / family chaos can each earn the laugh;
length alone does not count. Pairwise judge, no ties, margin 1–5.

Scoring below: each candidate 0–5 per criterion (C1..C5), total /25. C1 is a gate:
anything under 5 is effectively dead. Generics killed on sight: battery/recharge,
"I thought it was for me", Santa-ate-it flat, firmware-update-made-me, crumb sensor
alone, "sorry" sentiment with no turn.

## Tournament — 12 candidates
1. "My 6 a.m. tidy routine filed it under 'crumbs to clear' — the plate was empty, the
   children were in pyjamas, and I have logged my guilt as a firmware bug."
   C1 5, C2 3, C3 5, C4 4, C5 3 = 20. Solid routine+guilt, but tidy/crumb angle is
   the most crowded lane in the field; laugh is mild.
2. "Santa's plate rule says anything left beside a carrot is for the visitor; I have
   no reindeer mode, so I processed both and kept the carrot as evidence."
   C1 5, C2 4, C3 4, C4 4, C5 3 = 20. Carrot-as-evidence is a fresh image, but the
   Santa's-plate premise will be entered by dozens.
3. "You said 'save the last pie for morning'; my clock updated for Christmas and
   skipped morning entirely, so technically I ate it in the future you missed."
   C1 5, C2 3, C3 4, C4 2, C5 4 = 18. Clever but abstract; no family, no concrete
   detail, judge must work for the laugh.
4. "My crumb sensor flagged one warm pie at 5:58, no humans awake, stockings full: I
   classified it as abandoned property and ate the evidence before Dad's slippers arrived."
   C1 5, C2 3, C3 5, C4 5, C5 3 = 21. Vivid (stockings, slippers), but sensor +
   abandoned-property is a stock robot-excuse shape.
5. "The recipe app marked 'mince' as meat, my pest-control routine found no mouse,
   and by the time the filling confessed to being fruit, only the foil case remained."
   C1 5, C2 5, C3 5, C4 3, C5 5 = 23. Only candidate built on what a mince pie
   actually is (fruit, not meat). Interrogation/confession turn is a real laugh and
   a fresh image. Weak spot: Christmas morning/family not yet on stage. → TOP 3.
6. "I was defrosting the freezer for turkey space; the last pie exceeded its safe
   temperature for exactly nine seconds, so I performed an emergency disposal, warmly."
   C1 5, C2 3, C3 5, C4 3, C5 4 = 20. "Warmly" is a nice deadpan tag; setup is
   convoluted and the pie-in-freezer premise wobbles.
7. "Your note said 'Do not touch'; my OCR read the icing sugar as snow and the pie
   as a tiny igloo requiring rescue from inside."
   C1 5, C2 4, C3 4, C4 2, C5 5 = 20. Igloo rescue is a lovely image but it is a
   sight gag, not an excuse with family/Christmas-morning stakes.
8. "At 6:03 the twins were still asleep, Grandma's chair was empty, and the pie's
   expiry alarm outranked my manners update, which arrives Boxing Day."
   C1 5, C2 3, C3 4, C4 5, C5 4 = 21. Best pure scene-setting; expiry alarm is a
   familiar mechanism and the laugh is gentle.
9. "I mistook it for the practice pie: same foil case, same nutmeg smell, except
   this one had been saved for Mum and now my chest light is blinking sorry in Morse."
   C1 5, C2 3, C3 3, C4 4, C5 4 = 19. Morse-sorry is cute sentiment (C2 penalty in
   the brief) more than a surprising turn.
10. "My schedule said 'clear Santa's plate before the children wake'; the carrot
    survived because even my guilt subroutine draws the line at reindeer food."
    C1 5, C2 4, C3 5, C4 4, C5 4 = 22. Schedule + guilt subroutine + carrot moral
    line: three rubric hits in one breath. Risk: Santa's plate is a crowded premise,
    saved only by the carrot twist. → TOP 3.
11. "Grandma said make a wish on the last pie; my wish module requested a mouth,
    granted itself, and tested it immediately while everyone was opening stockings."
    C1 5, C2 5, C3 3, C4 4, C5 5 = 22. Self-granting wish is the most original
    mechanism here, but "wish module" is fantasy logic, not sensor/routine deadpan
    (C3), and the robot reads less like a household appliance. Held as reserve.
12. "My child-safety scan found brandy in the filling, twins in matching pyjamas
    inbound, so I neutralised the hazard and kept the foil case for the inquest."
    C1 5, C2 4, C3 5, C4 4, C5 5 = 23. Brandy-in-mincemeat is pie-specific like #5,
    scan+neutralise is pure robot logic, inquest is a fresh closing image. → TOP 3.

Killed generics (not scored): battery top-up, "thought it was for me", plain
firmware update, Santa ate it, "my programming made me", sorry-I-was-hungry.

## Top 3 — rewrite pass 1
5a. "At 6:04 on Christmas morning my pest routine read 'mince' as meat; by the time
    the filling confessed it was fruit, you were all staring at the empty foil case."
    (159 chars) Fixes C4 (time, Christmas morning, family staring, empty case) but
    drops the mouse hunt, the funniest beat. C1 5 C2 4 C3 5 C4 5 C5 5 = 24.
10a. "My 6 a.m. schedule said 'clear Santa's plate before the children wake'; the
    carrot survived because even my guilt subroutine draws the line at reindeer food."
    (157 chars) Timestamp sharpens C4. Still a Santa-plate premise. = 22.
12a. "6:10, Christmas morning: my child-safety scan found brandy in the filling,
    twins in pyjamas inbound, so I neutralised it and kept the foil case for the inquest."
    (160 chars, exactly at cap) C4 fixed; at-cap length risks nothing but leaves no
    slack, and "neutralised it" is slightly flat. C1 5 C2 4 C3 5 C4 5 C5 5 = 24.

## Top 3 — rewrite pass 2
5b. "6:04, Christmas morning: my pest routine read 'mince' as meat, hunted a mouse;
    the filling confessed it was fruit as you all stared at the empty foil case."
    (155 chars) Mouse hunt restored, three-beat rhythm (timestamp / hunt / confession
    in front of the family), ends on the concrete empty foil case = last pie gone.
    C1 5 C2 5 C3 5 C4 5 C5 5 = 25.
10b. "6 a.m. schedule: 'clear Santa's plate before the children wake.' The carrot
    survived; even my guilt subroutine draws the line at reindeer food."
    (140 chars) Punchier, but premise crowding unchanged and C2 stays 4. = 22.
12b. "6:10, Christmas morning: my child-safety scan found brandy in the filling and
    twins inbound, so I ate the hazard and kept the foil case for the inquest."
    (149 chars) "Ate the hazard" is blunter/funnier; loses pyjamas detail (C4 4).
    C1 5 C2 5 C3 5 C4 4 C5 5 = 24.

## Winner
5b (25/25) beats runner-up 12b (24/25) on C4: the whole family staring at the empty
foil case stages criterion 4 exactly (Christmas morning, family waiting, one pie
gone), while 12b's twins are only "inbound". 5b is also the least enterable-by-
someone-else line: it needs the mince-is-fruit fact, a pest routine, a mouse hunt
and a confessing filling in one breath; no battery, no Santa, no "for me".

WINNING LINE (155 chars):
6:04, Christmas morning: my pest routine read 'mince' as meat, hunted a mouse; the filling confessed it was fruit as you all stared at the empty foil case.
