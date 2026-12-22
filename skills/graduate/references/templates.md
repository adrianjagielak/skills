# Templates

Drop any section that would be empty.

## Decision

```markdown
# <The choice, as a statement>

Date: YYYY-MM-DD · Status: accepted | superseded by <link>

<What forced a choice, and what was chosen, in 1–3 sentences.>

**Rejected**
- <Option>: <the specific reason it lost, with evidence>

**Reopen if** <the condition that would make this wrong>
```

Date it when the choice was made, not when you wrote it down. Say so when the
user made the choice: agents should not overturn it alone.

## Task

```markdown
# <Outcome>

Status: ready | blocked | needs-decision
Blocked by: <task files, or none>
Changes: <areas or modules this will edit>

<What should be true afterwards, and why it matters.>

**Read first:** <only the docs this task needs>

**Done when**
- [ ] <Observable behaviour, and the command that proves it>

**Out of scope:** <the neighbouring work an agent would be tempted to do>
```

Delete the task file in the change that completes it; git keeps the history.
That change also updates any doc it made untrue.

## AGENTS.md

```markdown
# <Project>

<One sentence: what it is and who it is for.>

## Commands
<Only those that are not obvious, with the trap: "`make test` needs Redis up".>

## Rules
<Conventions and user constraints an agent would otherwise break.>

## Read when relevant
- Before <doing X>, read `docs/x.md`: <the surprise inside>.

## Working in parallel
- One task per agent, each in its own worktree. Setup: <commands>.
- Take the task you were assigned. Tasks are in `docs/tasks/`.
- When you learn something that would have saved you real time and the code does
  not show it, put it in the doc for that area, in the same change.
```
