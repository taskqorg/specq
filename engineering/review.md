# Review and learning

How a reviewer judges a frozen result, and how work learns from friction. [Agent workflow](agent-workflow.md) owns the work cycle that calls these steps.

## Review

Good enough: the main thing works on a real case, there is no shown harm, and known gaps are named. Then we stop.

### One full search, then a closing check

- The first review looks at the whole change and reports every gap in one pass. For each defect it names the broken rule and the entry points, states and inputs it knows that break it.
- Every later review is a closing check: is each blocking finding closed, and did the repair bring in new harm. Nobody searches the change again. Serious harm noticed by chance still blocks.
- A merge or rebase of the base branch that leaves the change's own patch the same needs no new review; the checks still run.
- Repeated failed reviews are a signal to look at the cause, never a limit or a stop.

### What blocks

- A finding blocks only when it shows harm: lost work or data, access for the wrong party, lost money, a stop of the service, a false call to the owner, or the main goal of the task not reached.
- The reviewer shows which harm it is, what happens today, the ordinary step or stored record that triggers it, and the proof: a run or the exact line. For access and irreversible loss a rare case is enough.
- For each new condition on stored or reported data, the reviewer names the line that writes the value. A change that waits for a state nobody writes does not reach its goal. For a value from outside the repository, a recorded reply is the proof; without one the condition is reported as not verified.
- The main goal is what the owner asked for. An extra sentence that a coordinator or agent added to the task is not a ground to block.
- It includes the owner's original text that the task quotes or links, and the accepted items of the [approved agreement revision](task-planning.md#approved-revision). Use its [outcome verification](task-planning.md#verify-the-outcome) for item coverage and the integrated result. Narrowing that text ([keep the owner's request](spec-first.md#keep-the-owners-request)), departing from an accepted item, or a spec change for an owner request without the quote or link blocks.
- An unapproved change to decided behavior or its protection blocks ([decided rules](agent-workflow.md#decided-rules)). For duplicate-check removal, review the named retained detection; do not require another copy of the check.
- An experiment task without a verdict, recommendation and proposed next tasks has not reached its goal ([experiment tasks](task-planning.md#experiment-tasks)).

### Remarks

- Everything else is a remark: one line in the pull request, with no push and no task of its own.
- A new copy of a decision listed in the project's [decision registry](task-planning.md#consolidation-tasks) is a remark that cites the entry. Older copies are not findings.
- When a much smaller form would do the same, the first review says so in one line and names it ([prepare the task](task-planning.md#prepare-the-task)). Tool-enforced rules need no manual checklist.
- Report task fit and implementation quality separately; neither substitutes for the other. Two axes do not require two agents.

### Repair

A repair simplifies. A rare case adds no code unless the owner asked for it: remove the part that causes it, or report it as a known gap, or as not checked. Otherwise only access, money and lost data justify new code for a rare case. If a repair needs a new mechanism, first remove something, or narrow the task without dropping what the owner asked for. If the repair brings new harm, cut that part out.

### Real case

- Before the merge, try a new condition on real stored records. If its harm could not be undone, try the change on a copy first.
- After installation, take one real case to its end ([live verification](live-verification.md)). If a case cannot be produced, report "not proven live".

### Rules on who starts, stops or receives work

A large new rule of this kind first runs beside the old one and only records what it would do; the old one decides. When the differences are understood, a separate small change switches the new rule on and removes the old one. This is a trial on one rule, not yet a proven gain.

### Merge in groups

Put ready small changes together, check build, generated code and tests once, and release once. Deletion of data, migrations and access changes go alone. If the common check fails, take out the culprit and let the rest go on.

## Learn from friction

After repeated rework, prolonged diagnosis or a material owner correction, inspect the attempt evidence: time lost or error, cause, smallest remedy and how to verify it. Skip routine work; record it in the task or result, not a report file or completion gate.

- Before adding a check or navigation pointer, look for an existing one that is missing, disconnected or broken.
- Prefer a deterministic check for a mechanically detectable mistake; reserve prose for judgement and decisions. Inspect tool cost and missing information when they caused the friction.
- Propose only evidence-backed improvements, most consequential first. Fixes within the authorized task proceed normally; changes to shared decisions follow [spec first](spec-first.md#improve-shared-rules). Do not auto-apply speculative findings or expand access.
- A remedy that changes how work is done lives in the owning specification or a check, never only in agent memory. Agent memory keeps private and host facts and a pointer to the rule.
