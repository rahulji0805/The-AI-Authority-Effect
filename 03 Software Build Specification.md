# Research software build specification

**Project:** The AI Authority Effect  
**Status:** Prototype specification, pending supervisor and ethics review  
**Purpose:** Reproducible web experiment comparing controlled advisor labels and direct manager–AI conflict.

## Combined experimental structure

The software will support two linked experiment modules, sharing cases and measures:

### Module A — controlled source comparison

Participants receive one advisor's recommendation per trial, randomly assigned as AI-labeled or manager-labeled. Advice content and accuracy are held identical across source labels. This estimates source-label effects without changing the advice itself.

### Module B — direct conflict

Participants receive both manager and AI recommendations, which disagree on designated trials. The condition configuration specifies which advisor is correct, and reliability is balanced across cases. Outcomes show which recommendation is followed and whether the final choice is correct.

These modules can be run as separate randomized arms in one study or as separately recruited studies. Avoid making every factor a large factorial design until simulation-based power analysis and supervisor review. Module assignment, trial-level correctness, and case versions must be generated from a frozen randomization plan.

## Research workflow and release gates

1. **Protocol lock:** finalize estimands, conditions, hypotheses, eligibility, sample-size method, exclusions, and stopping rule.
2. **Materials lock:** validate and freeze scenarios, answer key, advice wording, measure instruments, translations, consent, and debrief.
3. **Ethics approval:** no participant recruitment or real data collection before approval.
4. **Software validation:** inspect randomization, condition display, data integrity, exports, accessibility, and failure recovery using synthetic records.
5. **Pilot:** usability and comprehension only; label pilot data separately and do not merge into confirmatory data unless protocol explicitly allows it.
6. **Preregistration and release freeze:** version code/config, archive the protocol and analysis plan, then open recruitment.
7. **Analysis and paper:** report actual participant flow and results, with preregistered and exploratory analyses distinguished.

## Recommended stack

- **Web application:** Next.js + TypeScript, with server-rendered pages and accessible responsive forms.
- **Database:** PostgreSQL via Supabase; row-level security and server-only service credentials.
- **Hosting:** Vercel or institution-approved equivalent. Confirm data residency, contractual terms, and ethics requirements before selecting a production host.
- **Study configuration:** versioned JSON/YAML files for conditions, stimuli, measures, and scoring; immutable `study_version` attached to every response.
- **Analysis:** R or Python scripts in the repository; pinned package versions and a README with exact reproduction commands.
- **Repository:** Git with tagged releases; archive commit hash, config hash, and analysis version in the study manifest.

This is a proposed stack, not an approval to deploy participant data. Institutional privacy and data-location requirements take precedence.

## Participant flow

Consent → eligibility → background items → randomized module/condition → practice and comprehension → trials (initial decision/confidence → advisor information → final decision/confidence) → post-task measures → debrief.

The live participant experience must use only ethics-approved text and finalized stimuli. A development mode may display conspicuous “DEMO — NO REAL DATA” labeling and must never share the production database.

## Data model

Minimum entities:

- `study_versions`: version ID, protocol/config hashes, model version, release timestamp.
- `participants`: random pseudonymous study ID, recruitment code only if approved; no direct identifiers in the response table.
- `assignments`: participant ID, module, condition, randomization block, assignment timestamp.
- `trials`: participant ID, trial order, case ID/version, initial choice/confidence, advisor recommendation(s), displayed text, final choice/confidence, response time, completion state.
- `questionnaire_responses`: instrument ID/version, item ID, response, order.
- `events`: consent, page progression, errors, and timestamps limited to what is approved and needed.

Do not log IP addresses, full user agents, free-text personal disclosures, or external identifiers unless the approved protocol explicitly requires them. Keep recruitment IDs separate from study responses when possible.

## Security and data governance

- Use server-side authorization for admin/export routes; never expose database service keys in browser code.
- Enforce participant-level row access and admin least privilege.
- Encrypt traffic and use managed encrypted storage/backups.
- Define retention/deletion, incident response, export permissions, and access logs with the institution.
- Provide a data dictionary and de-identification plan.
- Make CSV export include a codebook, missing-value conventions, study/config version, and stable variable names.

## Reproducibility features

- Seedable randomization for development and reproducibility; secure random assignment in production.
- Versioned stimuli and advisor outputs captured exactly as displayed.
- No live generative model calls in the confirmatory experiment.
- Admin export includes the frozen condition table and codebook, but no unnecessary identifiers.
- Analysis script checks schema and emits a report separating synthetic/demo records from approved study data.

## Acceptance criteria before launch

- Consent and debrief language matches ethics approval.
- Every randomized condition is reachable and balanced according to the approved plan.
- The same source-comparison advice is byte-for-byte equivalent except for source label.
- Conflict trials have opposing recommendations and known, precomputed correctness.
- No ties/invalid cases; case order and option labels are counterbalanced as specified.
- Refresh/reconnect does not duplicate or silently alter submissions.
- Export reconstructs all participant-visible trial content and condition assignments.
- Demo mode cannot write to the production dataset.
- Accessibility and mobile usability reviewed.
- A clean synthetic dataset can be analyzed from repository instructions.
