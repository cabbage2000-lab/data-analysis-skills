# Coding Standards

## Principles

- Follow SOLID, KISS, DRY, and YAGNI.
- Respect the existing architecture and coding style. Make only necessary changes.
- Once requirements and engineering constraints are met, prioritize:
  Readability > Testability > Simplicity > Deduplication > Performance optimization.
- Avoid overengineering, premature abstraction, and premature optimization.

## Code Design

- Maintain high cohesion, low coupling, and clear module boundaries.
- Keep functions focused. Limit function length, nesting depth, and complexity.
- Reuse existing capabilities. Avoid duplicate implementations and unnecessary dependencies.
- Use precise, domain-specific names.
- Make contracts, error handling, and side effects explicit.

## Comments

- Add or update required comments in the same change as the code.
- Document public APIs and core business functions at their definitions. Explain their purpose, contracts, and relevant constraints, side effects, or failure conditions.
- Explain non-obvious business rules, complex algorithms, and compatibility constraints near the affected code. Cover ordering, concurrency, transactions, retries, and error handling where mistakes are easy to make.
- Explain why a constraint exists and what must be preserved. Use verified facts only.
- Follow the project's existing comment language and style. Default to Chinese when no convention exists.
- Avoid redundant comments that merely restate the code.
- Before completing a change, review the diff and fix missing, outdated, or misleading comments.

## Changes and Verification

- Understand existing implementations, callers, and impact before making changes.
- Preserve compatibility unless explicitly required otherwise.
- Remove code made obsolete by the change.
- Update relevant tests and add regression tests for bug fixes.
- Run appropriate checks and report any unverified behavior.

## Project Conventions

- Use `skills/data-analysis-skills/scripts/render_report.py` to embed report data. Preserve escaping for inline scripts and reject non-finite numbers in new reports.
- Convert legacy `NaN` and infinity values to `null` only when rebuilding a report with `--from-report`.
- Keep chart failures visible and show all table rows when the corresponding CDN libraries fail to load.
- After template changes, rebuild `examples/sample_report.html` as described in `examples/README.md`. Run `python3 -B scripts/smoke_test.py` and `node --test tests/report.test.cjs`.
- Use `{{data_dir}}/` for fixture paths in eval prompts. Resolve them with `scripts/prepare_evals.py`.
- Validate the source and every selected destination before `sync-to-user.sh` starts mirroring. Test installs and upgrades in a temporary `HOME`.
- Validate the staged WorkBuddy ZIP before replacing the last successful build.
<!-- project-architect-skills:conventions 912 3ca8c52a58f6d0da4bf66cd374afecd05027bc099abac24556f22d54e3aaf9a2 -->
