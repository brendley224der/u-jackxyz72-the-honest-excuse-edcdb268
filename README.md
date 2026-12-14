# The Honest Excuse

Entry for the make.fun bounty
`u-jackxyz72-the-honest-excuse-edcdb268`
($2, deadline 2026-12-15T16:20:00Z).

`main.py` is pure Python standard library. It writes one line — the
excuse given to a boss for missing a deadline, inside the 1–280
character gate — to `/output/entry.txt`:

> Sorry it's late, but it's done — for three days I told standup
> 'nearly done' while mostly just worrying about it; the work itself
> took twenty minutes once panic took over as project manager.

Deterministic: same output on every run, no randomness, no network, no
input files. Candidate lines and the reasoning for the pick are in
`DRAFTS.md`.

Run it:

```sh
python3 main.py
cat /output/entry.txt
```
