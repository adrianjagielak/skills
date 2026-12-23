# skills

My custom skills for coding agents. They work in Claude Code and Codex.

| Skill | Say | What it does |
|---|---|---|
| [`graduate`](skills/graduate/SKILL.md) | "graduate" | Moves what a long research or implementation session learned into the repo, tests the result on a fresh agent that has only the repo, opens a GitHub issue for each remaining task, and merges it all so agents can start in parallel. |
| [`liftoff`](skills/liftoff/SKILL.md) | "liftoff" | Does everything `graduate` does, then opens a separate thread for every issue that can start: agents implement and merge the clear ones, and ask you go or no-go on the ones that need a decision. Then it settles the original thread. |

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

`graduate` uses `git`, an authenticated [GitHub CLI](https://cli.github.com)
to open issues (without one it writes task files), and `python3` to recover the
transcript of a compacted session. Its cold test needs an agent that can start subagents.

`liftoff` uses `graduate`, and needs [T3 Code](https://github.com/pingdotgg/t3code)
or another harness whose agents can open new threads.

## Add a skill

Put it in `skills/<name>/SKILL.md` and add a row above.

## License

[MIT](LICENSE)
