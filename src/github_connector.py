"""
DISNEY BOOK STUDIO - GitHub Connector
=====================================
Documents and prepares links to GitHub repositories for each production skill.

Run this to generate a connection report showing which skills are ready
for GitHub and which need credentials or repo creation.

Usage: python src/github_connector.py
"""

import os
import json
from datetime import datetime

STUDIO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MANIFEST_PATH = os.path.join(STUDIO_ROOT, "github_skills", "skills_manifest.json")
REPORT_PATH = os.path.join(STUDIO_ROOT, "GITHUB_CONNECTION_REPORT.md")


def generate_report():
    with open(MANIFEST_PATH, "r", encoding="utf-8") as f:
        manifest = json.load(f)

    lines = []
    lines.append("# Disney Book Studio — GitHub Connection Report")
    lines.append(f"Generated: {datetime.now().isoformat()}")
    lines.append("")
    lines.append("## Studio Overview")
    lines.append(f"- **Studio:** {manifest['studio_name']}")
    lines.append(f"- **Version:** {manifest['version']}")
    lines.append(f"- **Total Skills:** {len(manifest['github_skills'])}")
    lines.append(f"- **Pipeline:** {' -> '.join(manifest['production_pipeline'])}")
    lines.append(f"- **KDP Format:** {manifest['kdp_format']['page_size']} @ {manifest['kdp_format']['dpi']} DPI")
    lines.append("")

    lines.append("## Skill-by-Skill GitHub Connection Status")
    lines.append("")
    lines.append("| Skill | GitHub Repo | Status | Action Needed |")
    lines.append("|-------|-------------|--------|---------------|")

    for skill in manifest["github_skills"]:
        skill_id = skill["skill_id"]
        name = skill["name"]
        repo = skill["github_repo"]
        status = skill["status"]

        if status == "local_ready":
            action = "Create GitHub repo + push local code"
        elif status == "pending_credentials":
            action = "Add Amazon KDP credentials"
        else:
            action = "Review status"

        lines.append(f"| {skill_id} | {repo} | {status} | {action} |")

    lines.append("")
    lines.append("## Commands to Connect to GitHub")
    lines.append("")
    lines.append("```bash")
    lines.append("# 1. Create GitHub repos (manually at github.com/new)")
    lines.append("#    Repo names: story-writing, illustration, cover-design,")
    lines.append("#                pdf-assembly, quality-control, kdp-publishing")
    lines.append("")
    lines.append("# 2. Add remote origin for the main studio repo")
    lines.append("git remote add origin https://github.com/YOUR_USERNAME/disney-book-studio.git")
    lines.append("")
    lines.append("# 3. Push all code")
    lines.append("git add .")
    lines.append('git commit -m "Initial Disney Book Studio structure"')
    lines.append("git branch -M main")
    lines.append("git push -u origin main")
    lines.append("```")
    lines.append("")
    lines.append("## Notes")
    lines.append("- All 6 skills are **local ready** — code exists on disk.")
    lines.append("- `kdp_publishing` is **pending credentials** — needs Amazon KDP login.")
    lines.append("- To self-host on GitHub: create repos, add remotes, push.")
    lines.append("- I (Claude) cannot access GitHub directly — you must run git commands.")
    lines.append("")

    report = "\n".join(lines)
    with open(REPORT_PATH, "w", encoding="utf-8") as f:
        f.write(report)

    print(report)
    return report


if __name__ == "__main__":
    generate_report()
