# quack

A Claude Code plugin for building any feature, task or project in **copilot mode**: Claude takes you to the right place and explains why, and you do the steps and learn by doing. At every step you choose **"Eu faço"** (you do it, Claude guides) or **"Claude faz"** (Claude does it and shows you what it did). The recommendation follows one rule: the first time something comes up is yours; repetitions can be Claude's.

- Flow: discover → design → plan → execute (copilot) → review, then stop. Integrating (PR, merge) is left to you.
- Every reply follows the same skeleton (📍 ✅ 🧠 👉 🔍 ⚠️), with visual diagrams instead of ASCII.
- Safety rules: secrets, logins and payments are always yours; irreversible or public actions need your "yes".
- A learning diary per project, kept outside every repository.

The skill text is in Portuguese; replies follow the user's language. It builds on [superpowers](https://github.com/obra/superpowers) (brainstorming, writing-plans, requesting-code-review), which is installed with it.

## Install (Claude Code)

One command in a terminal (Claude Code 2.1.275 or later):

```bash
claude plugin install quack --marketplace JulianoDotto/quack
```

Or inside a Claude Code session:

```
/plugin marketplace add JulianoDotto/quack
/plugin install quack@quack
```

This installs **quack** and its dependency **superpowers** (pinned to v7.0.2). If you already have superpowers from another marketplace, Claude Code keeps both; disable one of them in `/plugin` to avoid duplicates.

**Use it:** `/quack:quack`, or ask "vamos fazer X no modo copiloto" / "quero aprender fazendo".

**First run:** quack asks where your projects live and saves it to `~/.quack/pasta-projetos.txt`; the learning diary goes to `<that folder>/_aprendizado/<project>.md`.

## Other agents

The skill in `skills/quack/` follows the open [Agent Skills](https://agentskills.io) format, but other agents do not install dependencies and quack calls superpowers skills by name. To use it elsewhere:

1. Install superpowers in that agent the way [its README](https://github.com/obra/superpowers) describes.
2. Copy `skills/quack/` into the folder where that agent reads skills (for example `~/.agents/skills/quack/` for clients that follow the shared convention; check the agent's docs).

## Update

```bash
claude plugin update quack
```

## Origin

quack came out of rebuilding [Zacretário](https://github.com/JulianoDotto/Zacretario) in n8n in this mode. The design and the plan (with the baseline-vs-skill tests) are in [docs/](docs/).

## License

MIT
