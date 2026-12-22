# skills

My custom skills for coding agents. They work in Claude Code and Codex.

| Skill | Say | What it does |
|---|---|---|
| [`graduate`](skills/graduate/SKILL.md) | "graduate" | Moves what a long research or implementation session learned into the repo, splits the remaining work into tasks that can run in parallel, and tests the result on a fresh agent that has only the repo. |

## Install

```bash
npx skills add adrianjagielak/skills
```

Or by hand:

```bash
git clone https://github.com/adrianjagielak/skills
mkdir -p ~/.claude/skills ~/.codex/skills
cp -R skills/skills/* ~/.claude/skills/   # Claude Code
cp -R skills/skills/* ~/.codex/skills/    # Codex
```

`graduate` uses `git`, and `python3` to recover the transcript of a compacted
session. Its cold test needs an agent that can start subagents.

## Add a skill

Put it in `skills/<name>/SKILL.md` and add a row above.

## License

[MIT](LICENSE)
