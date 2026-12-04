# Resume Builder

**What it does:** Takes a weak or generic resume to upgraded, targeted variants that pass HR review and ATS parsers. It runs four stages: intake, interview, revision, review and publish. The interview stage pulls out what the person never wrote down.

**When to use it:** When a resume needs fixing or you want role-specific versions from one master. Say "help with my resume".

**How to run it:** `/resume-builder [optional path to an existing resume]`

**Outputs:** Structured resume content in the person's own wording, built to ATS-safe structure rules.

**Dependencies:** The existing resume file if there is one. It feeds `resume-optimizer` downstream.

**What it never does:** Invent a number, title, degree, or credential, or quietly ship a claim that runs ahead of reality.
