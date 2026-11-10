# The AI Authority Effect

Research project on human decisions when AI and manager advice are presented separately or in conflict.

## Current status

Design and software specification are drafts. The scoring advisor and eight-case bank are prototypes. No participant study has been conducted; no behavioral or empirical results are available. Do not recruit participants or use the prototype for real organizational decisions.

## Project files

- `01 Study Protocol Draft.md` — protocol draft.
- `02 Research Paper Manuscript Template.md` — proposal/manuscript shell.
- `03 Software Build Specification.md` — combined design, architecture, governance, and launch gates.
- `materials/Scenario Bank Draft.md` — unvalidated fictional stimuli.
- `model/Advisor Model Specification.md` — transparent experimental model.
- `model/cases.json` and `model/recommend.py` — prototype inputs and recommendation outputs.

## Next steps

1. Review the combined two-module design with the supervisor.
2. Select the study estimand and whether the modules are separate arms or separate studies.
3. Validate cases and select published measures appropriate for the intended participant population.
4. Complete power analysis and ethics application.
5. Build the Next.js/Postgres application only against the frozen protocol and approved participant materials.
6. Pilot usability, freeze the release, preregister, and then collect data.

## Local prototype (demo only)

Requires Python 3.10+; no third-party packages are needed.

```bash
python -m app.demo
```

Open `http://127.0.0.1:8000`. The demo displays one fictional case and a model recommendation. It does not collect or save responses and is not an ethics-approved participant study.

Run logic tests:

```bash
python -m unittest discover -s tests -v
```

Current implementation covers score validation and trial construction for controlled source comparison and direct conflict. Randomized assignment, full measures, persistent storage, consent flow, admin/export, and production hosting are not implemented. Do not use the local demo for research recruitment or participant data.

## Roadmap stages

See [04 Research and Software Roadmap.md](04%20Research%20and%20Software%20Roadmap.md) for staged build gates, model/tone controls, ethics checkpoints, current stack guidance, and publication workflow. Stage 0 is prototype stabilization; this remains a demo and is not approved for human-subject data collection.

## Code hygiene

Python bytecode, local virtual environments, secrets, and build outputs are excluded by `.gitignore`. Python project and lint/format settings are in `pyproject.toml`. The runtime currently uses only the Python standard library.
