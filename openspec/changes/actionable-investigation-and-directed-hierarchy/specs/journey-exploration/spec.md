# Spec Delta

## MODIFIED Requirements

### Requirement: Visual occurrence-time selection
The owner SHALL select historical time ranges using retained-record histogram bars and a shared two-handle selection track. Discovering traffic SHALL NOT require knowing an identifier.

#### Scenario: Read the histogram and its selection
- **WHEN** the owner views the histogram while a graph has from or to bounds
- **THEN** green denotes only the included interval
- **AND** histogram context is independent of those bounds, uses protected bounded reads and discloses units, expiry and partial results

#### Scenario: Select without dragging
- **WHEN** the owner selects a time range without a pointer
- **THEN** keyboard controls, quick ranges and optional exact UTC inputs remain available

#### Scenario: Use a known identifier
- **WHEN** the owner already knows an identifier
- **THEN** a compact Find ID action is available alongside optional advanced exact-time controls

#### Scenario: Slice observed traffic
- **WHEN** the owner drags a range or adjusts a keyboard handle and releases it
- **THEN** the selected UTC interval updates the same graph query while preserving other filters and captured journey boundaries

#### Scenario: Discover a visit without knowing its ID
- **WHEN** the owner selects a stage and inspects journeys by path, time and outcome
- **THEN** Follow this visit scopes the graph without typing an identifier, and the X returns to all traffic


## ADDED Requirements

### Requirement: Qualified minimal-instrumentation exploration
The workspace SHALL support goal-free discovery and investigation of safely distinguished, explicitly correlated client navigation from a qualified centralized standard-browser telemetry setup. Custom business events, per-feature tracking calls, known IDs and configured completion goals SHALL NOT be prerequisites. Unsupported context or labels SHALL be explained without fabricating paths.

#### Scenario: Navigation and error without business instrumentation
- **WHEN** a qualified setup supplies distinct safe navigation labels with session/tab context, including backtracking and a correlated browser error
- **THEN** the viewer can discover the observed path, select supporting journeys, inspect its ordered occurrences and error evidence, and return without supplying an ID or configuring a business event or completion goal
- **AND** errors alone do not close the journey or establish business failure

#### Scenario: Received event lacks screen distinction or correlation
- **WHEN** received browser events lack supported retained screen distinctions or explicit session/tab context
- **THEN** the workspace identifies the available names and missing distinctions/context, offers received-evidence inspection and explains the supported integration or mapping recovery
- **AND** it does not recover omitted URLs, infer visits from traces or nearby timestamps, or claim distinguishable screen paths from identical event names

#### Scenario: Supporting telemetry stays out of the navigation path
- **WHEN** the qualified setup also supplies errors, request spans or informational/performance observations
- **THEN** its declared collection or goal-free mapping policy selects eligible navigation and retains supported diagnostics separately
- **AND** resource loading, HTTP success and unrelated log emission do not silently become user actions, goals or persistence claims

### Requirement: Occurrence-focused backward investigation
The workspace SHALL reuse supported paths-into projections to inspect actual preceding evidence for a selected occurrence or last retained navigation observation. It SHALL preserve target identity, query context, captured boundaries and forward chronology across examples, timeline, trace return and supported references. Selecting an inspection target SHALL NOT configure a goal or hide available recovery.

#### Scenario: Inspect a particular repeat
- **WHEN** a viewer chooses the second A in a retained A to B to A to C journey as the backward-inspection target
- **THEN** supporting evidence identifies that second occurrence and its actual preceding path, the timeline focuses it, and return restores the same target and query
- **AND** later retained C remains reachable without changing captured outcomes or conflating the two A occurrences

#### Scenario: Last observation is not a proven departure
- **WHEN** a viewer investigates journeys by their last retained eligible navigation observation
- **THEN** bounded examples identify their active, inactive, explicit-exit, configured-goal or limited-evidence state as supported
- **AND** missing continuation, truncation, gaps and source/display cutoffs cannot be reported as a proven exit, abandonment, completion or failure

#### Scenario: Error anchor and unavailable target
- **WHEN** a viewer inspects preceding evidence for a linked diagnostic, or a selected occurrence expires
- **THEN** supported diagnostic membership and later continuation remain available without inventing a navigation step or causality, and expired targets explain unavailability with safe return to retained context


### Requirement: Typed exact identifier investigation
The workspace SHALL offer discoverable exact-ID lookup for anonymous client session scope, journey and trace IDs. Input SHALL be bounded, type-labeled and scoped to the authorized app/generation and visible query constraints. Displayed usable IDs SHALL offer Copy and the applicable Open or Filter action. Lookup SHALL never use fuzzy matching or broaden authorization.

#### Scenario: Session ID supplied by the app
- **WHEN** a viewer copies a supported anonymous session ID and chooses its ID type in Find ID
- **THEN** the graph filters by exact scope equality, displays the accepted ID type, app and remaining constraints, and offers a reversible clear action
- **AND** distinct tab/journey boundaries remain visible rather than merging everything into one person or path

#### Scenario: Journey and trace IDs
- **WHEN** the viewer opens a displayed journey ID or pastes a known retained trace ID
- **THEN** the exact authorized journey or trace opens with its evidence/interpretation context and a route back, without treating that ID as a session scope

#### Scenario: Invalid or absent match
- **WHEN** input is invalid or no retained evidence matches current constraints
- **THEN** the interface distinguishes invalid input from no authorized retained match, names active constraints and offers explicit safe recovery
- **AND** it neither enumerates other apps nor claims the session never existed, and known expiry, missing modeling and limited coverage are explained only when evidence supports them

### Requirement: Persistent scoped investigation state
Accepted ID type/value, query, criterion, selected view and evidence focus SHALL survive supported view switches, backtracking and reload within the current authorized app context. Persistence SHALL not place raw IDs in ordinary URL/query/referrer paths or retain evidence payloads. App/access changes and expiry SHALL invalidate obsolete state; saved references SHALL revalidate safe query context.

#### Scenario: Follow evidence and return
- **WHEN** a viewer narrows by scope, opens a matching occurrence, inspects its trace and returns
- **THEN** the graph/timeline restores the accepted filters, matching criterion, selection and valid focus/scroll without converting trace exploration into a new session query

#### Scenario: Reload or change app
- **WHEN** a viewer reloads a supported investigation or switches app/generation
- **THEN** reload restores only valid same-context state and app changes cannot apply or disclose a previous app's ID or evidence
- **AND** stale asynchronous results cannot overwrite the new context

### Requirement: Task-directed matching and timeline
Matching journeys and Journey timeline SHALL carry the originating question, criterion and matching occurrences into selectable ordered evidence. They SHALL offer follow-scope, occurrence/diagnostic drilldown and reversible return. Goal-free observations SHALL remain valid; configured completion SHALL identify its rule and evidence rather than imply success from the last event.

#### Scenario: Investigate a repeat
- **WHEN** a viewer selects a repeated stage or path and opens a matching example
- **THEN** the timeline opens that journey at its matched occurrence, preserves all repeat identities and offers its relevant trace/diagnostic and return to the same criterion
- **AND** newest-first examples remain labeled as examples rather than representative samples

#### Scenario: No preselected journey or configured goal
- **WHEN** timeline has no exact journey selection or matching journeys have no configured goal
- **THEN** timeline offers bounded criterion-aware selection with a clear task, and matching evidence states goal-free observation without inventing conversion or forcing goal setup

#### Scenario: Recovery and disappearing evidence
- **WHEN** an error is followed by recovery or selected detail expires
- **THEN** supported continuation remains inspectable, unsupported diagnostic causality stays unresolved, and expiry explains the unavailable evidence with a safe backtrack or retry action

### Requirement: Directed occurrence hierarchy
Hierarchy SHALL represent uninterrupted observed ordered prefixes with directed edges, separate semantic-stage and path-node identity, and retained provenance. Repeated stages SHALL remain distinct occurrences. Diverged prefixes SHALL not merge into a fabricated rejoin or imply an unobserved full path. Layers SHALL mean progression, not elapsed time or causality.

#### Scenario: Return loop and shared suffix
- **WHEN** retained paths include A to B to A to C and A to D to C
- **THEN** the returned A is a distinct path occurrence, later C nodes remain distinct by prefix and stage-wide cross-reference identifies their common stage without joining the paths

#### Scenario: Aggregate path ambiguity
- **WHEN** separate journeys supply A to B and X to B to C
- **THEN** hierarchy cannot imply that a journey followed A to B to C, and selecting an edge opens only its supporting prefix members

#### Scenario: Uncertain client order and overlapping requests
- **WHEN** client observations lack reliable source ordering or linked client requests overlap
- **THEN** hierarchy discloses navigation order uncertainty, keeps tabs separate and does not turn supporting request spans into successive navigation steps or causal parent/child claims

### Requirement: Bounded hierarchy evidence and endings
Hierarchy SHALL disclose branch/depth/source/display limits, populations, units and versions. Start, configured goal, explicit exit, inactivity, missing continuation and display cutoff SHALL remain distinct. Omitted branches and rare paths SHALL remain reachable through bounded expansion or exact lookup. Grouping SHALL preserve original occurrences and gaps.

#### Scenario: Deep rare branch
- **WHEN** the default branch or depth limit hides a rare matching path
- **THEN** its omitted support and cutoff are explicit, expansion or exact-ID lookup reaches retained evidence, and no cutoff becomes a journey ending or zero traffic

#### Scenario: Switch layout and access alternative
- **WHEN** a viewer switches from occurrence hierarchy to stage-aggregate Force/Sankey or uses the keyboard/list alternative
- **THEN** semantic stage, filters and criterion remain identifiable, the changed node/relationship units are explicit and exact occurrence evidence remains accessible

### Requirement: Compact actionable investigation presentation
ID access, investigation purpose, state and recovery SHALL fit the existing compact workspace/disclosure patterns with EN/FR task parity and accessible controls. Material warnings SHALL remain concise and visible; details SHALL be available on demand. Tools destinations, direct views and graph-first space SHALL be preserved.

#### Scenario: Compact and accessible investigation
- **WHEN** Find ID, matching evidence and hierarchy are used at desktop, 390 CSS pixels or 200% native zoom in either language
- **THEN** labels, 44px targets, keyboard focus, dismissal/return and structured evidence remain usable without adding permanent header rows or explanatory walls
- **AND** the normal historical fixture retains the existing 165px desktop and approximately 201px phone canvas-start budget, with intentional narrowing/material warnings accounted for separately
