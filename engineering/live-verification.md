# Live verification

Every agent checks its own work live on the project's dev or verification environment, signed in as the project's agent identity. This rule applies to every project; the project's contract names the environment, the agent identity and its whoami check.

## Access

- Sign in through the agent login only. Never ask the owner to sign in, share a session or open a page for the agent.
- Inside Fleet, access comes only through the project's `agentSiteAccess` target, as Fleet's `configuration.md` defines it.
- Outside Fleet, on the owner's Mac, access comes through the service token that `~/.config/ufobe-agents/README.md` describes. In Playwright, set the token headers with `extraHTTPHeaders` on a browser context for that one host only; never send them to any other host.
- Never copy token values into a repository, issue, log, screenshot or message. Describe the mechanism only.

## Procedure

1. Call the project's whoami check first. It must answer the expected agent identity. Any other answer, a sign-in page or an error stops the check: report it as a failed check with that answer.
2. Confirm which release the environment runs, and that it contains the change under test.
3. Exercise the changed behavior the way a user reaches it: the page, the request or the scenario the task names.

## Evidence

A check records, in the pull request or task report:

- the URL it used;
- the identity that whoami answered;
- the release sha the environment ran;
- a screenshot or the response body that shows the result.

## What is not a pass

A check that verified nothing is not a pass. A redirect to a sign-in page, a cached or older release, a whoami answer for another identity, an empty page or a skipped step reads as unknown or failed, never as passed ([unknown is never healthy](verification.md#unknown-is-never-healthy)).

Write and destructive actions follow the environment's own rules: [approval boundaries](agent-workflow.md#approval-boundaries) say where an agent may act with no confirmation.
