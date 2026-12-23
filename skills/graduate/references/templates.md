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

## Issue

The title is the outcome: "Events can be filtered by status". Blocking and
labels are set on the issue itself, not in the text.

```markdown
<What should be true afterwards, and why it matters.>

**Question for the user:** <only when needs-decision, with your recommendation>

**Read first:** <repo paths of only the docs this task needs>

**Changes:** <areas or modules this will edit>

**Done when**
- [ ] <Observable behaviour, and the command that proves it>

**Out of scope:** <the neighbouring work an agent would be tempted to do>
```

A `needs-user` issue is for the user, not an agent. Its body is why it matters in
one sentence, then their numbered steps with links, then "Close this issue when
done."

The pull request that completes an agent's issue says `Closes #<number>`, and
updates any doc it made untrue.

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
- Worktree setup: <commands, only if something is needed>.
- <What two agents would collide on, and how to avoid it: ports, databases, the
  one device, and how to claim it.>
- Issues labelled `needs-decision` or `needs-user` wait for the user.
- New work you find becomes an issue, not a TODO in a doc.
```

Leave out what every agent does anyway: reading this file, doing the assigned
issue, using a worktree, closing the issue from the pull request.
