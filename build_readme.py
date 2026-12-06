"""Build README.md from the layout below and the notes in til/.

A note is til/YYYY-MM-DD-some-slug.md. Its first line is "# Title" and
an optional "tags: sql, security" line names its topic.
Run: python build_readme.py
"""

from html import escape
from pathlib import Path

ROOT = Path(__file__).parent
REPO = "https://github.com/joshpeterpardosi/joshpeterpardosi/blob/main"
LINKEDIN = "https://www.linkedin.com/in/joshpeterpardosi/"
SMARTFIT = "https://github.com/susenayw/SmartFit"
TIL_SHOWN = 5


def link(text, url):
    return f'<a href="{url}">{escape(text)}</a>'


def read_notes():
    notes = []
    til = ROOT / "til"
    if not til.is_dir():
        return notes
    for path in sorted(til.glob("[0-9]*.md"), reverse=True):
        lines = path.read_text(encoding="utf-8").splitlines()
        title = lines[0].lstrip("# ").strip()
        tag = next((l.split(":", 1)[1].split(",")[0].strip()
                    for l in lines if l.lower().startswith("tags:")), "")
        notes.append((path.name[:10], tag, title, f"{REPO}/til/{path.name}"))
    return notes


def section(n, name, rows):
    rule = "─" * (78 - len(name))
    return [f"{n:02d}  {name.upper()}  {rule}", ""] + rows + [""]


def build():
    notes = read_notes()
    til_rows = [f"    {d}  {t:<9} {link(title, url)}" for d, t, title, url in notes[:TIL_SHOWN]]
    if len(notes) > TIL_SHOWN:
        til_rows.append(f"    {link(f'all {len(notes)} notes', REPO + '/til')}")

    lines = (
        section(1, "whoami", [
            "    Final-year Computer Science student at Universitas Sumatera Utara, from Batam.",
            "    Graduating January 2027. I write SQL, work in Python, and I'm learning security.",
            "    Three years of tutoring math taught me to explain the answer, not just give it.",
        ])
        + section(2, "now", [
            "    ┣━━ learning   SQL for log analysis · SOC and detection · Rust",
            "    ┣━━ thesis     topic classification of Indonesian hoax news",
            f"    ┗━━ open to    Data Analyst and Security roles · say hi on {link('LinkedIn', LINKEDIN)}",
        ])
        + section(3, "work", [
            f"    ┗━━ {link('SmartFit', SMARTFIT)}   data scientist on a team of six, Coding Camp 2026 capstone",
        ])
    )
    if notes:  # the TIL section appears once the first note exists
        lines += section(4, "til", ["    short notes I write while learning, newest first", ""] + til_rows)
    body = "\n".join(lines).rstrip()
    readme = (
        '<img src="assets/banner.png" alt="Josh Peter Pardosi. SQL, Python, Data, Security. '
        'CS at USU, Batam, Indonesia.">\n\n'
        f"<pre>\n{body}\n</pre>\n"
    )
    (ROOT / "README.md").write_text(readme, encoding="utf-8")


if __name__ == "__main__":
    build()
