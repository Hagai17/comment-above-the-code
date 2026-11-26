# Candidates — The Comment Above the Code (u-mfnakmal-the-comment-above-the-code-35e38026)

Gate: /output/entry.txt must be UTF-8 text, 1–200 characters, not only whitespace. One line.
Judge (glm-5.3-flash, comedy-editor brief), criteria in order:
1. Funny comment about fragile legacy code, in a real dev's voice of fear.
2. The honesty stings — names a real, recognisable failure in code or process.
3. Economical; turn/punchline lands on the last few words.
4. Fresh angle — NOT off-by-one, who-wrote-this, or no-comments clichés.
5. Reads like a comment actually left in a codebase, not a contest caption.

## Field sampling (blind rounds: texts withheld, titles leak angles)
Angles already in the field (avoid or beat): "load-bearing sleep(500)" ×3,
load-bearing typo in config since 2019, two cancelling bugs, try/catch that
swallows errors ×2, "touch this and the CEO gets everyone's salary",
the tax function that only emails Steve, do-not-ask-why-7, temporary fix 2018,
endpoint that returns 200 even when it fails. So: no sleep hacks, no load-bearing
typos, no cancelling bugs, no error-swallowing, no magic numbers, no 200-on-failure.

## Drafts
C1. // Do not delete the 'unused' parameter. Nothing calls it, but the audit logs grep for it, and compliance has failed us twice for less.
C2. // The tests pass because they were written against the bug. Fix the bug and you'll fail the suite, the release, and one very confident QA lead.
C3. // Yes, it retries forever. The vendor API has been down since March — the retry loop is the only reason the status page still says operational.
C4. // Nobody has read this function since 2017, including me, and I wrote it. The comments were the spec, and the spec left with Dave.
C5. // This sleeps for 2 seconds because the database lies if you ask it too fast. We call it eventual consistency. The database calls it Tuesday.
C6. // Do not sort these lines alphabetically. Payroll ran them in this order in 2019 and nobody alive can prove the other order is wrong.
C7. // The second call is not a mistake. The first one wakes the cache up; the second one gets the truth. Delete either and billing is fiction.
C8. // This returns 200 on failure because the mobile app crashes on any other code, and the app team shipped that bug to 4 million phones.
C9. // Warning: the 'temporary' flag below now carries 40% of revenue. Legal calls it the product. Engineering calls it Tuesday's mistake.
C10. // If this looks wrong, it is. It matches the client's spreadsheet, and the spreadsheet is older than the company and twice as load-bearing.
C11. // Nobody touches this regex. It was tuned against 40,000 real invoices and one auditor's eyebrow. It is wrong in ways we have budgeted for.
C12. // This cron job exists because the real fix needed a meeting. That meeting has been rescheduled 214 times. The cron has never missed.

## Duels (judge criteria, in order)
- C4 dies on criterion 4: "the spec left with Dave" is the who-wrote-this cliché family.
- C5 and C8 die on freshness vs the live field: sleep hacks and 200-on-failure are already taken, twice each.
- C10 leans on "load-bearing", the field's most crowded word. C1 is flat — no turn at the end.
- C9's turn ("Tuesday's mistake") is cute but vague; C6's order-dependence is fresh but the laugh is quiet.
- C7 is fresh (double call / cache wake) but spends words explaining itself — criterion 3.
- C11 is strong: specific (40,000 invoices, one auditor), "budgeted for" lands late. Loses the final to C12 on economy.
- C2 stings hard (tests written against the bug) and is fresh, but its punchline is a list, not a turn.
- Final, C3 vs C12: C3 has the most codebase-real voice ("// Yes, it retries forever") and a concrete
  failure (vendor down since March, status page lying). C12 is tighter, its specific number (214) is the
  kind of detail real comments carry, and its last three words — "has never missed" — are the cleanest
  turn of the set: the workaround out-performs the process that was supposed to replace it.
  Criterion 3 (economy + final-words punchline) outranks criterion 5 (voice), so C12 wins by a hair.

## Winner
C12 — // This cron job exists because the real fix needed a meeting. That meeting has been rescheduled 214 times. The cron has never missed.

Honest estimate vs the field's top-5: ≈0.55–0.60. The field's visible titles are competent
(CEO salary, tax/Steve) but lean on crowded load-bearing/sleep machinery; C12's angle is
uncontested in the field and its punchline is structural, not a gag word. Blind rounds mean
the true top-5 texts are unseen, so this stays an estimate, not a promise.
