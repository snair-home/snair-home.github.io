"""Post-build hook: make the site easy for agents and crawlers to consume.

- Copies every source page to the site as raw Markdown (e.g. /work.md).
- Writes /llms-full.txt, one file containing the whole site as plain text.
"""
import re
import shutil
from pathlib import Path

ORDER = ["index.md", "work.md", "how-i-work.md", "stack.md"]


def _strip_front_matter(text: str) -> str:
    return re.sub(r"\A---\n.*?\n---\n", "", text, flags=re.S)


def on_post_build(config, **kwargs):
    docs = Path(config["docs_dir"])
    site = Path(config["site_dir"])

    parts = []
    for name in ORDER:
        src = docs / name
        if not src.exists():
            continue
        shutil.copyfile(src, site / name)
        body = _strip_front_matter(src.read_text(encoding="utf-8"))
        # Drop HTML comments (TODO notes) from the agent-facing text.
        body = re.sub(r"<!--.*?-->", "", body, flags=re.S).strip()
        parts.append(f"<!-- source: {name} -->\n{body}")

    (site / "llms-full.txt").write_text(
        "\n\n---\n\n".join(parts) + "\n", encoding="utf-8"
    )
