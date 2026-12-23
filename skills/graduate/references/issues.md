# Publishing tasks as issues

Running this skill is the user's go-ahead to open issues in the project's own
repo. It does not cover anyone else's.

## Choose the tracker

If the repo's docs name a tracker (Linear, GitLab, another repo), use that, with
the same rules. Otherwise use GitHub issues on `origin`:

```bash
git remote get-url origin
gh repo view <owner/repo> --json visibility,hasIssuesEnabled,viewerPermission
```

Pass `-R <owner/repo>` to every `gh issue` command. In a fork, `gh` otherwise
picks the upstream project.

Publish only when issues are enabled, `viewerPermission` is `WRITE` or higher.
Otherwise copy the drafts to `docs/tasks/<slug>.md`, point
`AGENTS.md` there instead, add `Status:` and `Blocked by:` lines, commit, and
tell the user why and what would allow issues.

## Public repos

Anyone can read the issues, and subscribers get them by email at once. Leave out
private context, names, customers and internal systems. Keep back any draft that
describes an unfixed security hole, and give it to the user in the report.

## Create them

1. List what exists, closed issues too, so a rerun does not open duplicates:
   `gh issue list -R <repo> --state all --limit 500 --json number,title,state`
2. Create blockers first, one issue per draft, so later ones can refer to them:

   ```bash
   gh issue create -R <repo> --title "<outcome>" --body-file <draft> --blocked-by 12,14
   ```

   Leave out `--blocked-by` when nothing blocks it. If this `gh` lacks the flag,
   write `Blocked by #12` as the first line of the body.
3. Add `--label needs-decision` or `needs-user` where it applies, creating the
   label if missing.
   Use other labels only if the repo already has them.
4. Where a draft updates an existing issue, comment on it or edit your own text.
   Leave other people's descriptions as they wrote them.

If a create fails, find out whether the issue exists before retrying.

## Check

```bash
gh issue list -R <repo> --state open --limit 500 --json number,title,labels,blockedBy,url
```

Every draft appears once, and the blocking links match `index.md`. Issues with no
open blocker and neither of those labels are the ones that can start now.
