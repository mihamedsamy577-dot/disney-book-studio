# Disney Book Studio

AI-powered children's book production pipeline — Disney style.

## Overview

This studio automates the complete children's book production pipeline for Amazon KDP publishing. It is organized into 6 specialized skills, each with its own GitHub repository connection, working together like departments in a professional animation studio.

## Production Pipeline (6 Skills)

| # | Skill | GitHub Repo | Status | Output |
|---|-------|-------------|--------|--------|
| 1 | Story Writing | `story-writing` | Local ready | story.md, scenes.json |
| 2 | Illustration | `illustration` | Local ready | scene_XX.png |
| 3 | Cover Design | `cover-design` | Local ready | cover_pro.png |
| 4 | PDF Assembly | `pdf-assembly` | Local ready | book_pro.pdf |
| 5 | Quality Control | `quality-control` | Local ready | qa_report.json |
| 6 | KDP Publishing | `kdp-publishing` | Pending creds | kdp_metadata.json |

## Quick Start

```bash
# 1. Run the full production pipeline
python src/pipeline_orchestrator.py

# 2. Generate GitHub connection report
python src/github_connector.py

# 3. Check output books
ls books_output/
```

## Output

Finished books are placed in `books_output/<BookName>/` with:
- `book_pro.pdf` — 17-page full-bleed KDP-ready PDF
- `cover_pro.png` — 3000x3000px cover at 300 DPI
- `qa_report.json` — quality assurance report
- `kdp_metadata.json` — Amazon KDP metadata

## Connecting to GitHub

1. Create 6 repositories on GitHub (story-writing, illustration, cover-design, pdf-assembly, quality-control, kdp-publishing)
2. Run `python src/github_connector.py` to see the connection report
3. Add git remotes and push:
   ```bash
   git remote add origin https://github.com/YOUR_USERNAME/disney-book-studio.git
   git add .
   git commit -m "Initial studio structure"
   git push -u origin main
   ```

## Requirements

- Python 3.8+
- Pillow (PIL)
- fpdf2

## Note

Claude cannot access GitHub directly. All git operations must be run by you on your machine.
