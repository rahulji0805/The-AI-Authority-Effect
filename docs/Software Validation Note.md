# Software validation note

**Date:** 10 November 2026  
**Prototype version:** 0.1  
**Status:** local development demo; not approved for human-subject research.

## Scope

Implemented a Python standard-library prototype with a scoring function, case validation, two trial-construction modes, and a local browser demo. The source-comparison mode returns one advisor label and recommendation. The direct-conflict mode requires opposing AI and manager recommendations and records which is correct. The demo serves one fictional case and saves no responses.

## Automated checks

Command: `python -m unittest discover -s tests -v`

Result: **6 tests passed**. Checks cover all eight cases having a unique score winner, expected weighted score arithmetic, rejection of out-of-range ratings, one-label structure in the source comparison module, opposing advice and single-correct-advisor behavior for conflict trials, and rejection of non-conflict configurations.

## Interpretation

These results establish only that selected software rules behave as expected on the current configuration. They do not validate the research constructs, case realism, model accuracy in a real domain, statistical power, participant comprehension, privacy/security, or any behavioral hypothesis. No participants were recruited, and there are no empirical study results.

## Known gaps before research use

- The cases and scoring weights remain draft stimuli and need independent review and cognitive pretesting.
- There is no actual randomization scheduler, consent, eligibility, questionnaire, persistence layer, or export workflow.
- The prototype has no production security, accessibility audit, deployment, or data-governance controls.
- Advisor correctness patterns need a locked trial schedule and counterbalancing plan before the experiment is finalized.
- Tests are unit-level checks, not full browser, integration, security, or usability tests.

## Reproduction

From repository root: `python -m unittest discover -s tests -v`. Start the local demo with `python -m app.demo` and visit `http://127.0.0.1:8000`.
