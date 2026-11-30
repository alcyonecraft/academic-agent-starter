# Alcyone Academic Agent Starter (Free MIT Edition)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24644460.svg)](https://doi.org/10.5281/zenodo.24644460)

[![PyPI version](https://img.shields.io/pypi/v/alcyone-prose-lint?color=2F868D)](https://pypi.org/project/alcyone-prose-lint/)

Zero-dependency starter skill and deterministic prose linter to catch AI clichés and unfinished placeholders in academic drafts without touching your statistics.

![Academic Agent CLI Demo](assets/a3_demo.gif)

## Quickstart

Install the standalone CLI from PyPI or run the local script directly:

```bash
pip install alcyone-prose-lint
alcyone-lint sample_abstract.md --strict
# Or standalone script:
python3 lint_academic_prose_lite.py sample_abstract.md
```

- **5-State Crossref DOI & BibTeX Auditor CLI**: https://github.com/alcyonecraft/alcyone-cite-audit

Drop `SKILL-deai-lite.md` into your Claude Code, Cursor, Codex, or Antigravity skills directory, or copy [`.cursor/rules/academic-anti-hallucination.mdc`](.cursor/rules/academic-anti-hallucination.mdc) into your project's `.cursor/rules/` folder for automatic Markdown/LaTeX/BibTeX guardrails.

## Full 4-Skill + 3-CLI Suite (Launch Offer ~50% Off)

Need the full anti-hallucination `citation-verifier` (Crossref & OpenAlex API checks + retraction audit), `peer-review-rebuttal` comment ledger generator, `reproducible-analysis-guard` leakage checklist, Cursor `.mdc` rules, and the complete 25-pattern rewrite guide?

- **Alcyone Academic Agent Skill Pack**: https://alcyonecraft.gumroad.com/l/academic-agent-skill-pack?utm_source=github&utm_medium=readme&utm_campaign=a3_starter
- **Alcyone Complete Researcher Suite (7-in-1 Bundle · $69)**: https://alcyonecraft.gumroad.com/l/complete-researcher-suite?utm_source=github&utm_medium=readme&utm_campaign=a3_bundle
- **All Alcyone Research Suites**: https://alcyonecraft.gumroad.com/?utm_source=github&utm_medium=readme&utm_campaign=a3_storefront
- **Free Browser Utilities (De-AI Linter & 7 pt Font Calibrator)**: https://alcyonecraft.github.io/tools.html?utm_source=github&utm_medium=readme&utm_campaign=a3_tools
- Use code **`GITHUB20`** at checkout for an extra **20% off** (`LAUNCH20` also active).
