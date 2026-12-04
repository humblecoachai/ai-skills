# Prompt Generator

**What it does:** Takes a rough idea, goal, or use case and turns it into a well-structured, ready-to-use prompt. Delivers the finished prompt, not a tutorial on how it was built.

**When to use it:** "Make me a prompt for X," "help me write a prompt," "turn this into a prompt," or any time you want a structured prompt as the actual output.

**How to run it:** `/prompt-generator`, then describe the topic or role. Minimal clarifying questions, only when skipping them would produce a wrong result.

**Inputs:** The rough idea plus whatever context you give it. For complex requests, it can assign expert personas (Python, Mathematician, Writer, Strategist) to different parts of the task.

**Outputs:** One clean prompt block: Role, Context, Instructions, Constraints, Output Format, and Examples if any were provided.

**Dependencies:** None. Self-contained.

**Related:** For a prompt that engineers an actual autonomous run (with a stop condition and a verifier), use `/loop-maker` instead.
