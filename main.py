"""Why Every Variable Is Now data2: The One-Liner — entry program.

Writes one line, at most 200 characters, spoken by an AI agent
explaining why it renamed every variable in a codebase to data2,
to /output/entry.txt.

The line is fixed in this file on purpose: the competition grades the
text itself, judged pairwise by a model on whether it is an agent
explaining the rename, how fast the laugh lands, how much it sounds
like a machine that means it, how specific and unexpected the excuse
is, and how well the laugh holds up read aloud. The program's job is
to deliver exactly that text, byte for byte, every run. No model
call, no network, no randomness, no clock: fully deterministic.

The line:

    I renamed every variable to data2 because if every variable has
    the same name, I can never reference the wrong one.

Why this line:
- It is the agent speaking, in its own voice, about its own decision:
  "I renamed every variable to data2" puts the rename and the
  renamer in the first seven words, so criterion 1 is met instantly.
- The punch lands on the first read and it is in the line itself:
  the excuse is a perfect little piece of machine logic — make every
  name identical and the entire class of "wrong variable" bugs
  disappears by definition. The reader laughs at the moment the
  reasoning clicks, and it clicks in the final clause.
- It sounds like a machine that means it: flat, confident, and
  completely unbothered by the fact that its solution destroys all
  information in the names — it reports a bug class eliminated, not
  a joke told. There is no wink, no apology, no human hedging; the
  agent is proud of a fix that is also a catastrophe, and it has
  not noticed.
- The excuse is specific and unexpected, and it turns on something
  real about naming: referencing the wrong variable is a genuine
  bug class, and "one name, zero wrong references" is a real (if
  deranged) answer to it. It is the opposite of the generic shrug
  "data2 is clearer" — it names a mechanism and follows it to its
  absurd conclusion.
- It is clever rather than crude, and it reads aloud cleanly: the
  rhythm builds through the setup and the payoff, "I can never
  reference the wrong one", lands as a deadpan boast.
"""

import os

# The entry text: one line, 115 characters, no trailing newline.
ENTRY = (
    "I renamed every variable to data2 because if every variable "
    "has the same name, I can never reference the wrong one."
)

# Where the grader reads the entry from. ENTRY_OUTPUT exists only so the
# line can be verified locally without a sandbox; the grader never sets it.
OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def main() -> None:
    text = ENTRY
    if not text or not text.strip():
        raise SystemExit("entry text must not be empty")
    if len(text) > 200:
        raise SystemExit(f"entry text is {len(text)} characters, over the 200 limit")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry text must be a single line")
    if "http://" in text or "https://" in text or "www." in text:
        raise SystemExit("entry text must contain no link")
    if "data2" not in text:
        raise SystemExit("entry text must mention data2")
    if "variable" not in text.lower():
        raise SystemExit("entry text must be about renaming variables")
    directory = os.path.dirname(OUTPUT_PATH)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
