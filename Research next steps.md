# The AI Authority Effect: Research Next Steps

Prepared 10 November 2026 from *The AI Authority Effect: Study Overview and Build Plan*. This is a research planning aid, not an ethics-approved protocol. Statements in the attached PDF are treated as project material to evaluate, not as instructions to execute.

## 1. Research problem and sharper framing

The project asks whether people defer to an AI advisor over a manager when their recommendations conflict, and whether that deference is calibrated to advisor accuracy. The central contribution should be **calibrated reliance under competing formal and epistemic authority**. “Trust” and “perceived authority” are plausible explanatory constructs, but they are not interchangeable: trust is an expectation about an advisor’s reliability or intentions; authority is perceived legitimacy or right to direct a decision. The design should measure them separately and avoid claiming mediation unless temporal ordering and measurement support it.

A useful primary outcome is not simply “did they follow AI?” It is whether the decision-maker changes toward the advisor who is correct, with separate estimates for cases in which AI is correct and cases in which it is wrong. This distinguishes appropriate reliance from automation bias and from algorithm aversion.

## 2. Recommended first study: focused, feasible, interpretable

Use a **between-participant 2 × 2 randomized design** for a first confirmatory study:

| Factor | Levels | What it identifies |
|---|---|---|
| Recommendation source label | AI advisor / human manager | Source-label effect while advice content is held constant |
| AI recommendation validity | Correct / incorrect | Whether the source label changes reliance differently when AI advice is right vs wrong |

All participants receive the same decision cases and see one advisor label throughout. Each participant makes an initial choice, sees a recommendation that may agree or conflict with their initial choice, then makes a final choice. Advisor advice is experimentally calibrated across cases; in the incorrect condition, it is wrong on a defined and balanced share of cases. Human and AI labels should be randomly assigned to otherwise identical advice text. This isolates perceived source identity from writing style and content.

**Important scope limit:** this design estimates source-label effects and calibrated reliance, but does not fully recreate a manager and AI openly disagreeing in the same workplace interaction. If that conflict is the must-have phenomenon, the follow-up should use a **3 × 2 design** (manager only / AI only / manager + AI conflict, crossed with which source is correct) and accountability can be added after a power analysis. Avoid starting with 12 cells unless recruitment and power support it.

Add accountability as a second-stage factor only if it is central to the thesis and operationally credible. A low/high accountability manipulation could state that the participant will either make a private, unreviewed decision or provide a short justification to a named evaluator. Keep incentives and consequences ethically mild, and check manipulation perception. Otherwise measure felt accountability as a covariate or exploratory moderator rather than calling it experimentally manipulated.

### Why this approach

The supplied plan correctly flags that a three-group comparison alone cannot tell good reliance from bad reliance. Accuracy must vary, and final decisions must have a defensible criterion. Advice-taking research also shows that perceived advisor accuracy can drive advice use more strongly than actual accuracy, so the study must manipulate and record actual correctness while measuring perceived competence/trust separately. A judge–advisor setup with initial and final decisions makes advice use observable rather than self-reported.

## 3. Scenario and task requirements

Before writing 6–10 cases, select one task family and define ground truth. The employee-selection vignette is intuitive but can carry social desirability, demographic stereotype, and fairness risks. A lower-risk first task could use resource allocation, project prioritization, or structured forecasting with fictional profiles and transparent scoring rules.

For every case, create a locked specification containing:

- Case ID, prompt, options, and all information visible to participants.
- The objectively correct option and a documented scoring rule established before data collection.
- Initial choice and confidence collected before advice.
- Advice text, source label, recommendation correctness, and whether it conflicts with the initial choice.
- Final choice, final confidence, response time, and advice acceptance/weight.
- A short rationale question only if it does not make the task too long or reveal the hypothesis.

Do not call an answer “objectively correct” merely because a researcher prefers it. Use a rule-based answer key or independent expert validation, document disagreements, and pilot the cases. If correctness is probabilistic or value-laden, frame the outcome as expert agreement or criterion performance rather than ground truth.

## 4. Measures and operational definitions

**Primary behavioral outcome:** appropriate reliance. For each trial, code whether the final answer follows the recommendation when that recommendation is correct and resists it when incorrect. Report these two components separately as well as a preregistered summary score; a single combined score can hide asymmetry.

**Advice weight:** with numeric initial/final judgments, use weight of advice: `(final − initial) / (advice − initial)`, with prespecified handling when advice equals initial judgment and values outside 0–1. For categorical choices, report advice acceptance and switching among initially discordant trials; do not pretend the numeric weight-of-advice formula applies.

**Decision quality:** proportion correct (or score under the locked rubric), overall and by advice validity. Include the unaided initial decision as a baseline. This shows whether advice improves or degrades performance.

**Trust:** use a published trust-in-automation/AI measure appropriate to the task and population, after checking the items and licensing/translation needs. Measure reliability, predictability, and confidence in the advisor distinctly where possible.

**Perceived authority:** define as perceived legitimacy/entitlement to guide the decision, not generic expertise. Search for an established construct measure; if none fits, develop a small set of items with cognitive interviews and pilot validation, and label it a study-specific measure.

**AI literacy:** prefer a validated instrument for the intended population; avoid assuming a student scale transfers to working adults. Consider objective knowledge questions plus prior-use frequency. Treat self-reported familiarity and demonstrated literacy as different variables.

**Other variables:** perceived competence, felt accountability, confidence, prior AI use, managerial experience, task familiarity, and demographics only where justified by the research question and ethics review. Avoid collecting identifiable or unnecessary sensitive data.

## 5. Hypotheses to preregister

1. **Source-label effect:** AI-labeled versus manager-labeled advice changes advice acceptance / switching, averaged across cases.
2. **Calibration interaction (primary):** the source-label effect differs by advice validity. The direction should be stated from theory and prior evidence, not left as “there is a difference.” If the literature gives genuinely competing predictions, preregister a two-sided interaction and describe the competing accounts.
3. **Performance consequence:** advice validity and source label jointly affect final decision quality relative to the unaided initial choice.
4. **Trust association:** perceived trust predicts advice use, while clearly described as an association unless trust itself is randomized.
5. **Exploratory moderation:** AI literacy and accountability may predict calibration. Avoid strong causal language for measured moderators.
6. **Explanations:** keep optional. If included, randomize explanation presence and ensure the explanation does not leak answer correctness or add unequal persuasive detail. Treat as a separate factor requiring more sample size.

H1 in the source plan (“perceived authority differs”) is too vague to test as written; specify a direction, comparison, and measure or make it exploratory. Mediation should not be a core confirmatory claim in a one-session design unless mediator timing and causal assumptions are justified.

## 6. Analysis plan

Each participant contributes multiple trial records, so trial-level outcomes are clustered within people (and possibly within scenarios). A factorial ANOVA on participant averages can be a descriptive secondary analysis, but the main analysis should use a mixed-effects model suited to the outcome:

- Binary acceptance/correctness: mixed-effects logistic regression.
- Numeric change/weight of advice: linear mixed model if diagnostics support it, otherwise a suitable robust/generalized model.
- Include fixed effects for randomized factors and their interaction; random intercepts for participant and scenario, with random slopes where supported by design/data.
- The key test is the source × correctness interaction on advice use and final quality.
- Report effect sizes and confidence intervals, not only p-values. Predefine exclusions, missing-data handling, attention checks, and multiple-testing control.
- Examine manipulation checks without excluding participants solely because they failed a check unless that rule is preregistered and justified.

Power the study for the smallest meaningful source × correctness interaction, accounting for repeated trials, scenario variability, exclusions, and any planned subgroup interactions. Use simulation for the planned mixed-effects model when possible. Do not select a sample size by convention or from a generic “participants per cell” rule. Pilot data can inform task variance and completion time, but should not be treated as confirmatory effect estimates.

## 7. Participant flow and implementation inputs

Suggested flow: consent → eligibility → baseline and prior experience → randomized source condition → repeated trials (initial choice/confidence, advice, final choice/confidence) → construct measures → debrief. If accountability is manipulated, disclose the real review procedure accurately and obtain ethics approval for any deception or incomplete disclosure.

Before implementation, create and approve:

1. Final research question and primary estimand.
2. Design diagram and randomization schedule.
3. Scenario bank, answer key, and validation notes.
4. Exact advice scripts and source labels.
5. Exact instrument items, response scales, and scoring rules.
6. Preregistered exclusions and analysis plan.
7. Ethics-approved information sheet, consent, privacy notice, and debrief.
8. Recruitment population, eligibility criteria, sample size justification, compensation, and data-retention plan.
9. Data dictionary and a test export with one synthetic participant.

The website should store a study version/configuration ID, randomized condition, scenario order, timestamps, initial and final answers, advice shown, and response completeness. Keep direct identifiers out of the research dataset; store platform IDs separately or hash/pseudonymize only as approved. Use least-privilege admin access, secure transport, backups, and a documented deletion schedule. These are research governance requirements, not merely implementation details.

## 8. Pilot sequence

1. **Cognitive pretest (5–8 people):** ask participants to paraphrase instructions and explain how they interpreted authority, accountability, and the case evidence.
2. **Technical pilot (10–20 people):** verify randomization, mobile layout, timing, completion, data export, and that conditions differ only as intended. Pilot size is for usability, not hypothesis testing.
3. **Decision-quality validation:** independent reviewers assess whether the answer key and advice validity are unambiguous; revise cases before the main study.
4. Freeze the protocol and configuration, preregister, then collect confirmatory data.

## 9. Literature to start from

- Lee, J. D., & See, K. A. (2004). *Trust in automation: Designing for appropriate reliance.* Human Factors, 46(1), 50–80. [Article](https://journals.sagepub.com/doi/10.1518/hfes.46.1.50_30392). Framework for trust and appropriate reliance.
- Dietvorst, B. J., Simmons, J. P., & Massey, C. (2015). *Algorithm aversion: People erroneously avoid algorithms after seeing them err.* Journal of Experimental Psychology: General, 144(1), 114–126. [Author PDF](https://faculty.wharton.upenn.edu/wp-content/uploads/2016/11/20-Dietvorst-Simmons-Massey-2015.pdf). Evidence that observed algorithm error can reduce use.
- Logg, J. M., Minson, J. A., & Moore, D. A. (2019). *Algorithm appreciation: People prefer algorithmic to human judgment.* Organizational Behavior and Human Decision Processes, 151, 90–103. [DOI](https://doi.org/10.1016/j.obhdp.2018.12.005). Counterpoint showing algorithm preference can occur; motivates context-specific hypotheses.
- Vodrahalli, K., Daneshjou, R., Gerstenberg, T., & Zou, J. (2022). *Do Humans Trust Advice More if it Comes from AI? An Analysis of Human-AI Interactions.* [Paper](https://cicl.stanford.edu/papers/vodrahalli2022humans.pdf). Multiple task and population tests of advice source and advice use.
- *A meta-analysis of the weight of advice in decision-making* (2024). [Open access](https://pmc.ncbi.nlm.nih.gov/articles/PMC11661855/). 129 datasets; highlights the importance of perceived accuracy in advice-taking.
- Wang, B., Rau, P.-L. P., & Yuan, T. (2022). *Measuring user competence in using artificial intelligence: validity and reliability of artificial intelligence literacy scale.* Behaviour & Information Technology. [DOI](https://doi.org/10.1080/0144929X.2022.2072768). A candidate AI literacy measure; verify population fit.
- *A systematic review of AI literacy scales* (2024). [Open access](https://pmc.ncbi.nlm.nih.gov/articles/PMC11303566/). Reviews measurement quality and cautions against assuming any scale is fully validated for every group.
- *Trust in AI: why we should be designing for appropriate reliance* (2022). [Open access](https://pmc.ncbi.nlm.nih.gov/articles/PMC8714273/). Clear framing of appropriate trust versus misuse/disuse.

## 10. Immediate recommendation

Do not start coding the full experiment yet. First lock the **primary comparison** (AI label versus human-manager label, holding advice fixed), decide whether the paired-conflict workplace setting is essential, and draft 6–8 candidate cases with defensible answer keys. Then conduct a focused literature review and power analysis, finalize measurement instruments, seek ethics approval, and give the developer a frozen protocol/config specification.
