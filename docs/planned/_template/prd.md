# <Feature name>: PRD

<!-- What and why, from the user's point of view. No technical terms: no endpoints, tables, components or libraries. About 150 lines at most. Target users, product-wide success metrics and product-wide privacy rules live in docs/product/product-prd.md: link to it, don't repeat it. Delete these comments. -->

## Context

<!-- What is missing or painful today, for whom, and why it matters. -->

## Users

<!-- One sentence naming the target group (the ICP from the product PRD), then who does what, in plain nouns. -->

**Target group**: <the ICP in one sentence, with a link to the product PRD>

- **<User>**: <what they do in this feature>

## User stories

<!-- One story per thing a user wants from this feature: "As a <user>, I want <action>, so that <reason>." -->

- As a <user>, I want <action>, so that <reason>.

## Scope

<!-- What this feature delivers in each phase of the product PRD's scope. What it never does goes under "Out of scope". -->

- **<Phase>**: <what the feature can do then>

## Flow

1. <One action or decision per step>
2. ...

```mermaid
flowchart TD
  A[<First step>] --> B{<Decision>}
  B -- yes --> C[<Outcome>]
  B -- no --> D[<Outcome>]
```

## Rules

<!-- Grouped per action. Each rule must be testable: someone can check whether it holds. -->

### <Action, e.g. Adding a note>

- <Rule>

## AI and privacy

<!-- In plain words: what the AI does in this feature and what the user sees of it (labels, sources, approval). Which personal or health data the feature touches, and which consent or legal protection applies. No AI? Write "No AI" and still name the data. -->

- **AI**: <what the AI does here, or "No AI">
- **Data**: <which personal or health data this feature touches>
- **Protection**: <consent, access limits or legal rules that apply>

## Success metrics

<!-- 2 to 4 metrics specific to this feature, each tied to a layer of the product PRD's success metrics. Every metric is measurable and has a target. -->

| Layer                        | What we measure | Target   |
| :--------------------------- | :-------------- | :------- |
| <Layer from the product PRD> | <Metric>        | <Target> |

## Out of scope

- <Thing we won't do>: <one-line reason>

## Open questions

- <Functional question still to answer>
