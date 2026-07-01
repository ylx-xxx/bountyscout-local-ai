# DoraHacks BUIDL Submission Template

## Project Name
BountyScout Local AI

## One-liner
A privacy-first AI agent for hackathon and bounty go/no-go decisions.

## Short Description
BountyScout Local AI helps builders analyze DoraHacks hackathons and bounty pages, generate go/no-go scores, choose the fastest feasible MVP, and create ready-to-use BUIDL submission drafts.

## Long Description
BountyScout Local AI is a privacy-first decision assistant for hackathon builders. Users paste a DoraHacks hackathon or bounty link, or provide the raw challenge text, and the system analyzes the opportunity locally. It extracts key information such as tracks, prize hints, deadline hints, technical keywords, and risk factors. Then it generates a go/no-go score, the most feasible project direction, a delivery checklist, and ready-to-use BUIDL submission content.

The MVP is designed for solo builders and small teams who need to quickly decide which bounty is worth entering and how to ship a focused demo. The project is local-first by default and can be extended with QVAC, Ollama, or other on-device AI backends for private reasoning over hackathon pages, developer documents, and project notes.

## Problem
Hackathon builders often waste time choosing opportunities that are not aligned with their skills, timeline, or technical constraints. Bounty information is scattered across pages, tracks, rules, and submission forms.

## Solution
BountyScout transforms a hackathon or bounty page into a structured decision report. It helps builders rapidly understand whether to participate, what to build, and what to submit.

## Key Features
- Hackathon URL and text analysis
- Go / No-Go scoring
- Track and keyword extraction
- Fastest MVP recommendation
- Delivery checklist generation
- DoraHacks BUIDL submission draft generation
- Local-first architecture with optional QVAC/Ollama extension

## Tech Stack
- FastAPI
- HTML/CSS/JavaScript
- BeautifulSoup
- Local heuristic analyzer
- Optional QVAC/Ollama local LLM integration
- Markdown export

## Demo Video Script
1. Open BountyScout Local AI in the browser.
2. Paste a DoraHacks hackathon URL or challenge text.
3. Click Analyze Opportunity.
4. Show extracted tracks, score breakdown, and GO/MAYBE/NO-GO decision.
5. Show the generated project idea and delivery checklist.
6. Copy the generated BUIDL submission text into DoraHacks.

## Repository URL
https://github.com/YOUR_USERNAME/bountyscout-local-ai

## Demo URL
Optional. Use a deployed version if available.

## Video URL
Add Loom / YouTube / Google Drive video link.
