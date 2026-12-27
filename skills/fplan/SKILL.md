---
name: fplan
description: Agree with the owner on what to build and how before any code changes, as rounds of numbered proposals with collapsed reasons and A/B/C alternatives. Use when the user asks for fplan, /fplan, «согласование» or «раунд согласования», or when a task with a user-visible change or several reasonable ways reaches the owner.
---

# fplan

The rule is [Agreement round (fplan)](../../engineering/task-planning.md#agreement-round-fplan) in specq. Read it and follow it; this file adds nothing to it.

Steps:

1. Read the rule. Then research the code, documents and current state until more reading no longer improves the proposals.
2. Write one round: 4 to 10 numbered proposals, labelled reasons, alternatives named by meaning. Add the one line "decided myself". End the first round with the replies table.
3. Read the reply. Start the next round with «понял так» and the count of open proposals.
4. Wait for `реализуй` or `implement` before changing code, files or tasks. Then [save and link the approved revision](../../engineering/task-planning.md#approved-revision) before starting the work.
5. [Verify the outcome](../../engineering/task-planning.md#verify-the-outcome) from that revision and follow the [tracker summary rule](../../engineering/task-planning.md#tracker-summary) where applicable.
