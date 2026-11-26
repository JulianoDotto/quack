# quack

A Claude Code plugin for building any feature, task or project in **copilot mode**: Claude takes you to the right place and explains why, and you do the steps and learn by doing. At every step you choose **"Eu faço"** (you do it, Claude guides) or **"Claude faz"** (Claude does it and shows you what it did). The recommendation follows one rule: the first time something comes up is yours; repetitions can be Claude's.

- Flow: discover → design → plan → execute (copilot) → review, then stop. Integrating (PR, merge) is left to you.
- Every reply follows the same skeleton (📍 ✅ 🧠 👉 🔍 ⚠️), with visual diagrams instead of ASCII.
- Safety rules: secrets, logins and payments are always yours; irreversible or public actions need your "yes".
- A learning diary per project, kept outside every repository.

The skill text is in Portuguese; replies follow the user's language. It builds on [superpowers](https://github.com/obra/superpowers) (brainstorming, writing-plans, requesting-code-review).

## Install — where are you?

Each option below works **only** in the place it names. Commands starting with `/plugin` are Claude Code commands: pasted into the claude.ai chat they do nothing.

| You are in… | Use |
|---|---|
| A terminal (PowerShell, bash, zsh) | [Terminal](#terminal) |
| A Claude Code session: CLI, Claude desktop app **Code** tab, VS Code or JetBrains | [Claude Code session](#claude-code-session) |
| The claude.ai chat, or the Claude app in a normal conversation | [claude.ai chat](#claudeai-chat) |
| GitHub Copilot CLI | [Copilot CLI](#github-copilot-cli) |
| Codex, Cursor, Gemini CLI or another coding agent | [Other agents](#other-agents) |

### Terminal

Requires Claude Code 2.1.275 or later. Installs quack **and** superpowers (pinned to v7.0.2):

```bash
claude plugin install quack --marketplace JulianoDotto/quack
```

### Claude Code session

Type these inside the session (not in a terminal, not in the claude.ai chat):

```
/plugin marketplace add JulianoDotto/quack
/plugin install quack@quack
```

Then start a new session and use `/quack:quack`, or ask "vamos fazer X no modo copiloto" / "quero aprender fazendo".

If you already had superpowers from another source, you will see it twice; disable one of them in `/plugin`.

### claude.ai chat

The chat has no plugins and does not run commands. Skills are uploaded as ZIP files, one per skill:

1. Download [`dist/quack-claude-ai.zip`](dist/quack-claude-ai.zip) and unzip it. It contains four ZIP files: `quack`, `brainstorming`, `writing-plans` and `requesting-code-review` (the last three from superpowers v7.0.2, MIT).
2. In claude.ai, open **Settings → Capabilities → Skills** (in newer layouts, **Customize → Skills**) and upload each of the four ZIP files **without unzipping them**.
3. Keep the four skills enabled and, in a new conversation, ask "quero fazer X no modo copiloto".

In the chat, without a terminal, browser or MCP, copilot mode works as a text guide. Use Claude Code for the full experience.

### GitHub Copilot CLI

Run these in a terminal. Copilot CLI reads the same marketplace but does not install dependencies, so superpowers needs its own install command:

```bash
copilot plugin marketplace add JulianoDotto/quack
copilot plugin install quack@quack
copilot plugin install superpowers@quack
```

If you already installed superpowers from `obra/superpowers-marketplace`, skip the last line.

### Other agents

quack follows the open [Agent Skills](https://agentskills.io) format, but other agents do not install dependencies, and quack calls superpowers skills by name.

1. Install superpowers in that agent the way [its README](https://github.com/obra/superpowers) describes (Codex: `/plugins`; Cursor: `/add-plugin superpowers`; Gemini CLI: `gemini extensions install https://github.com/obra/superpowers`).
2. Copy `skills/quack/` into the folder where that agent reads skills (for example `~/.agents/skills/quack/` for clients that follow the shared convention; check the agent's docs).

## First run

quack asks where your projects live and saves it to `~/.quack/pasta-projetos.txt`; the learning diary goes to `<that folder>/_aprendizado/<project>.md`.

## Update

Claude Code: `claude plugin update quack`. claude.ai: download the new ZIP and upload the changed skills again.

## For maintainers

After changing `skills/quack/`, rebuild the claude.ai package from an installed superpowers and commit `dist/quack-claude-ai.zip`:

```bash
python scripts/build_claude_ai.py <path to superpowers/skills> <superpowers version>
```

Run `claude plugin validate .` before pushing.

## Origin

quack came out of rebuilding [Zacretário](https://github.com/JulianoDotto/Zacretario) in n8n in this mode. The design and the plan (with the baseline-vs-skill tests) are in [docs/](docs/).

## License

MIT. The superpowers skills in `dist/` are © Jesse Vincent, MIT (see `LICENSE-superpowers` inside the ZIP).
