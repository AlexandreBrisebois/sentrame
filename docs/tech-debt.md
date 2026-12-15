# Technical debt ledger

Hunted 2026-12-14 on `main` at `fa63310` plus the uncommitted harness and
OpenSpec edits. Seconds and bytes are stand-ins for agent tokens.

## Zero tolerance

| Rule | Count | How counted |
| --- | --- | --- |
| Unrequested comments | 179 in 55 files | `.agents/ratchets/code-comments.json` baseline |
| Skipped tests | 0 | `skipped-tests` ratchet; `go test ./... -json`; web test summary |
| Flaky tests | 1 found and fixed | A summary test failed just after UTC midnight; reproduced with a fixture dated yesterday |
| Dead code | not measured | |

## Entries, highest value first

### TD-6: 179 comments

- Evidence: `.agents/ratchets/code-comments.json` → 179 in 55 files.
- Cause: written before the ratchet existed.
- Fix: delete file by file. Where a comment states an invariant (for example
  `internal/app/journey.go:135`), carry it into a name or test first.
- Owned files: the files listed in the baseline.
- Done when: `ratchet.py --tighten` leaves an empty baseline, and verify passes.
- Risk: losing intent.

## Leads

- `diagnostic_privacy.go`: line 15 is never executed by a test, and no test
  notices `true -> false` on line 113.
- `.svelte` files are not mutation tested, and the CRAP gate does not read them.
- `npm audit` reports 6 moderate findings in Stryker's own dependencies
  (`minimatch`, `glob`, `qs`). Development only: `npm audit --omit=dev` is clean.
- CI runs neither `go test -race`, mutation testing nor `test_local_workspace.py`.

## Not measured

Dead code, and retries from session history (no earlier transcripts; 1 fix
commit in 19).
