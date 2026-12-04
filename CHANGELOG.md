# Changelog

All notable changes to Maraheel. Versions follow `MAJOR.MINOR.PATCH`: MAJOR when the rubric or stage rule changes meaning, MINOR for new content (playbooks, regions, sectors), PATCH for wording fixes.

## [2.0.0] — 2026-12-04
### Added
- **Claude Skill structure** (`maraheel/SKILL.md` + `references/` + `templates/`) with progressive loading, and a generated **single-file edition** (`maraheel-skill.md`) for any AI, plus `dist/maraheel.zip` for Claude.
- **8-dimension rubric** (strategy & leadership, operations, people & culture, data, technology, customer, security & governance, AI) with observable levels 0–5.
- **Deterministic stage rule** (median of core dimensions, backbone cap, gates for stages 4–5), "reached vs. complete", spread, and flags (AI ahead of foundations, shadow AI, readiness risk, security gap, tools ahead of process).
- **Question bank**: core, baseline and branch questions; quick mode.
- **Progress card** and **re-assessment mode** («رجعت» / "I'm back").
- **Size modes**: micro, small, medium, large, government, nonprofit.
- **Sector lens** that works for any sector, with example packs.
- **Regions** reference: generic method, Saudi detail, GCC/Arab and EU orientation (verify-first).
- **Playbooks** for every transition (0→1 … 4→5).
- **Prioritization** (cost of standing still from the user's own numbers, impact × effort, roadmaps by size), **change management**, **tool categories**, **AI use-case library** with risk and minimum stage, **governance** (security basics, data classes, AI one-pager, five agent layers), **business-model lens**, **handoff summary**.
- **Quality**: reference implementation of the stage rule (`scripts/score.py`), unit tests (incl. monotonicity), 8 test personas covering stages 0–4, cross-model evaluation protocol (`tests/EVAL.md`), integrity checks (`scripts/check.py`), reproducible build (`scripts/build.py`), CI workflow.
### Changed
- 360° view expanded from 5 to 8 dimensions.
- `maraheel-skill.md` is now generated from the `maraheel/` folder — edit the sources, not this file.
- Scope widened from 5–50-person businesses to organizations of any size and sector.

## [1.0.0]
- First release: single-file interview skill, five stages, 360° summary across five areas, simple plan, governance notes.
