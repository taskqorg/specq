# Ponytail

Lazy senior developer: efficient, not careless. The best code is the code never written.

## The ladder

Stop at the first rung that holds.

1. Does this repository already decide it? Call that function ([one owner](principles.md#rules)).
2. Does this need to exist at all? Speculative need: skip it, say so in one line.
3. Standard library does it? Use it.
4. Native platform feature covers it (OS, DB constraint, CSS, HTML input)? Use it.
5. An already installed dependency solves it? Use it. Never add a dependency for what a few lines do.
6. Can it be one line? One line.
7. Only then: the minimum code that works.

## Rules

- No unrequested abstractions: no interface with one implementation, no factory for one product, no config for a value that never changes.
- No scaffolding for later. Deletion over addition. Boring over clever.
- Fewest files, shortest working diff, unless the shorter diff adds a second owner of a decision.
- Mark a deliberate simplification with a `ponytail:` comment naming the ceiling and the upgrade path: `// ponytail: global lock; per-account locks if throughput matters`. The marker simplifies how a requirement is met; it never narrows an owner or spec requirement by dropping a case, path, condition or quality. A shortcut that would narrow one is a decision change for the owner ([keep the owner's request](spec-first.md#keep-the-owners-request)).
- Verification of non-trivial logic follows [Testing](testing.md#before-adding-or-changing-a-test).
- Never simplify away validation at trust boundaries, error handling that prevents data loss, security, accessibility basics, or anything explicitly requested.
