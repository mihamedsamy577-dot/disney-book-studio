# Disney Book Studio

AI-powered children's book production pipeline — Disney style.

## Overview

This studio automates the complete children's book production pipeline for Amazon KDP publishing. It is organized into **13 specialized skills**, each with its own GitHub repository connection, working together like departments in a professional animation studio.

## Production Pipeline (13 Skills)

| # | Skill | Category | Status | Output |
|---|-------|----------|--------|--------|
| 1 | Story Writing | Content | Local ready | story.md, scenes.json |
| 2 | Proofreading | Content | Local ready | proofread_text.md, corrections_report.json |
| 3 | Translation (AR-EN) | Content | Local ready | story_translated.md |
| 4 | Illustration | Visual | Local ready | scene_XX.png |
| 5 | Cover Design | Visual | Local ready | cover_pro.png |
| 6 | PDF Assembly | Production | Local ready | book_pro.pdf |
| 7 | Print Layout | Production | Local ready | print_ready_interior.pdf |
| 8 | ISBN & Barcode | Production | Local ready | isbn_number.txt, barcode.png |
| 9 | Quality Control | QA | Local ready | qa_report.json |
| 10 | KDP SEO Keywords | Distribution | Local ready | kdp_keywords.json |
| 11 | KDP Publishing | Distribution | Pending creds | kdp_metadata.json |
| 12 | Social Media Promo | Marketing | Local ready | tiktok_script.txt, instagram_captions.txt |
| 13 | Audio Narration | Marketing | Local ready | audio_chapters/ |

## External Skills (Linked from GitHub)

| Skill | GitHub Repo | Category |
|-------|-------------|----------|
| Agent Skills Framework | https://github.com/mstfash/skills | Framework |
| Walt Disney Persona | https://github.com/sethmblack/persona-walt-disney | Persona |
| Disney Motion Skill | https://github.com/BearThreat/disney-motion-skill | Animation |
| Disney Architect | https://github.com/NotVann/disney-architect | Architecture |
| Daily Storybook | https://github.com/jiangweiken22-cmd/daily-storybook | Story Generation |
| Agent Skill Topic | https://github.com/topics/agent-skill | Topic |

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

### Anime_Adventure_Tokyo (Anime/Manga picture book, Arabic)
- `story.md` — 14-scene anime story with per-character voice directions
- `illustrations/scene_XX.png` — 14 manga-style illustrations (ساكورا, هيرو, كيوبي, وحش الظلال)
- `audio_chapters/chapter_XX.mp3` — 14 Arabic narration chapters with different voices per character
- `audiobook_manifest.json` — chapter-to-voice mapping
- `Anime_Adventure_Tokyo.pdf` — 16-page full-bleed 216x216mm PDF with images + Arabic text

### Professional books (KDP-ready)
- `book_pro.pdf` — 17-page full-bleed KDP-ready PDF
- `cover_pro.png` — 3000x3000px cover at 300 DPI
- `qa_report.json` — quality assurance report
- `kdp_metadata.json` — Amazon KDP metadata

## External Submodules (Linked Skills)

5 external GitHub repositories are linked as git submodules:
- `github_skills/external/agent-skills`
- `github_skills/external/walt-disney-persona`
- `github_skills/external/disney-motion`
- `github_skills/external/disney-architect`
- `github_skills/external/daily-storybook`

## Connecting to GitHub

1. Create your GitHub account at github.com
2. Create a repository named `disney-book-studio` (empty, no README)
3. Run these commands:
   ```bash
   git remote add origin https://github.com/YOUR_USERNAME/disney-book-studio.git
   git branch -M main
   git push -u origin main
   ```

## Requirements

- Python 3.8+
- Pillow (PIL)
- fpdf2

## Note

Claude cannot access GitHub directly. All git operations must be run by you on your machine.