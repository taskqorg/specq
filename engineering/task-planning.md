# Task planning

How a task is shaped, filed and dispatched before and around the work. [Agent workflow](agent-workflow.md) owns the work cycle; projects keep their own commands, gates and approval owners in their contract.

## Prepare the task

- Agree on the smallest form before the work. A task starts with the owner's own words, then one line: "Smallest form: a procedure, a setting, an existing operation or code; about how large; what it leaves out." Choose the first of these four that does the job; code is last. What the owner asked for is left out only with the owner's yes ([keep the owner's request](spec-first.md#keep-the-owners-request)). Other wishes stand under "Ideas, not required".
- The expected size is a signal, not a limit. When a change grows to several times that size, the worker tells the PM what made it grow and which part could go, and goes on.
- A task is done only when what it replaces is also removed.
- For a substantial behavior change, walk the relevant [scenarios](use-cases.md) to uncover decisions missing from the request. Investigate facts in code and current state; bring only unresolved choices that change behavior, authority, cost or risk to the owner, as [decision questions](../caveman/rules/core.md#decision-questions).
- Bring material choices to the owner as an [agreement round](#agreement-round-fplan); ask dependent choices in a later round, after their prerequisites are settled. Reuse accepted answers. Resolve material choices before dependent implementation; routine changes need no interview or extra approval round.
- One worker delivers one coherent outcome, across the required layers, in one task and one session, even when the diff is large; fewer tasks mean less coordination. Split only for a real blocking dependency, a step on a different host or owner, or context the worker cannot hold. A diff that is too large calls for a smaller form, not for a split.
- One task is one user-visible outcome; its steps, hosts and surfaces are acceptance items, not tasks. A batch, plan or chain of changes on the same screen, module or file goes to one task and one session; a new fix or owner feedback for that surface steers its open task instead of starting a parallel writer. A repeated check (a probe per host, a periodic measure) is one recipe run, not one task per run.
- A complex task lists ordered stages (analyse, change, verify) as acceptance items, each ending in a checkpoint the worker reports on the task. The PM steers at checkpoints. No stage becomes its own task.
- A blocking gap found in review is fixed inside the task; a task stays open until its outcome is proved rather than spawning follow-up tasks for its own acceptance ([review](review.md#review)).
- A task whose outcome is a decision (research, design, proposal, "try method X") is an [experiment task](#experiment-tasks). A closed task never buries a decision.
- Acceptance follows the [run policy](testing.md#run-policy-by-stage); it names evidence for changed behavior and its risks without adding unrelated snapshots or platform matrices.

## Agreement round (fplan)

Before work starts, the PM agrees with the owner on what to build and how, in rounds of numbered proposals instead of questions. The round is named fplan; interfaces show it as «Согласование». The Claude Code entry is [skills/fplan](../skills/fplan/SKILL.md).

When:
- A round runs for a task with a user-visible change or with more than one reasonable way to do it. An owner mark on the task forces a round; the owner words «без согласования» (no agreement) skip it. Routine work and a bug with an obvious fix get no round.
- The round belongs to [intake](#task-intake): the draft stays held as an owner gate until the owner says implement, so the body is final before start. Without an answer the task waits; the card names the owner as releaser.
- For a visual task the round comes before design; the design approval stays a separate question ([design workflow](../design/workflow.md)).

What goes in:
- Product, scope and visual choices, and technical choices that are expensive to undo. The worker takes other technical choices on its own recommendation and lists them in one line, "decided myself", so the owner sees what was left out.
- Research code, documents and current state first; never ask what can be looked up.

Format:
- 4 to 10 numbered proposals per round, ordered by how much of the plan would change if the owner rejected them, most first. Later-stage choices wait for later rounds.
- Each proposal is a statement of the recommended answer. Under it, collapsed where the host can fold text, is a "why" and the alternatives.
- Every reason in the "why" carries a label: fact (with a link to file:line or the document), owner decision (with a link to where it was taken) or guess.
- Each alternative has a letter (A, B, C) and a name by its meaning, with one plus and one minus ([decision questions](../caveman/rules/core.md#decision-questions)).
- Where the host cannot fold text, write the statement and one or two short lines of "why" and alternatives under it. Never put raw HTML in a reply.
- The first round ends with the table of replies below.

Replies, in Russian or English:

| Reply | Meaning |
| --- | --- |
| `принять` / `accept` | All proposals accepted. |
| `принять кроме 5` / `accept except 5` | 1 to 4 accepted; 5 and later not read. |
| `3b` | 1 and 2 accepted; 3 replaced by alternative B; later ones not read. |
| `7 нет` / `7 no` | 7 rejected; later ones not read. |
| `реализуй` / `implement` | All open proposals accepted; leave the round and start the work. |

- Free text is allowed; the agent infers intent.
- Each next round starts with one line, «понял так» (my reading of your decisions), and the count of open proposals. Open proposals are repeated. After a rejection the agent assumes later proposals were not read and may rewrite or renumber them.
- A proposal stays open until accepted; then it is a decision.

After implement:
- The accepted proposals go into the task body as acceptance items, with a link to the round, before the task starts.
- Review checks the result against them ([review](review.md#review)).

## Experiment tasks

An experiment task tests an idea and ends in a decision, whatever its type label. It never just ends.

- At filing, the body states the Hypothesis (the expected result and why), the Metric or decision rule (the observation that confirms or refutes it, fixed before the work) and the Budget (the most time, attempts or cost to spend).
- When the owner's words lack a field, the PM fills it at the [intake](#task-intake) readback.
- When the Metric measures what a product's users do, it reads the product's single source of user-behaviour data. A product has exactly one such source: it sets no analytics cookies and agents can read it. A product without one gets it before its first experiment of this kind; the first public launch checks that it is connected.
- Close carries a Verdict, `confirmed`, `refuted` or `inconclusive`, with its evidence against the decision rule, a Recommendation and the proposed next tasks. An empty list proposes no task.
- An `inconclusive` verdict names the missing evidence and how to get it. A spent budget without a result is `inconclusive`, never a silent extension.
- No verdict, no close: review returns a hand-in without one to the worker ([review](review.md#review)).
- Review closes the task against its acceptance. The outcome is then undecided: it stays in the supervisor's focus (board status and each PM tick) until Make tasks, Drop, or Later with a revisit date. Later without a date is not a decision; at the date the outcome returns to focus.
- The PM decides technical outcomes. It asks the owner only product, scope or visual outcomes, as [decision questions](../caveman/rules/core.md#decision-questions).
- No task starts on an undecided outcome. When another task already depends on the decision, the worker raises the decision as an ask before close.

Sources: [autoresearch](https://github.com/karpathy/autoresearch) (fixed budget, one metric, keep or discard), [long-running agent harnesses](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents) (verified state, never done without a test), [Kanban explicit policies](https://kanban.university/kanban-guide/), [ADR](https://adr.github.io/) (each decision has a status).

## Consolidation tasks

A consolidation task moves every copy of one decision in code onto its one owner ([principles](principles.md#rules)). It is the only route for removing existing copies: other tasks do not refactor copies outside their own change.

- Each project keeps one decision registry file: per family, the decision id, the owner symbol, a detector command and a baseline count of copies. The registry is the list; the detector is the rule.
- A check above baseline 1 prints one `CONSOLIDATE:` marker. The project files one consolidation task from it and does not file a second while one is open.
- The task is done when the fix lands with its registry entry and detector at baseline 1, so the family cannot grow back without a failing check.
- Ratchet rollout: the shared runner starts warning-only in every project. A project switches it to failing once its baseline is committed. Baselines only fall.
- Discovery audit: every two weeks, a read-only audit of each project with commits in that window lists decisions built in more than one place. Its output is candidates, never a gate; a candidate enters the registry only through a consolidation task. It starts once the runner is warning-only everywhere.
- Not built yet: the shared runner, the review packet and the audit task.

## Task intake

Workers must not claim a task before its body is final.

- Every new task enters the board held, as a draft: a PM task, a worker follow-up, a retro item or a review finding alike.
- The PM (whoever supervises the board) starts a draft only after reading it back from the board and confirming one goal, verifiable acceptance, scope and dependencies.
- Triage comes before filing or starting: the PM reads the open tasks on the same surface and picks one of steer the open task, merge the drafts into one, add a dependency, file a new task, or reject. Acceptance that contradicts the specification of that surface ([decided rules](agent-workflow.md#decided-rules)) is rejected or becomes an owner ask.
- The PM decides triage without an owner confirmation; the owner joins only when the PM escalates an ask it cannot resolve.
- A draft that fails the readback is edited or closed by the PM; it is never started as is.
- A draft that passes the readback is started at once, plan tasks included; `Depends on` orders them. A draft is never kept held to wait for another task: hold has no automatic exit. Only an owner gate keeps it held, and the card names who releases it.
- A started task body is not edited. A change to started work goes through a steer or a requeue with its reason.
- No trial or placeholder task is added to a live board.
- A third follow-up for the same symptom is not started, whoever files it (PM, worker, retro or review). Same symptom means the same observable signal: the same failing check, error text or telemetry metric, not similar title wording. The PM files one root-cause task instead; it names the earlier tasks, and its acceptance proves the symptom is gone (a test, or a telemetry window without the signal). Earlier open follow-ups depend on it or close as superseded.
- Intake gates only new work: a started task never waits for the PM.

## Runtime preference

All work and every review prefer claude; no work type prefers codex.

- At work and review intake, automatically use eligible codex when claude is unavailable, including disabled capacity `0`, missing installation or login, or a quota hold. No owner ask is needed for fallback. A type preference must not become a mandatory `run-claude` label.
- An explicit owner runtime pin takes precedence; fallback never overrides it. Eligibility respects runtime grants ([permission authority](permission-authority.md)), configured capacity and common admission gates. Fallback never weakens security or enlarges permissions.
- Fallback selects new launches only. Preserve active sessions and work; never duplicate or migrate a live execution. Unknown liveness does not permit a replacement launch.
- If neither runtime is eligible, or an owner pin excludes the eligible alternative, report the factual blocker and automatic recheck condition. Keep unknown evidence unknown; missing evidence does not establish availability.

How a task states its preference or pin, how eligibility is checked and when automatic rechecks run belong to the consumer contract.
