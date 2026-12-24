# Operator design-system proposal

Status: agent interpretation for discussion. The [owner's personal inputs](../owner-preferences.md) are separate. Existing rules retain their own authority; the suggestions below are not new adopted requirements. No interface or cross-product rollout is approved by this document.

## Inputs, interpretations and open choices

| Input | Existing foundation | Agent proposal | What remains to decide or test |
| --- | --- | --- | --- |
| SPECQ-P1 | [SPECQ-D4 and D11](../operator-ui.md#principles), [indicator vocabulary](../../caveman/rules/indicators.md) | Use a recognizable icon instead of a redundant word; expose its explanation on hover, keyboard focus and touch. Keep essential instructions and ambiguous concepts explicit. | Which words can disappear without guessing? Compare real-size rows and accessible names. Unicode rendering varies; do not silently replace it with unrelated symbols. |
| SPECQ-P2 | [Canonical time forms](../../caveman/rules/indicators.md#time) already exist. | Reuse the product's existing formatter and its boundary fixtures. Exact time and zone remain inspectable. | Verify every consuming surface; a formatting rule is not proof of adoption. Do not change rounding, unknown or future-time semantics as styling. |
| SPECQ-P3 | [SPECQ-D14](../operator-ui.md#principles) already groups settings with icons and labels. | Give recurring navigation destinations one stable symbol plus name; establish a semantic catalog before repeating it across products. | The owner asked about Unicode. Apple recommends familiar symbols, usually SF Symbols, not Unicode specifically. Decide actual symbols and any platform exceptions from rendered examples. |
| SPECQ-P4 | [SPECQ-D1 to D14](../operator-ui.md), [SPECQ-F3](../implementation-fidelity.md#specq-f3-scroll-and-focus) | Review a shared list/table/filter/form component specimen before further whole-page variants. [Component draft](operator-components.md) supplies candidate behavior. | List versus table depends on recognition versus comparison. Density, scope, selection, empty/error states and return need owner review. The draft is not an approved checklist. |
| SPECQ-P5 | [Workflow](../workflow.md) and [reference ownership](../implementation-fidelity.md#specq-f1-source-and-change-control) | Use selected Apple conventions, specialist operator patterns and Bama/Apple skills with explicit reasons for each adoption or rejection. | No source is a universal winner. Do not copy an entire system or equate its brand with usability. |
| SPECQ-P6 | [SPECQ-W4 to W6 and W12](../dashboards.md) and [SPECQ-F3](../implementation-fidelity.md#specq-f3-scroll-and-focus) already require stable updates and quiet cues. | Use tabular figures and stable numeric space. Update immediately, briefly emphasize only changed values, distinguish direction from improvement. Preserve record identity and visual offset; stage structural changes while reading. | Cue duration/colors and a new-items affordance are proposals. Test arrivals, removals and changed sort keys during native scroll, plus reduced motion. Unknown-to-known is not a numeric increase. |

The owner’s [SPECQ-P7](../owner-preferences.md#specq-p7--no-added-direction-arrow) rejects an extra direction arrow and the resulting content displacement. Current agent proposal: tint the existing number without adding a delta column or changing cell geometry; expose previous value and change magnitude on demand. Color selection and cue timing remain proposals.

Known conflicts with adopted rules, open until the owner decides; the adopted rule applies until then:

- The proposal for SPECQ-P7 shows direction by color alone. [SPECQ-D7](../operator-ui.md#principles) says color is never the only signal, and [SPECQ-W12](../dashboards.md) shows direction and a delta.
- SPECQ-P14 forbids working popups. The adopted view rules SPECQ-V04 and SPECQ-V14 allow a short modal.

SPECQ-P12 to SPECQ-P16 have no agent proposal yet.

## Reference roles

Read on 2026-11-08. These are guidance sources, not an approved visual specification.

- [Apple HIG: sidebars](https://developer.apple.com/design/human-interface-guidelines/sidebars): familiar symbols, meaningful grouping and navigation consistency. It also recommends disclosure controls for large hierarchies; the owner has rejected their pervasive use in this product. Do not hide this disagreement.
- [Apple HIG: lists and tables](https://developer.apple.com/design/human-interface-guidelines/lists-and-tables): readable rows, selection feedback, comparison columns, deliberate sorting and resizing. Apple explicitly covers productivity applications; “casual versus professional” is not a sufficient reason to accept or reject all its guidance.
- [Apple HIG: scroll views](https://developer.apple.com/design/human-interface-guidelines/scroll-views): native scrolling and retained context. No inference of a specific web virtualization architecture.
- [Carbon data table](https://www.carbondesignsystem.com/building-blocks/core/components/data-table): specialist reference for dense tables, toolbar scope and bulk selection. Borrow task-specific behavior only; no library installation or adoption of expandable rows follows.
- [Apple Design skill](https://github.com/emilkowalski/skills/blob/main/skills/apple-design/SKILL.md): grouping, typography, feedback and motion craft. It is a third-party interpretation, not official Apple guidance or a product design system.
- [Bama UX design](https://github.com/daveebbelaar/bama/blob/main/skills/design/ux-design/SKILL.md) and [Mac design](https://github.com/daveebbelaar/bama/blob/main/skills/design/mac-design/SKILL.md): workflow and component/surface choices for native Mac apps; adapt deliberately to web operator work. The [video](https://www.youtube.com/watch?v=gN6wl-OX8-Q) was read through its transcript; frames were not inspected.

The guessed Apple `/tables` URL returned 404; discovery located the correct `/lists-and-tables` page above. No conclusions rely on the failed URL.

## Proposed implementation sequence

1. Keep the personal profile, agent proposal and adopted shared rules visibly separate in the design index.
2. Inventory one product's existing tokens, symbols, formatters and components. Reuse the useful foundation; identify bypasses and conflicting historical instructions.
3. Build one component specimen for compact information and live-list continuity using that foundation. Pick cue parameters and glyphs as explicit proposals. Exercise real interactions, not a palette-only gallery.
4. Review the specimen with the owner. Record what is retained, revised or rejected. Only then promote the agreed interpretation and propagate it through actual consumers.

An audit may retire obsolete active advice, but must preserve historical evidence. A frozen review's score is not a design token, component reference or owner acceptance. Avoid replacing conflicting documents with another parallel normative layer.

## Latest owner correction: SPECQ-P8–SPECQ-P10

SPECQ-P8 supersedes the earlier proposed Unicode experiments for this consumer: use its canonical bundled icon catalog and established meanings. SPECQ-P9 rejects an always-visible project list; propose one searchable scope control with bounded results. Large collections require queryable indexes, stable cursor pages and aggregate queries with coverage, not loading the whole population into the browser. Trillion-record usability and infrastructure capacity are distinct and unqualified. SPECQ-P10 corrects the iteration scope: review the connected development workspace, including catalog, pipeline/context, runs/results, experiments, skills, resources and analytics. A standalone task-list study is no longer the next owner-review artifact. These implementation interpretations remain separate from the owner inputs.
