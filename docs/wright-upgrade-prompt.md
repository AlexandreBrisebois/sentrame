# Prompt: bring the Sentrame harness upgrade back to Wright

Paste everything below into an agent working in the Wright repository.

---

Port a set of harness improvements from the Sentrame repository, a sibling
folder of this one (`../sentrame`), into this repository. They were built and run there; treat that code as a working
reference, not as finished Wright code. Sentrame is read-only for this task.
Do not copy Sentrame names, paths, baselines or product details. For each item,
write the test in `tests/` first, watch it fail, then port. Do not commit.

## 1. Do first: the typescript skill names a package nobody owns

`packs/typescript/skills/typescript/SKILL.md` tells agents to install
`@stryker-mutation/core`. The real scope is `@stryker-mutator`. The wrong name
was not registered on npm when checked (2026-12-14), so anyone could claim it.
Fix it, and search every pack and template for other install instructions whose
package names do not resolve. Add a test that pins the correct scope.

## 2. Go mutation testing (go pack)

Source: `scripts/harness/gomutate.py`, `scripts/harness/_gomutants/main.go`,
`.agents/mutation.d/go.json`.

- Ship these with the `go` pack, so non-Go projects get no Go files.
- No third-party tool. It never writes source files (`go test -overlay`), mutates
  only lines changed against HEAD unless `--all`, and skips mutants that do not
  compile.
- Coverage is only trusted inside function bodies. Go records none for
  package-level expressions, so those mutants are always run.
- The `_` prefix keeps the lister out of the project's `go ./...` builds.
- Tests, on a temporary module with git signing disabled: an asserted function is
  killed; a called but unasserted one survives; an untested one reports "no test
  executes it"; a package-level variable is run, not reported as unexecuted; an
  unchanged file exits 78; source bytes are identical afterwards.
- Limits to fix or state: only the file's own package tests run; a `go.mod` below
  the repository root is not handled; no mutants for `++`, `+=` or literals other
  than booleans; a surviving mutant costs one full package test run.

## 3. TypeScript mutation testing (typescript pack)

Source: `scripts/harness/tsmutate.py`, `web/stryker.config.json`,
`.agents/mutation.d/typescript.json`.

- Needs `@stryker-mutator/core` and a runner plugin as dev dependencies. For
  `node --test` that is `@stryker-mutator/tap-runner`, with
  `--test-reporter=tap` in `nodeArgs` (Node's default output is not TAP). Do not
  add dependencies without the user's agreement; without them report `blocked`.
- The config must use the `json` reporter; the script reads it, and finds the
  config by walking up from each file.
- Same contract as the Go runner: changed lines only, `--all`, exit 0/1/77/78.
  `changed_lines` now lives in `mutate.py` and both runners import it.
- Seed `exclude` entries for translation or data files and for the entry point,
  or a changed string fails the run.
- Add `.stryker-tmp/` and `reports/` to `.gitignore`, and to `.dockerignore`
  when the Docker context includes the package.
- Seen on 2026-12-14 with 10.1.1: `npm audit` reports 6 moderate findings in
  Stryker's own dependencies; none reach production dependencies. Tell the user.
- `.svelte` files are not covered: `swarm.json` `source_extensions` omits them.

## 4. Core bug: a tool that finds nothing is reported as failed

`scripts/harness/mutate.py`: a configured tool that exits 78 is turned into 1.
Add `NOTHING` to the exit codes passed through. Test with a stub tool.

## 5. CRAP gate: count measured coverage for Go

Source: `go_coverage` and `covered_enough` in `scripts/harness/crap.py`, and
`thresholds.go_coverage` in `.agents/swarm.json`.

- Go tests are named for behavior, so the name-or-import rule failed five files
  that had 74-92% statement coverage.
- A risky Go file with no direct test passes `--gate` when its package tests
  cover at least `go_coverage` percent of it. Failing tests, no `go` or no
  threshold keep the old result. `--list` and the ratchet metric stay static.
- This loosens a gate. Say so in the README, set it (Sentrame: 70) only for
  projects with the `go` pack, and tell existing installs how to add the key,
  since `--update` does not edit `swarm.json`.

## 6. Python mutation default assumes pytest

`.agents/mutation.json` ships `python3 -m pytest -x -q {tests}`. Without pytest
the runner says the project's tests fail. Have `fit.py` choose
`python3 -B -m unittest {tests}`, and report a missing test runner as such.

## 7. Go pack: race check, sleep ratchet, guidance

- Source: `.agents/features/go.json` (`go-race`). Offer it only after trying it
  at install. It needs cgo. In Sentrame it first took 360 s and failed; after the
  test fixes below it passed in 47 s with no data races.
- Source: `.agents/ratchets/go-test-sleep.json`. Ship an empty seed baseline and
  good and bad samples.
- Add to the Go skill: the "Mutation" bullet; lower slow settings (password hash
  cost, poll intervals) once in `TestMain` and pin the shipped values in a test,
  which took Sentrame's suite from 60 s to 11 s; seed large fixtures in batches
  so they stay inside production deadlines under `-race`; take an expected date
  from the data under test, not from `time.Now()`.

## 8. OpenSpec check

Source: `.agents/features/openspec.json`. When a project has `openspec/`, have
the installer add this manifest, then regenerate the feature map (a new or
changed manifest leaves the map stale). `--all` matters: `--specs` skips active
changes.

## 9. verify.py output is noisy

With many changed files, `verify.py --run` prints the full file list in the
`crap-gate` and `mutation` command lines, several kilobytes each. Echo a
shortened command and keep the full one in the record.

## 10. Optional guidance for the typescript pack

For `node --test` projects: `--test-reporter=dot` (a passing run fell from 17,059
to about 240 bytes and failures still named the test), and `hmr:false` on test
Vite servers (parallel test files collided on port 24678).

## Done when

The commands under "Developing Wright" in the README pass, changed pack versions
are bumped, and `wright <a temporary copy of a Go and TypeScript project>
--pack auto` followed by `--verify` is green. Report what you changed, what you
left out and why.
