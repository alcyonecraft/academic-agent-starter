---
name: academic-deai-editor-lite
description: "Starter skill to remove English AI prose clichés and process narration from academic abstracts while preserving exact numbers."
---

# Academic De-AI Prose Editor (Starter Edition)

1. Never alter reported sample sizes, p-values, confidence intervals, or deliberate hedging.
2. Delete hollow filler ("delve into", "tapestry", "testament to", "paradigm shift", "paving the way") instead of swapping synonyms.
3. Strip process narration ("as requested", "per the reviewer", leftover `TODO`/`TBD` tags).
4. Run `python3 lint_academic_prose_lite.py <draft.md>` before finalizing any abstract or cover letter.
