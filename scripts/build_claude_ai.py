"""Build the claude.ai upload package: one ZIP per skill, plus a bundle with all of them.

claude.ai (chat and app) has no plugin system: each skill is uploaded as a ZIP whose top
folder is named after the skill, with a description of at most 200 characters. quack needs
three superpowers skills, so they go in the package too (MIT, see LICENSE-superpowers).

Usage:
    python scripts/build_claude_ai.py <path to superpowers/skills> [superpowers version]

Output: dist/claude-ai/*.zip and dist/quack-claude-ai.zip (the bundle to send to people).
"""

import re
import shutil
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DIST = ROOT / "dist"
OUT = DIST / "claude-ai"
SUPERPOWERS_SKILLS = ["brainstorming", "writing-plans", "requesting-code-review"]
MAX_DESCRIPTION = 200

# claude.ai rejects descriptions over 200 characters; only these need a shorter copy.
SHORT_DESCRIPTIONS = {
    "brainstorming": (
        "Use before any creative work: creating features, building components, adding "
        "functionality, changing behavior, or planning anything new, in software or not."
    ),
}

README = """Quack para o claude.ai (chat e app do Claude)
================================================

Este pacote é para o chat do claude.ai e o app do Claude (conversa normal).
No Claude Code (terminal, app desktop na aba Code, VS Code), NÃO use isto:
instale o plugin, que já traz tudo -> https://github.com/JulianoDotto/quack

Como instalar
1. Descompacte este arquivo. Dentro há 4 arquivos .zip, um por skill.
2. No claude.ai, abra Configurações > Capacidades (ou Personalizar) > Skills
   e use "Enviar skill" para cada um dos 4 .zip, SEM descompactá-los:
     - quack.zip
     - brainstorming.zip
     - writing-plans.zip
     - requesting-code-review.zip
3. Deixe as 4 skills ativadas.
4. Numa conversa nova, peça: "quero fazer X no modo copiloto" ou "quack".

As 3 últimas são do superpowers {version} (https://github.com/obra/superpowers,
licença MIT, em LICENSE-superpowers). A do brainstorming tem a descrição encurtada
para caber no limite de 200 caracteres do claude.ai; o resto é igual.

Limite do chat: sem terminal, navegador e MCP, o modo copiloto funciona como
guia em texto. Para a experiência completa, use o Claude Code.
"""


def description_of(skill_md: Path) -> str:
    match = re.search(r"^description:\s*(.*)$", skill_md.read_text(encoding="utf-8"), re.M)
    return match.group(1).strip().strip("'\"") if match else ""


def check_frontmatter(skill_md: Path) -> None:
    """Strict YAML (Copilot CLI, claude.ai) rejects ': ' or ' #' in an unquoted value."""
    for line in skill_md.read_text(encoding="utf-8").split("---")[1].strip().splitlines():
        key, _, value = line.partition(":")
        value = value.strip()
        if value and value[0] not in "'\"" and (": " in value or " #" in value):
            sys.exit(f"{skill_md}: quote the value of '{key}' (it has ': ' or ' #')")


def set_description(skill_md: Path, text: str) -> None:
    content = skill_md.read_text(encoding="utf-8")
    quoted = "'" + text.replace("'", "''") + "'"
    content = re.sub(r"^description:.*$", lambda _: f"description: {quoted}", content, count=1, flags=re.M)
    skill_md.write_text(content, encoding="utf-8", newline="\n")


def zip_folder(folder: Path, target: Path) -> None:
    with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as archive:
        for path in sorted(folder.rglob("*")):
            if path.is_file():
                archive.write(path, f"{folder.name}/{path.relative_to(folder).as_posix()}")


def main() -> None:
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    superpowers = Path(sys.argv[1]).resolve()
    version = sys.argv[2] if len(sys.argv) > 2 else "(versão não informada)"

    shutil.rmtree(DIST, ignore_errors=True)
    staging = DIST / "staging"
    shutil.copytree(ROOT / "skills" / "quack", staging / "quack")
    for name in SUPERPOWERS_SKILLS:
        shutil.copytree(superpowers / name, staging / name)
        if name in SHORT_DESCRIPTIONS:
            set_description(staging / name / "SKILL.md", SHORT_DESCRIPTIONS[name])

    OUT.mkdir(parents=True)
    for folder in sorted(staging.iterdir()):
        check_frontmatter(folder / "SKILL.md")
        description = description_of(folder / "SKILL.md")
        if len(description) > MAX_DESCRIPTION:
            sys.exit(f"{folder.name}: description has {len(description)} characters (max {MAX_DESCRIPTION})")
        zip_folder(folder, OUT / f"{folder.name}.zip")
        print(f"{folder.name}.zip  ({len(description)}-char description)")

    license_file = superpowers.parent / "LICENSE"
    with zipfile.ZipFile(DIST / "quack-claude-ai.zip", "w", zipfile.ZIP_DEFLATED) as bundle:
        for skill_zip in sorted(OUT.glob("*.zip")):
            bundle.write(skill_zip, skill_zip.name)
        bundle.writestr("LEIA-ME.txt", README.format(version=version))
        if license_file.exists():
            bundle.write(license_file, "LICENSE-superpowers")
    shutil.rmtree(staging)
    print(f"bundle: {DIST / 'quack-claude-ai.zip'}")


if __name__ == "__main__":
    main()
