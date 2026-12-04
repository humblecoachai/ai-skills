# Resume Optimizer

**What it does:** Takes a finished resume or master profile plus a target job description and runs ATS semantic keyword alignment, a parser vulnerability audit, and a keyword gap analysis. It outputs a clean optimized text block and flags gaps instead of papering over them.

**When to use it:** When you have a master resume and a specific job to tailor it to.

**How to run it:** `/resume-optimizer [path to master profile] [job description]`

**Outputs:** An optimized text block, a gap list, and a parser check, in chat.

**Dependencies:** The master profile (made by `resume-builder`) and the job description.

**What it never does:** Invent credentials or skills, or edit the master file.
