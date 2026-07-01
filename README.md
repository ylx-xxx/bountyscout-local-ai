# BountyScout Local AI

**BountyScout Local AI** is a privacy-first hackathon and bounty decision assistant.

Paste a DoraHacks hackathon / bounty URL or raw bounty text, and BountyScout generates:

- Go / No-Go score
- Best track recommendation
- Fastest MVP project idea
- Delivery checklist
- Technical stack
- DoraHacks BUIDL submission draft

This MVP is designed for fast hackathon submission. It works without cloud AI by default using a deterministic local analyzer. You can later connect a local LLM, QVAC, Ollama, or any other model provider.

## Why this project

Builders often waste time choosing the wrong bounty. BountyScout helps solo builders and small teams decide quickly whether a bounty is worth entering and how to ship a submission fast.

## Features

1. **Hackathon URL / Text Analyzer**
   - Extracts title, prize, tracks, deadline-like phrases, and keywords.
2. **Go / No-Go Scoring**
   - Scores fit, speed, prize potential, and technical risk.
3. **Project Generator**
   - Suggests the fastest MVP aligned with the target hackathon.
4. **Submission Writer**
   - Generates BUIDL title, tagline, short description, long description, demo checklist, and tech stack.
5. **Local-first Design**
   - No external AI API required for the MVP.

## Fast start

```bash
cd bountyscout-local-ai
python -m venv .venv
# Windows PowerShell:
# .venv\Scripts\Activate.ps1
# Linux/macOS:
# source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

Open:

```text
http://127.0.0.1:8000
```

## API

### POST `/api/analyze`

```json
{
  "url": "https://dorahacks.io/hackathon/tether-developers-cup/detail",
  "text": "optional pasted hackathon text"
}
```

Response includes:

- extracted fields
- score breakdown
- project recommendation
- DoraHacks submission draft

## Suggested DoraHacks BUIDL information

**Project name:** BountyScout Local AI

**Tagline:** A privacy-first AI agent for hackathon and bounty go/no-go decisions.

**Category / Track:** QVAC / Local AI / AI Agent / Developer Tooling

**Repository:** Add your GitHub repository URL here.

**Demo video:** Add a 1–3 minute screen recording URL here.

## Roadmap

- [ ] Add QVAC local model integration
- [ ] Add Ollama local LLM mode
- [ ] Add DoraHacks page parser improvements
- [ ] Add PDF export for generated submission
- [ ] Add user profiles for personalized bounty matching
- [ ] Add scoring calibration from historical winning BUIDLs

## Disclaimer

This is a hackathon MVP. Scoring is heuristic and intended to support human decision-making, not replace it.
