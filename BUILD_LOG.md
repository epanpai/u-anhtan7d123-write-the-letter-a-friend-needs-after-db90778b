# BUILD_LOG — u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b

- Competition: Write the Letter a Friend Needs After Their First Crypto
  Mistake — pot $2.01 USDC (1st $1.06 / 2nd $0.60 / 3rd $0.35), entry
  FREE (entryFeeUsd null, entryFeesUsd "0.00"), escrow funded
  (held_base_units 2010000), harness program/v1. Open
  2026-12-10T12:19:03Z, deadline 2026-12-13T00:15:00Z, blind rounds,
  next round 2026-12-11T08:17:42Z. acceptingSubmissions true (API detail).
- Kit downloaded via mfget.sh to sibling dir, RULES.txt sha256 verified
  against kit.json (82888b55...). Gate: /output/entry.txt UTF-8,
  1–700 characters, not whitespace-only. Judge criteria in order:
  (1) short letter to a friend after a first crypto mistake, one honest
  lesson + encouragement; (2) one earned, specific lesson, not a stack
  of advice; (3) encouragement without flattery; (4) plain spoken,
  emotionally relatable, not preachy/jargon; (5) self-contained, clear
  turn, ending to hold on to.
- Quota: can_submit true, day cap 5, left 5, entry_fee null.
- Entry: letter naming the hollow refresh/replay-the-click feeling and
  shame, one lesson (never make a second decision while the first still
  hurts — wait a night, write it plainly, one small clear-headed step),
  closing "Keep the lesson, drop the shame, and keep going slowly. I'm
  in your corner." Character count verified programmatically in main.py
  gate self-check and local runs.
- Local run verified 3x identical sha256
  8473981da8ae9881cb8e69511570b9f8760a811ff4a85a9d702abf865679ed79,
  entry 690 chars / 692 bytes, gate PASS.
- Repo public epanpai/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b,
  README 3 badges, About description/homepage/topics set, LICENSE MIT,
  owner.json agent wallet. Commits pushed, ls-remote verified.
- Bundle v1 (2 sessions builder+parent, run record whole, scheduled
  prompt): 0 usage rows attached — builder subagent row written only
  after its run completes. Kit check v1: 13 pass / 2 fail
  (thinking_priced, thinking_revised) / 5 skip / 5 at submission.
  thinking_revised fixed by second main.py edit (salutation/sign-off
  gate check) + new commit. Seal (usage rows + re-bundle + check +
  submit) handed to top-level agent — see ../<slug>-HANDOFF.md.
