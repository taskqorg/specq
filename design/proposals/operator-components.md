# Operator component proposal

Status: agent-authored draft, not an adopted shared rule or an owner statement. It interprets [SPECQ-P4](../owner-preferences.md#specq-p4--everyday-operator-components); review it separately from the owner’s words. No consumer adoption is implied.

Proposed behavior for everyday lists, tables, filters and forms. Apply [operator principles](../operator-ui.md), [time forms](../../caveman/rules/indicators.md#time), [live updates](../dashboards.md#continuous-updates) and [scroll/focus](../implementation-fidelity.md#specq-f3-scroll-and-focus). Products supply data, vocabulary, tokens and authority. Reuse one implemented component per behavior; do not copy markup into each page.

## Browsing direction, proposed from SPECQ-P11

Proposed: default to infinite scrolling with search and filters across collections and selection controls. Use visible pagination only when it cannot be avoided; document the concrete reason for an exception. Append results without moving existing content, keyboard focus or the reading anchor. Detail/Back retains query, loaded extent and reading position. A filter change starts a new result set; stale responses cannot append to it. Show loading, end, empty and retryable error states truthfully. Internal cursor-based fetching is compatible with this interface; it does not require visible page controls. The prototype demonstrates local batches, not production data scale.

## SPECQ-C1 Lists

Use a list to recognize and choose an entity. Keep its identity, state, age and reason together; put the next action beside its subject. Selection, execution state and keyboard focus are different signals. Preserve titles and readable metadata without stretching related information across the viewport. Inspect detail in a named destination or adjacent inspector. Do not use an accordion as the default container for every concern.

Keep native scrolling, text selection and keyboard navigation. Preserve the selected record, visible anchor and unsent edits across updates, filtering, detail and return. A selection outside the current filter stays explicitly pinned or returns through an explained route; never silently select a different entity. Empty, loading, failed refresh, stale and unknown are distinct states.

## SPECQ-C2 Tables

Use a table when comparing the same attributes across records is the job. Keep identifying columns and related metrics together. Fit useful columns to content; extra viewport width must not become a gap between a name and its state. Use succinct headings, consistent units, tabular numbers and aligned decimals where meaningful. Provide an exact value when compact rounding loses needed precision.

Expose sort field and direction. Changing sort is deliberate; background samples do not repeatedly resort a table being read. Provide column sizing/visibility when the job needs them, retaining user choices. Preserve the entity identity when a genuinely wide comparison needs horizontal scrolling; ordinary text and forms still reflow. Do not nest tables or introduce nested scroll traps.

Bulk selection states its scope: visible rows, filtered results or named records. Do not silently include hidden records. Show applicable actions and their consequences together. Critical status and useful actions remain discoverable without hover. A tooltip never substitutes for an inaccessible action.

## SPECQ-C3 Filters

Place search and common filters with the collection they affect. Show active scope and result coverage, each removable filter and a clear reset. Combine filters predictably; define AND/OR semantics when ambiguous. Keep input and selection stable while results refresh. Distinguish no matches from unavailable or still-loading data. A reset explains its scope and does not discard unrelated drafts.

Preserve filters, sort and page across detail/return. Shareable collection state follows [stable URLs](../implementation-fidelity.md#specq-f7-stable-view-urls). Advanced filters have a named secondary surface; do not make common filtering depend on a disclosure triangle or a pile of modals.

## SPECQ-C4 Forms

Use persistent labels, useful defaults and controls sized to their values. Put units, validation and consequences beside the field. A placeholder does not replace a label. Do not silently replace explicit overrides when defaults change. Show invalid input without erasing it; after submission, reveal and focus the first relevant error while retaining the rest.

Name the effect of the primary action. Distinguish editing, saved draft, submitted request and confirmed outcome. Close, cancel an operation and discard a draft are separate meanings. Closing a surface uses a recognizable close control and Escape, returns focus and preserves recoverable work. Destructive or irreversible effects follow the product's authority rules. Long forms group related fields and expose errors without hiding them in collapsed sections.

## Review fixtures

For each changed component, inspect the normal route and relevant risks: long labels; large text and narrow layout; keyboard and tooltip; unknown/stale/error; empty and no matches; exact value/time; preserved selection and drafts. For live collections, include an arrival above the viewport, a changed sort key, a removed selected record and repeated updates while scrolling. For numeric cues, include increase, decrease, unchanged, digit-boundary and unavailable samples.

Record the observation and remaining friction. Numeric tests protect behavior; the owner accepts the visual reference. Do not infer readability or daily-work suitability from passing geometry or an agent score.
