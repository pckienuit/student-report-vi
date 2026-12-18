#!/usr/bin/env python3
"""Static and CLI self-check suite for the student-report-vi Agent Skills repository.

Stdlib-only. Verifies:
1. Every skill folder satisfies the Agent Skills SKILL.md frontmatter specification
   (allowed top-level keys only, flat string metadata, valid kebab-case name).
2. Every relative Markdown link resolves to an existing file inside the repo.
3. No local machine home paths or institutional emails leak into public files.
4. License files exist at root and inside adapted third-party skill folders.
5. `skills/grounded-citations/scripts/sources.py` passes end-to-end and edge-case checks
   (fenced Sources headers, appendix preservation, ambiguous trailing prose refusal,
   parenthesized URLs, multi-sentence line coverage).
6. `install.sh` installs cleanly, allows idempotent managed symlink updates, and refuses
   both source aliasing and overwriting unmanaged directories without `--force`.
"""

from __future__ import annotations

import re
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS_DIR = ROOT / "skills"
EXPECTED_SKILLS = {
    "student-report-vi",
    "natural-vietnamese-writing",
    "anti-slop-output",
    "technical-lab-report-authoring",
    "grounded-citations",
}

ALLOWED_TOP_KEYS = {
    "name",
    "description",
    "license",
    "compatibility",
    "metadata",
    "allowed-tools",
}
SKILL_NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
MD_LINK_RE = re.compile(r"\[[^\]]+\]\(([^)]+)\)")

# Generic portability/privacy patterns (no personal identifiers stored here).
PORTABILITY_PATTERNS = [
    (r"/home/[A-Za-z0-9._-]+/", "hardcoded Linux home directory"),
    (r"/Users/[A-Za-z0-9._-]+/", "hardcoded macOS home directory"),
    (r"C:\\Users\\[A-Za-z0-9._-]+\\", "hardcoded Windows user directory"),
    (r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.edu\.vn\b", "institutional .edu.vn email"),
]


def _parse_simple_frontmatter(fm_text: str) -> tuple[dict[str, object], list[str]]:
    """Minimal strict parser for Agent Skills YAML frontmatter."""
    errors: list[str] = []
    data: dict[str, object] = {}
    in_metadata = False
    meta: dict[str, str] = {}

    for lineno, raw in enumerate(fm_text.splitlines(), start=2):
        if not raw.strip() or raw.lstrip().startswith("#"):
            continue
        if raw.startswith((" ", "\t")):
            if not in_metadata:
                errors.append(f"line {lineno}: unexpected nested indentation outside metadata")
                continue
            m = re.match(r"^[ ]{2}([A-Za-z0-9_-]+):\s*(.+)$", raw)
            if not m:
                errors.append(f"line {lineno}: invalid flat metadata entry: {raw!r}")
                continue
            val = m.group(2).strip()
            if val.startswith(("[", "{")) or val == "":
                errors.append(f"line {lineno}: metadata values must be flat strings, got {val!r}")
                continue
            meta[m.group(1)] = val.strip("\"'")
        else:
            in_metadata = False
            m = re.match(r"^([A-Za-z0-9_-]+):(.*)$", raw)
            if not m:
                errors.append(f"line {lineno}: invalid frontmatter line: {raw!r}")
                continue
            key, val = m.group(1), m.group(2).strip()
            if key not in ALLOWED_TOP_KEYS:
                errors.append(f"line {lineno}: unsupported top-level Agent Skills key '{key}'")
            if key == "metadata":
                if val:
                    errors.append(f"line {lineno}: metadata must be a mapping block")
                in_metadata = True
                data["metadata"] = meta
            else:
                if val.startswith(("[", "{")):
                    errors.append(f"line {lineno}: top-level key '{key}' must be scalar, got {val!r}")
                data[key] = val.strip("\"'")
    return data, errors


def check_frontmatter_and_links() -> list[str]:
    errors: list[str] = []
    found_skills = {p.name for p in SKILLS_DIR.iterdir() if p.is_dir()}
    if found_skills != EXPECTED_SKILLS:
        errors.append(f"skill set mismatch: found={sorted(found_skills)} expected={sorted(EXPECTED_SKILLS)}")

    for skill_name in sorted(EXPECTED_SKILLS):
        skill_md = SKILLS_DIR / skill_name / "SKILL.md"
        if not skill_md.is_file():
            errors.append(f"missing {skill_md}")
            continue
        text = skill_md.read_text(encoding="utf-8")
        if not text.startswith("---\n"):
            errors.append(f"{skill_md}: missing YAML frontmatter start")
            continue
        end = text.find("\n---\n", 4)
        if end == -1:
            errors.append(f"{skill_md}: missing YAML frontmatter end")
            continue
        fm_data, fm_errs = _parse_simple_frontmatter(text[4:end])
        errors.extend(f"{skill_md.relative_to(ROOT)}: {e}" for e in fm_errs)

        name = str(fm_data.get("name", ""))
        desc = str(fm_data.get("description", ""))
        lic = str(fm_data.get("license", ""))
        if name != skill_name or not SKILL_NAME_RE.match(name) or len(name) > 64:
            errors.append(f"{skill_md.relative_to(ROOT)}: invalid name '{name}'")
        if not desc or len(desc) > 1024:
            errors.append(f"{skill_md.relative_to(ROOT)}: missing or oversized description")
        if "MIT" not in lic:
            errors.append(f"{skill_md.relative_to(ROOT)}: missing MIT license in frontmatter")

    for md_file in sorted(ROOT.rglob("*.md")):
        if ".git" in md_file.parts:
            continue
        content = md_file.read_text(encoding="utf-8")
        for match in MD_LINK_RE.finditer(content):
            target = match.group(1).strip()
            if not target or target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            target_path = target.split("#", 1)[0]
            resolved = (md_file.parent / target_path).resolve()
            if not resolved.exists():
                errors.append(f"broken relative link in {md_file.relative_to(ROOT)}: {target}")
    return errors


def check_portability_and_licenses() -> list[str]:
    errors: list[str] = []
    compiled = [(re.compile(pat), label) for pat, label in PORTABILITY_PATTERNS]
    for path in sorted(ROOT.rglob("*")):
        if not path.is_file() or ".git" in path.parts or "__pycache__" in path.parts:
            continue
        if path.resolve() == Path(__file__).resolve():
            continue
        text = path.read_text(encoding="utf-8", errors="ignore")
        rel = path.relative_to(ROOT)
        for rx, label in compiled:
            if rx.search(text):
                errors.append(f"{label} matched in {rel}")

    root_lic = ROOT / "LICENSE"
    gc_lic = SKILLS_DIR / "grounded-citations" / "LICENSE"
    for p in (root_lic, gc_lic):
        if not p.is_file():
            errors.append(f"missing license file: {p.relative_to(ROOT)}")
        elif "Nous Research" not in p.read_text(encoding="utf-8"):
            errors.append(f"missing upstream Nous Research MIT notice in {p.relative_to(ROOT)}")
    return errors


def check_sources_cli() -> list[str]:
    errors: list[str] = []
    sources_py = SKILLS_DIR / "grounded-citations" / "scripts" / "sources.py"
    if not sources_py.is_file():
        return [f"missing {sources_py}"]

    with tempfile.TemporaryDirectory() as tmp:
        tmp_path = Path(tmp)
        ledger = tmp_path / "ledger.json"
        page_txt = tmp_path / "page.txt"
        draft_md = tmp_path / "draft.md"

        page_txt.write_text(
            "Ice is about 9% less dense than liquid water at zero degrees Celsius.\n",
            encoding="utf-8",
        )

        def run(*args: str) -> subprocess.CompletedProcess[str]:
            return subprocess.run(
                [sys.executable, str(sources_py), "--ledger", str(ledger), *args],
                capture_output=True,
                text=True,
                check=False,
            )

        # 1. Core flow + parenthesized URL round-trip
        paren_url = "https://en.wikipedia.org/wiki/Water_(molecule)"
        for cmd in [
            ("reset",),
            ("add", paren_url, "--title", "Water (molecule)"),
            (
                "quote",
                "1",
                "--text",
                "Ice is about 9% less dense than liquid water",
                "--from",
                str(page_txt),
            ),
        ]:
            res = run(*cmd)
            if res.returncode != 0:
                errors.append(f"sources.py {' '.join(cmd)} failed ({res.returncode}): {res.stderr.strip()}")
                return errors

        # 2. Appendix after Sources must survive render --replace-in
        draft_md.write_text(
            "# Report\n\nIce floats because it is less dense than liquid water.[1]\n\n"
            "## Sources\n\n[1] https://old.example/placeholder\n\n"
            "## Appendix\n\nKeep this appendix paragraph intact.\n",
            encoding="utf-8",
        )
        res = run("render", "--style", "evidence", "--replace-in", str(draft_md))
        if res.returncode != 0:
            errors.append(f"sources.py render --replace-in failed: {res.stderr.strip()}")
            return errors
        updated = draft_md.read_text(encoding="utf-8")
        if "## Appendix" not in updated or "Keep this appendix paragraph intact." not in updated:
            errors.append("sources.py render --replace-in erased trailing appendix section")

        res = run("verify", str(draft_md), "--strict", "--evidence")
        if res.returncode != 0:
            errors.append(f"sources.py verify failed on parenthesized URL/appendix: {res.stdout.strip()} {res.stderr.strip()}")

        # 3. Four-backtick fence containing literal ``` and ## Sources must not mask [99]
        fenced_md = tmp_path / "fenced.md"
        fenced_md.write_text(
            "# Report\n\n````markdown\n```\n## Sources\n[1] https://example.org\n```\n````\n\n"
            "This claim uses an invalid citation id.[99]\n\n## Sources\n\n"
            f"[1] {paren_url}\n",
            encoding="utf-8",
        )
        res = run("verify", str(fenced_md), "--evidence")
        if res.returncode == 0:
            errors.append("sources.py verify missed invalid [99] after four-backtick fenced block")

        # 4. Unheaded paragraph or blockquote after Sources: verify must catch [99], replace-in must refuse
        ambig_md = tmp_path / "ambig.md"
        ambig_md.write_text(
            "# Report\n\nIce floats because it is less dense than liquid water.[1]\n\n"
            "## Sources\n\n"
            f"[1] {paren_url}\n\n"
            "Unheaded trailing notes with bad citation.[99]\n",
            encoding="utf-8",
        )
        res = run("render", "--replace-in", str(ambig_md))
        if res.returncode == 0:
            errors.append("sources.py render --replace-in silently overwrote unheaded prose after Sources")
        res = run("verify", str(ambig_md))
        if res.returncode == 0:
            errors.append("sources.py verify ignored invalid [99] in unheaded paragraph after Sources")

        quote_md = tmp_path / "quote_tail.md"
        quote_md.write_text(
            "# Report\n\nIce floats because it is less dense than liquid water.[1]\n\n"
            "## Sources\n\n"
            f"[1] {paren_url}\n\n"
            "> Top-level blockquote note that must not be silently deleted.\n",
            encoding="utf-8",
        )
        res = run("render", "--replace-in", str(quote_md))
        if res.returncode == 0:
            errors.append("sources.py render --replace-in silently deleted top-level blockquote after Sources")

        # 5. Multi-sentence single line must count 1 cited out of 2 (50%), not 0/2 or 2/2
        multi_md = tmp_path / "multi.md"
        multi_md.write_text(
            "# Report\n\n"
            "Ice floats because it is less dense than liquid water.[1] "
            "This second sentence on the same line carries no citation at all.\n\n"
            "## Sources\n\n"
            f"[1] {paren_url}\n",
            encoding="utf-8",
        )
        res_high = run("verify", str(multi_md), "--min-coverage", "0.8")
        res_mid = run("verify", str(multi_md), "--min-coverage", "0.5")
        if res_high.returncode == 0:
            errors.append("sources.py verify inflated coverage for multi-sentence line (expected fail at 0.8)")
        if res_mid.returncode != 0 or "2 prose sentence(s), 1 with declared provenance (50%)" not in res_mid.stdout:
            errors.append(f"sources.py verify miscounted multi-sentence coverage: {res_mid.stdout.strip()}")
    return errors


def check_installer() -> list[str]:
    errors: list[str] = []
    installer = ROOT / "install.sh"
    if not installer.is_file():
        return ["missing install.sh"]

    # 1. Clean copy install
    with tempfile.TemporaryDirectory() as tmp:
        res = subprocess.run(
            ["sh", str(installer), "--target", tmp, "--copy"],
            capture_output=True,
            text=True,
            check=False,
        )
        if res.returncode != 0:
            errors.append(f"install.sh copy failed ({res.returncode}): {res.stderr.strip()}")
            return errors
        installed = {p.name for p in Path(tmp).iterdir() if p.is_dir() and (p / "SKILL.md").is_file()}
        if installed != EXPECTED_SKILLS:
            errors.append(f"install.sh installed={sorted(installed)} expected={sorted(EXPECTED_SKILLS)}")

        # 2. Refuses overwriting existing real directories without --force
        res2 = subprocess.run(
            ["sh", str(installer), "--target", tmp, "--copy"],
            capture_output=True,
            text=True,
            check=False,
        )
        if res2.returncode == 0:
            errors.append("install.sh silently overwrote existing real directories without --force")

    # 3. Symlink install is idempotent on repeat runs
    with tempfile.TemporaryDirectory() as tmp:
        for attempt in (1, 2):
            res = subprocess.run(
                ["sh", str(installer), "--target", tmp],
                capture_output=True,
                text=True,
                check=False,
            )
            if res.returncode != 0:
                errors.append(f"install.sh symlink attempt {attempt} failed: {res.stderr.strip()}")
                return errors

    # 4. Refuses source-directory aliasing (direct and via missing/../skills)
    for bad_target in (str(SKILLS_DIR), str(ROOT / "nonexistent_dir" / ".." / "skills")):
        res_alias = subprocess.run(
            ["sh", str(installer), "--target", bad_target],
            capture_output=True,
            text=True,
            check=False,
        )
        if res_alias.returncode == 0:
            errors.append(f"install.sh allowed --target aliasing source directory: {bad_target}")

    return errors


def main() -> int:
    checks = [
        ("frontmatter_and_links", check_frontmatter_and_links),
        ("portability_and_licenses", check_portability_and_licenses),
        ("sources_cli", check_sources_cli),
        ("installer", check_installer),
    ]
    failed = False
    for name, fn in checks:
        errs = fn()
        if errs:
            failed = True
            print(f"[FAIL] {name}:")
            for e in errs:
                print(f"  - {e}")
        else:
            print(f"[PASS] {name}")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
