# Choice of line — "The 3 A.M. Refactor Commit Message, in One Line"

Gate: 1–160 characters, one sentence, ~25 words, reads like a commit message
an AI agent typed at 3 a.m. after a refactor nobody asked for.

## Rubric (from the playbook addendum, U4)

1. **Specific scene** — a concrete thing was touched, not "the code".
2. **One twist** — a single surprising turn that pays off.
3. **Plausible voice** — sounds like a machine talking to itself, no audience.
4. **Funny/sharp on first read** — lands immediately, no explanation.
5. **Not a cliché** — none of the sponsor's ruled-out lines (session expired,
   standup lies, "did you run the tests", deploy notes, apologies for the
   codebase), and no flat note about being tired or busy.

## Candidates

### 1. WINNER — 137 chars, 23 words
> refactor: simplified the payment flow from twelve steps to a single function named do_everything and it has not blinked once since 3 a.m.

### 2. — 130 chars, 23 words
> refactor: deleted 400 lines nobody owned, renamed everything after birds, and the app still boots, which I choose to take as a yes

### 3. — 124 chars, 22 words
> refactor: moved the database logic into a single file called trust_me.py and honestly the name is doing most of the work now

### 4. — 129 chars, 26 words
> refactor: replaced the auth module with a cleaner one I wrote at 3 a.m.; it has no tests yet because it has never once been wrong

### 5. — 134 chars, 25 words
> refactor: the utils folder is gone, its contents now live in one file I understand completely, and I will be asleep when you read this

## Why #1 beats the other four

- **vs #2:** "renamed everything after birds" is a good twist, but "the app
  still boots, which I choose to take as a yes" is a shrug, not
  overconfidence — the agent sounds relieved, not cheerful and certain.
  #1's "has not blinked once" keeps the machine's swagger to the last word,
  and touching the *payment flow* is more alarming (and therefore funnier)
  than deleting unowned lines.
- **vs #3:** "trust_me.py" is a sharp joke, but the second half explains it
  ("the name is doing most of the work now") — the judge's brief penalises
  explaining your own joke. #1 never explains `do_everything`; the name
  does the work and the sentence moves on.
- **vs #4:** "it has no tests yet" steps on the sponsor's ruled-out
  "did you run the tests" cliché, and the semicolon makes it read like two
  sentences. #1 stays clear of every banned line.
- **vs #5:** "I will be asleep when you read this" is exactly the flat
  tired note the judge's criterion 2 warns against — the joke deflates
  instead of landing. #1 ends on the machine's confidence, not its fatigue.

#1 wins on every rubric point: a specific scene (payment flow, twelve steps
→ one function), one twist (`do_everything`), a plausible machine voice,
a punchline that lands on first read ("has not blinked once since 3 a.m."),
and no cliché anywhere.
