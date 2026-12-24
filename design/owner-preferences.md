# Owner design preferences

**Personal preferences and questions, not universal design truths or adopted shared rules.** Read these before design work across our products. Test their interpretation rather than silently promoting or dismissing them.

The statements render the owner's review remarks in English. Agent interpretations live in the separate [proposal](proposals/operator-system.md). Existing shared rules remain in the [design index](README.md).

Keep SPECQ-P1 to SPECQ-P16 stable when adding later feedback. Only the owner changes a statement. An agent may flag a conflict or propose an interpretation in the proposal, with evidence and tradeoffs. A later adopted rule links back to the preference and records its scope.

## SPECQ-P1 — Icon-first clarity

**Preference:** What an icon with a tooltip can show is shown that way, not written as a word.

## SPECQ-P2 — Compact time and dates

**Preference:** Times, dates and ages use the short forms the products already define. Short, convenient information matters a great deal.

## SPECQ-P3 — Visual navigation anchors

**Question and preference:** Sections and menus carry icons (Unicode was suggested), so that people form visual anchors and navigate easily. Does Apple have principles for this?

## SPECQ-P4 — Everyday operator components

**Priority:** Lists, tables, filters and forms are among the most important elements, because an operator works with them every day. They deserve the most design effort.

## SPECQ-P5 — Reference system, with room to disagree

**References, preference and uncertainty:** Agree on a set of references. Suggested: the [Bama Mac app video](https://www.youtube.com/watch?v=gN6wl-OX8-Q) and the [Apple Design skill](https://github.com/emilkowalski/skills/blob/main/skills/apple-design/SKILL.md). The references may not be the best ones. Apple is trusted for its interfaces, but its design seems aimed at casual users, while these products are for professionals. This judgement may be wrong, and the owner's own taste does not fully match Apple's.

## SPECQ-P6 — Fast, stable live information

**Preference and example:** A page that updates all the time feels fast and stable: content and numbers do not jump, and a change is visible. Example: exchange dashboards, where a number changes color for a few seconds and shows a rise or a fall. Scrolling is native and fast and does not jump when content arrives while the person scrolls.

## SPECQ-P7 — No added direction arrow

**Preference:** A direction arrow is weak: it adds a symbol and shifts the content.

## SPECQ-P8 — Reuse TaskQ icons

**Requirement:** Use the icons TaskQ uses, so that the system is one.

## SPECQ-P9 — Searchable scope and large collections

**Requirement:** Do not show projects as a plain list; there may be 20 to 30. Controls must stay convenient for thousands of items, and for millions or more where workers and statistics are concerned.

## SPECQ-P10 — Design the development system as a whole

**Direction:** Work in large strokes. The product manages and configures development: catalogs, pipelines, statistics. A task list alone misses that purpose.

## SPECQ-P11 — Infinite scrolling with filters

**Requirement:** Use pagination only where it cannot be avoided. Everywhere else: infinite scrolling with filters.

## SPECQ-P12 — Contextual workspace personalization

**Requirement:** Any catalog, list or often used taxonomy lets the operator pin or favorite what matters to them, for example menu items or benchmarks. This is a general principle for fitting the workplace and its data to the operator, not one separate Favorites section.

## SPECQ-P13 — Design book before page composition

**Requirement and review feedback:** Start with a design book that collects controls and the approach, then compose pages from it. The review found a word repeated about ten times on one page, a centered menu without action icons, and a pile of labelled buttons.

## SPECQ-P14 — Informational popups only

**Requirement:** A popup window is only informative. A working tool with controls or a form never opens in a popup.

## SPECQ-P15 — Apply icon-first rules to return actions

**Review feedback:** A text link back to navigation can be a back arrow. Question whether it is needed at all.

This concerns a navigation Back action, not the numeric direction indicator rejected in SPECQ-P7.

## SPECQ-P16 — Distinguishable action-area surface

**Feedback on specimen 09:** The dropdown menu has no background at all. That is acceptable in general but seems not quite right; a background would be better.

This records a visual concern, not an exception to SPECQ-P14. The proposed background treatment belongs in the component reference.

## Current disposition

All sixteen entries are personal inputs. This document promotes none of them to a shared rule. The proposal lists the overlaps and conflicts with adopted rules that are known today.
