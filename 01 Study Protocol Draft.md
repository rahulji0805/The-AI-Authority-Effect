# The AI Authority Effect
## Study protocol draft v0.1 — 10 November 2026

**Status:** design draft for supervisor review. Not an ethics-approved protocol, preregistration, or report of empirical findings. The PDF supplied by the researcher is treated as a project brief; its proposed design and hypotheses are not treated as binding instructions.

## Working title

**Formal and Epistemic Authority in Human–AI Decision-Making: A Behavioral Experiment on Advice Conflict and Calibrated Reliance**

## Abstract (proposal, not results)

Organizations increasingly use AI systems to advise employees while human managers retain formal responsibility. This proposed behavioral experiment will examine how decision-makers respond when AI and manager recommendations conflict, whether reliance tracks advisor correctness, and whether perceived trust and authority help explain advice use. Participants will complete repeated, fictional project-prioritization decisions with a transparent scoring rule. They will make an initial decision, receive advice from a manager, an AI advisor, or both in conflict, and record a final decision. Advisor correctness and accountability will be manipulated or held for a later study based on feasibility and power analysis. Outcomes will include advice acceptance, final decision quality relative to the prespecified scoring rule, confidence, perceived trust, and perceived authority. Trial-level mixed-effects models will account for repeated decisions. The study will be preregistered after scenario validation, instrument selection, power analysis, and ethics review. No empirical results are available at this stage.

## 1. Research question

When people receive conflicting recommendations from a formally authoritative manager and a purportedly expert AI advisor, how does source configuration affect advice use and decision quality, and does reliance change appropriately with advisor accuracy?

### Specific objectives

1. Estimate whether participants defer to AI, manager, or a combination when recommendations conflict.
2. Distinguish appropriate reliance (following correct advice and resisting incorrect advice) from indiscriminate deference.
3. Estimate whether accountability changes advice use and decision quality.
4. Explore whether perceived trust, perceived authority, prior AI experience, and AI literacy are associated with calibrated reliance.

## 2. Conceptual distinctions

- **Formal authority:** perceived right or organizational legitimacy of the manager to direct the decision.
- **Epistemic authority:** perceived expertise or competence in the task.
- **Trust:** expectation that an advisor is reliable/predictable for the task. Trust is not the same as authority or liking.
- **Advice use:** observable movement from a pre-advice to post-advice decision, or acceptance of a recommendation.
- **Appropriate reliance:** stronger use of correct than incorrect advice, evaluated against an independently specified criterion.
- **Decision quality:** quality of the final choice under the task's prespecified scoring rule.

## 3. Proposed design

### Recommended confirmatory design: 3 × 2 between-participant factorial with repeated trials

| Factor | Levels | Operationalization |
|---|---|---|
| Advisor configuration | Manager only; AI only; Manager + AI conflict | Who provides advice; in conflict trials the two recommendations oppose one another |
| Advice validity pattern | AI is more accurate; manager is more accurate | Across a balanced bank of trials, which source has the higher prespecified proportion of correct recommendations |

Accountability should be added as a third randomized factor (low/high) only after a simulation-based power analysis supports the resulting 12 cells and ethics review approves the manipulation. If not, use one standardized accountability instruction and measure perceived responsibility. This keeps the first study feasible while preserving the core conflict question.

**Key implementation point:** “AI more accurate” is a property of the advisor's recommendation pattern across trials, not a claim that the AI is generally superior. The answer key must be fixed before data collection. Use multiple trials per participant and counterbalance case versions so individual case difficulty is not confounded with advisor source or correctness.

### Important limitation

A 3 × 2 between-participant experiment estimates the effect of being assigned to an advice environment with a particular reliability profile. It does not separately identify every trial-level source × correctness interaction unless correctness is also randomized within participant or across counterbalanced versions. The final design and estimand must be chosen with the statistician/supervisor before power analysis. A mixed design (advisor configuration between participants; correctness manipulated within participants) is an alternative, but increases learning and demand effects.

### Procedure

1. Participant information and consent (approved wording).
2. Eligibility and brief baseline: work/managerial experience, prior AI use, task familiarity.
3. Random assignment to advisor configuration and reliability condition.
4. Practice decision with no advisor; comprehension check.
5. Repeated trials: review fictional case → initial choice and confidence → view advice → final choice and confidence.
6. Post-task measures: perceived trust, competence, formal/epistemic authority, felt responsibility, and AI literacy.
7. Attention/manipulation checks, debrief, withdrawal/contact information.

## 4. Task and the proposed advisory model

### Task family

Use **fictional project prioritization** rather than real hiring, employee evaluation, or any consequential employment decision. Each project profile contains four features with disclosed weights (for example, expected impact, feasibility, urgency, and resource cost). The answer key is the option with the highest prespecified weighted score. The project labels and profile values are fictional and contain no protected-group attributes.

Before the main study, an independent reviewer should check that instructions are understandable and that each case has a clear answer under the displayed scoring rule. If there is no defensible single answer, do not describe the outcome as objectively correct; use a justified multi-criteria score or expert-agreement criterion.

### Model to build for the experiment

For the first study, build a **transparent deterministic scoring model** as the AI advisor, not a black-box trained model. It will:

- Read the same structured case information available to participants.
- Compute a weighted score from a versioned, preregistered formula.
- Recommend the highest-scoring option.
- Return a fixed-format recommendation and, only if the explanation condition is approved, a faithful explanation of the score components.
- Log model version, input case ID, score vector, recommendation, and displayed text.

A separate script will generate the manager recommendation and controlled disagreement/correctness patterns. The “AI” label must be explained honestly in the debrief as a research simulation/model. Do not imply that a production AI system or actual organizational manager generated the advice if that is not true.

**Validity manipulation:** generate advice conditions from the locked case bank. If deliberately incorrect recommendations are used, ensure they are clearly part of a low-stakes fictional task, specify the error rate in the protocol, and debrief participants. Never alter the answer key after seeing participant data. Keep advisor wording length, confidence, and tone matched so those features do not become hidden manipulations.

### Why a transparent model first

The research question concerns how people respond to AI as an authority cue and whether reliance is calibrated. A deterministic model provides reproducible, auditable recommendations and makes correctness known. A learned model would add training data, model drift, and opaque error sources without being necessary to test the initial behavioral question. Any later claim about a trained predictive model would require separate training/validation data and out-of-sample performance evaluation.

## 5. Hypotheses (confirmatory draft)

H1. In conflict trials, source configuration changes which recommendation participants follow.

H2. Participants' advice use is sensitive to advisor reliability: they show greater reliance on the more accurate advisor, particularly in the conflict condition.

H3. Advice configuration and reliability jointly predict final decision quality relative to the initial unaided choice.

H4. Higher perceived task-relevant trust and epistemic authority are associated with greater use of that advisor's advice. These are explanatory associations unless separately manipulated.

H5. Accountability may change the relationship between advisor configuration/reliability and advice use. Confirmatory status depends on whether it is randomized and powered.

H6. AI literacy and prior AI use are exploratory moderators; do not assume higher literacy always improves calibration.

Before preregistration, specify directional predictions for H1–H3 from the literature review or make a clearly justified two-sided test. Avoid vague hypotheses such as “authority differs.”

## 6. Outcomes and measures

### Primary outcome

On conflict trials, whether the final choice follows the manager, follows the AI, or follows neither. Analyze only trials where the initial choice did not already match both advisors; define this eligible set in advance.

### Key behavioral outcomes

- **Advice switching:** whether final choice changes from initial choice toward an advisor's recommendation.
- **Advisor-specific acceptance:** whether final choice matches each advisor's recommendation.
- **Decision quality:** whether final choice is optimal under the locked scoring rule; compare against the initial unaided choice.
- **Confidence:** initial and final confidence on the same response scale.
- **Response time:** captured as a process measure, not interpreted as decision quality by itself.

Report correct-advice and incorrect-advice trials separately. A combined “appropriate reliance” index may be secondary, with formula and range fixed in preregistration.

### Psychological measures

Use published measures where an instrument fits the construct, task, language, and participant population. Verify item wording, scoring, permissions, and validity before use. In particular:

- Select a task-appropriate trust-in-automation measure.
- Measure perceived competence separately from trust.
- Define perceived formal authority and epistemic authority separately; if adapting/developing items, conduct cognitive interviews and report this as study-specific measurement.
- For AI literacy, consider objective knowledge items plus self-reported familiarity; a self-report scale alone is not demonstrated ability.
- Measure felt accountability after the task to verify the manipulation/experience.

No unverified or invented scale items are included in this draft.

## 7. Analysis plan (provisional)

The final analysis plan depends on the exact randomization scheme. For repeated binary trial outcomes, use mixed-effects logistic regression with fixed effects for randomized factors and their interactions, and random intercepts for participant and scenario. For advisor choice across three categories, use multinomial mixed modeling if supported, or preregister a simpler set of contrasts. For decision quality, use a suitable generalized mixed model. Include planned baseline controls only when justified; randomization is the basis of causal inference.

Report estimated marginal probabilities, contrasts, uncertainty intervals, effect sizes, and model diagnostics. Predefine missing-data handling, exclusions, attention-check logic, stopping rule, and multiplicity handling. Avoid relying on a sequence of uncorrected ANOVAs. Do not claim causal mediation from post-treatment trust/authority measures without a design that supports the assumptions.

### Power and sample size

Do not set N yet. First choose the exact estimand, number of conditions, number of trials, plausible baseline rates, and smallest effect of interest. Then conduct simulation-based power analysis for the planned mixed-effects model, including participant and case variability, expected attrition, and planned exclusions. Pilot data should inform task feasibility and variance, not serve as confirmatory evidence.

## 8. Scenario validation and pilot

1. Draft 8–12 fictional project cases with structured features and answer keys.
2. Independently verify scoring and confirm options are distinguishable.
3. Cognitive pretest with a small number of volunteers for comprehension and interpretation.
4. Revise and freeze stimuli before the technical pilot.
5. Pilot the website with synthetic records and a small usability sample; inspect randomization, displayed condition, logs, and exports.
6. Register the protocol and analysis plan only after supervisor and ethics approval.

Pilot participant counts are for feasibility, not hypothesis testing; choose them based on institutional requirements and study logistics.

## 9. Ethics and data governance checklist

- Obtain the relevant institutional ethics review before recruitment.
- Use approved consent, privacy, withdrawal, debrief, and compensation language.
- Keep the scenario fictional and low stakes; avoid actual employee selection or sensitive personal data.
- Describe any deception/incomplete disclosure and debriefing for review.
- Collect only data needed for approved aims; separate recruitment identifiers from research responses.
- Set access control, retention/deletion schedule, encryption, backups, incident procedure, and data export format with the institution.
- Preregister the hypotheses, sample size/stopping rule, exclusion rules, conditions, measures, and analysis before confirmatory collection.

## 10. Paper structure for the eventual submission

1. Title, abstract, keywords.
2. Introduction: workplace AI, formal vs epistemic authority, advice-taking, appropriate reliance; identify precise gap.
3. Theory and hypotheses.
4. Method: design, sample, stimuli, model, measures, procedure, ethics, preregistration.
5. Results: participant flow, exclusions, manipulation checks, primary models, robustness/sensitivity analyses.
6. Discussion: interpretation against hypotheses and prior work, practical implications, limits, future work.
7. Conclusion, references, appendices (materials, codebook, model specification, analysis code).

Sections 4–5 cannot be filled with empirical claims until data are actually collected and analyzed. If the project ends before recruitment, submit it as a proposal/protocol and label it accordingly.

## 11. Decisions for supervisor review

1. Is the central phenomenon direct manager–AI conflict, or the more controlled source-label effect?
2. Is a transparent scoring model acceptable as the study's simulated AI advisor?
3. Is accountability essential for the first study, or a follow-up factor?
4. Which participant population and language are intended?
5. Which institution/ethics committee governs recruitment and storage?
6. Does the supervisor prefer a study proposal now, followed by a results paper after data collection?

## References to verify and expand

Lee, J. D., & See, K. A. (2004). Trust in automation: Designing for appropriate reliance. *Human Factors, 46*(1), 50–80. https://doi.org/10.1518/hfes.46.1.50_30392

Dietvorst, B. J., Simmons, J. P., & Massey, C. (2015). Algorithm aversion: People erroneously avoid algorithms after seeing them err. *Journal of Experimental Psychology: General, 144*(1), 114–126. https://doi.org/10.1037/xge0000033

Logg, J. M., Minson, J. A., & Moore, D. A. (2019). Algorithm appreciation: People prefer algorithmic to human judgment. *Organizational Behavior and Human Decision Processes, 151*, 90–103. https://doi.org/10.1016/j.obhdp.2018.12.005

Vodrahalli, K., Daneshjou, R., Gerstenberg, T., & Zou, J. (2022). Do Humans Trust Advice More if it Comes from AI? An Analysis of Human-AI Interactions. https://cicl.stanford.edu/papers/vodrahalli2022humans.pdf

A meta-analysis of the weight of advice in decision-making. (2024). https://pmc.ncbi.nlm.nih.gov/articles/PMC11661855/

Wang, B., Rau, P.-L. P., & Yuan, T. (2022). Measuring user competence in using artificial intelligence: validity and reliability of artificial intelligence literacy scale. *Behaviour & Information Technology*. https://doi.org/10.1080/0144929X.2022.2072768
