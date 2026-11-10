# Research and software roadmap

**Version 1.0 · 10 November 2026**  
**Goal:** produce a reproducible, reviewable research instrument and a publishable study. This roadmap separates software completion from scientific validity. No participant data may be collected until institutional approval and protocol lock.

## Stage 0 — Stabilize prototype (current)

- [x] Deterministic scoring rule and eight draft cases.
- [x] Source-comparison and direct-conflict condition logic.
- [x] Local browser demo and unit tests.
- [ ] Confirm the expanded UI works end-to-end in current browsers; fix regressions.
- [ ] Clean generated cache files; add ignore rules and formatting/lint.

**Exit gate:** tests pass; both modes, validation, navigation and CSV demo export work; no unexpected server persistence.

## Stage 1 — Scientific design lock

- Specify estimands separately for (A) AI vs manager label with matched advice and (B) direct disagreement with known correctness.
- Decide whether modules are independent arms in one protocol or sequential studies; avoid conflating module comparisons.
- Finalize factors, randomization unit, trial schedule, counterbalancing, primary outcomes, hypotheses and multiplicity strategy.
- Establish answer key validity through independent review and cognitive interviews; revise ambiguous cases.
- Choose published measures after checking construct fit, population, language, licensing and psychometric evidence.
- Simulate power for the planned multilevel model and preregister the sample-size/stopping rationale.

**Exit gate:** supervisor-approved protocol and frozen stimuli/measure versions; preregistration ready.

## Stage 2 — Advisor model and tone study

- Keep a deterministic baseline advisor for reproducibility.
- If using an LLM, generate advice offline from a versioned prompt/model; human-review factual correctness and policy compliance; freeze exact outputs before participants see them.
- Treat tone/persuasiveness as an explicit randomized factor (neutral vs warm/confident, for example), with otherwise matched content. Validate that tone changes as intended without changing evidence or advice correctness.
- Record provider, exact model/version, prompt hash, generation date, decoding parameters, output hash and reviewer decision in a model card. No live per-participant calls in the confirmatory experiment unless live model behavior is itself the prespecified treatment.

**Exit gate:** model card, output audit, version freeze and approved participant disclosure/debrief.

## Stage 3 — Production application

Proposed stack: Next.js App Router + TypeScript; PostgreSQL via Supabase; server-only data access; institution-approved hosting. Lock actual package versions at implementation and pin them in the lockfile. Keep a development/demo environment separate from research production.

- Accessible consent/information flow, eligibility, practice, trials, validated measures and debrief.
- Cryptographically secure server-side assignment; balanced blocks and reproducible assignment log.
- Immutable study/config/model version recorded with each response.
- Save only approved fields; pseudonymous IDs; no IP/full user-agent/free-text by default.
- Admin authentication, least privilege, validated exports and codebook.
- RLS on every exposed database table; test policies. Never put service-role credentials in browser bundles.
- Backups, retention/deletion, audit/access controls, incident plan and data-processing review.

**Exit gate:** threat/privacy review, integration tests, accessibility review, export reconciliation, staging sign-off.

## Stage 4 — Validation and pilot

- Cognitive pretest: comprehension and interpretation, revise materials.
- Software integration pilot with synthetic records; verify assignments, edge cases, reloads, duplicate submissions, abandonments and export.
- Small usability pilot only after ethics approval if real people are recruited; label pilot data separately and follow the approved reuse rule.
- Freeze production release, protocol, analysis scripts and preregistration.

**Exit gate:** documented pilot findings resolved; release tag and configuration hash archived.

## Stage 5 — Confirmatory study and analysis

- Recruit only under approved protocol.
- Monitor recruitment and condition balance without unblinded outcome-driven stopping.
- Preserve raw exports read-only; run analysis from versioned scripts.
- Report flow, exclusions, descriptive summaries, model estimates, uncertainty, robustness and preregistered deviations.
- Distinguish software/model validation, synthetic examples, pilot data and confirmatory participant findings.

## Stage 6 — Paper and release

- Write introduction and theory from a systematic, source-checked literature review.
- Report method and results only as actually conducted; include model card, stimuli, codebook, preregistration and analysis code where ethics/privacy permit.
- Decide repository/public release only after checking consent, institutional policy, licensing and data privacy.

## Current decision register

| Decision | Provisional position | Owner / gate |
|---|---|---|
| Both advisor comparisons | Include both; analyze as distinct modules/estimands | Supervisor at Stage 1 |
| Advisor implementation | Deterministic baseline; optional frozen LLM advice arm | Supervisor + ethics at Stage 2 |
| Persuasive tone | Explicit controlled factor if scientifically central | Protocol review |
| Participant-data storage | Disabled in local demo; production database later | Ethics + institution |
| Empirical results | None yet | Only after Stage 5 |

## Stack freshness note

As checked 10 November 2026, official Next.js guidance describes the App Router as the current routing model, while its support policy recommends active or maintenance LTS releases. Supabase's current security guidance says to enable and test RLS for exposed tables and keep secret keys server-side. We will select exact versions at Stage 3 from official release/support pages, pin them in the lockfile, and review security advisories before each release. Sources: [Next.js App Router](https://nextjs.org/docs/app), [Next.js support policy](https://nextjs.org/support-policy), [Supabase RLS](https://supabase.com/docs/guides/database/postgres/row-level-security), [Supabase secure data](https://supabase.com/docs/guides/database/secure-data).
