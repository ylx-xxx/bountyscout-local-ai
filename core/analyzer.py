from __future__ import annotations

import re
from dataclasses import dataclass, asdict
from typing import Dict, List, Optional


@dataclass
class AnalysisInput:
    url: Optional[str] = None
    text: Optional[str] = None


@dataclass
class ExtractedHackathonInfo:
    title: str
    prize_hint: str
    tracks: List[str]
    deadline_hint: str
    keywords: List[str]


@dataclass
class ScoreBreakdown:
    total: int
    fit: int
    speed: int
    prize: int
    risk: int
    decision: str


@dataclass
class ProjectRecommendation:
    name: str
    tagline: str
    selected_track: str
    mvp_scope: List[str]
    tech_stack: List[str]
    risks: List[str]
    build_plan: List[str]


@dataclass
class SubmissionDraft:
    title: str
    short_description: str
    long_description: str
    problem: str
    solution: str
    features: List[str]
    tech_stack: List[str]
    demo_script: List[str]
    github_readme_pitch: str


def _normalize_text(text: str) -> str:
    return re.sub(r"\s+", " ", text or "").strip()


def extract_info(raw_text: str, url: Optional[str] = None) -> ExtractedHackathonInfo:
    text = _normalize_text(raw_text)
    lower = text.lower()

    # Title heuristic: first strong line or URL fallback.
    title = "Unknown Hackathon"
    if text:
        first_sentence = re.split(r"[\n\r]|(?<=[.!?])\s+", text)[0].strip()
        title = first_sentence[:90] if first_sentence else title
    if url and title == "Unknown Hackathon":
        title = url.rstrip("/").split("/")[-1].replace("-", " ").title()

    prize_match = re.search(r"(?:\$|USD|USDT|USDt)\s?[0-9][0-9,]*(?:\s?(?:USD|USDT|USDt))?", text, re.I)
    prize_hint = prize_match.group(0) if prize_match else "Not clearly detected"

    deadline_match = re.search(
        r"(?:deadline|submission|ends?|before|by|until|close[sd]?|due)[^.!?]{0,80}",
        text,
        re.I,
    )
    deadline_hint = deadline_match.group(0).strip() if deadline_match else "Not clearly detected"

    track_candidates = {
        "Local AI": ["local ai", "edge ai", "on-device", "privacy", "qvac"],
        "AI Agent": ["agent", "autonomous", "workflow", "assistant"],
        "Developer Tooling": ["developer", "tooling", "sdk", "api", "bounty"],
        "P2P / Web3": ["p2p", "wallet", "web3", "blockchain", "stablecoin"],
        "Data / Analytics": ["analytics", "dashboard", "metrics", "evaluation"],
        "Remote Sensing / Climate": ["climate", "disaster", "remote sensing", "satellite", "landslide"],
        "Medical Imaging": ["medical", "health", "imaging", "privacy-sensitive"],
    }

    tracks = [name for name, keys in track_candidates.items() if any(k in lower for k in keys)]
    if not tracks:
        tracks = ["AI Agent", "Developer Tooling"]

    keyword_pool = [
        "local ai", "edge ai", "privacy", "qvac", "agent", "bounty", "hackathon",
        "developer tooling", "dashboard", "rag", "p2p", "wallet", "remote sensing",
        "medical imaging", "submission", "demo", "open source",
    ]
    keywords = [kw for kw in keyword_pool if kw in lower]

    return ExtractedHackathonInfo(
        title=title,
        prize_hint=prize_hint,
        tracks=tracks,
        deadline_hint=deadline_hint,
        keywords=keywords,
    )


def score_opportunity(info: ExtractedHackathonInfo) -> ScoreBreakdown:
    tracks = {t.lower() for t in info.tracks}
    keywords = {k.lower() for k in info.keywords}

    fit = 55
    if "local ai" in tracks or "qvac" in keywords:
        fit += 20
    if "ai agent" in tracks:
        fit += 15
    if "developer tooling" in tracks:
        fit += 10
    if "medical imaging" in tracks or "remote sensing / climate" in tracks:
        fit += 10
    fit = min(fit, 100)

    speed = 70
    if "developer tooling" in tracks or "ai agent" in tracks:
        speed += 15
    if "p2p / web3" in tracks:
        speed -= 5
    if "medical imaging" in tracks:
        speed -= 10
    speed = max(0, min(speed, 100))

    prize = 60 if info.prize_hint == "Not clearly detected" else 80

    risk = 25
    if "p2p / web3" in tracks:
        risk += 10
    if "medical imaging" in tracks:
        risk += 15
    if "local ai" in tracks:
        risk += 5
    risk = max(0, min(risk, 100))

    total = round(fit * 0.38 + speed * 0.32 + prize * 0.18 + (100 - risk) * 0.12)
    decision = "GO" if total >= 72 else "MAYBE" if total >= 58 else "NO-GO"

    return ScoreBreakdown(total=total, fit=fit, speed=speed, prize=prize, risk=risk, decision=decision)


def recommend_project(info: ExtractedHackathonInfo, score: ScoreBreakdown) -> ProjectRecommendation:
    selected_track = "QVAC / Local AI / AI Agent" if "Local AI" in info.tracks else "AI Agent / Developer Tooling"

    return ProjectRecommendation(
        name="BountyScout Local AI",
        tagline="A privacy-first AI agent for hackathon and bounty go/no-go decisions.",
        selected_track=selected_track,
        mvp_scope=[
            "Paste a DoraHacks hackathon or bounty URL / description text.",
            "Extract prize, tracks, requirements, risks, and deadline hints.",
            "Generate a go/no-go score and the fastest feasible MVP idea.",
            "Create a delivery checklist for GitHub, README, demo video, and BUIDL submission.",
            "Export ready-to-use DoraHacks submission text.",
        ],
        tech_stack=[
            "FastAPI", "HTML/CSS/JavaScript", "BeautifulSoup", "local heuristic analyzer",
            "optional QVAC / Ollama local LLM integration", "Markdown export",
        ],
        risks=[
            "DoraHacks pages may change structure, so pasted text fallback is included.",
            "Judges may expect visible local AI integration; add QVAC/Ollama mode if time allows.",
            "Scoring is heuristic in the MVP; explain it as decision support, not absolute prediction.",
        ],
        build_plan=[
            "Day 1: implement URL/text analyzer and scoring dashboard.",
            "Day 1: generate BUIDL submission draft automatically.",
            "Day 2: record demo with 2-3 sample hackathon links.",
            "Day 2: polish README, screenshots, and DoraHacks submission.",
        ],
    )


def create_submission_draft(reco: ProjectRecommendation, info: ExtractedHackathonInfo, score: ScoreBreakdown) -> SubmissionDraft:
    long_description = (
        "BountyScout Local AI is a privacy-first decision assistant for hackathon builders. "
        "Users paste a DoraHacks hackathon or bounty link, or provide the raw challenge text, "
        "and the system analyzes the opportunity locally. It extracts key information such as "
        "tracks, prize hints, deadline hints, technical keywords, and risk factors. Then it generates "
        "a go/no-go score, the most feasible project direction, a delivery checklist, and ready-to-use "
        "BUIDL submission content. The MVP is designed for solo builders and small teams who need to "
        "quickly decide which bounty is worth entering and how to ship a focused demo. The project is "
        "local-first by default and can be extended with QVAC, Ollama, or other on-device AI backends "
        "for private reasoning over hackathon pages, developer documents, and project notes."
    )

    return SubmissionDraft(
        title=reco.name,
        short_description=reco.tagline,
        long_description=long_description,
        problem=(
            "Hackathon builders often waste time choosing opportunities that are not aligned with their skills, "
            "timeline, or technical constraints. Bounty information is scattered across pages, tracks, rules, and submission forms."
        ),
        solution=(
            "BountyScout turns a hackathon or bounty page into a structured decision report. It helps builders rapidly understand "
            "whether to participate, what to build, and what to submit."
        ),
        features=[
            "Hackathon URL and text analysis",
            "Go / No-Go scoring",
            "Track and keyword extraction",
            "Fastest MVP recommendation",
            "Delivery checklist generation",
            "DoraHacks BUIDL submission draft generation",
            "Local-first architecture with optional local LLM extension",
        ],
        tech_stack=reco.tech_stack,
        demo_script=[
            "Open BountyScout Local AI in the browser.",
            "Paste a DoraHacks hackathon URL or challenge text.",
            "Click Analyze Opportunity.",
            "Show extracted tracks, score breakdown, and GO/MAYBE/NO-GO decision.",
            "Show the generated project idea and delivery checklist.",
            "Copy the generated BUIDL submission text into DoraHacks.",
        ],
        github_readme_pitch=(
            f"Target analyzed: {info.title}. Decision: {score.decision} with score {score.total}/100. "
            "BountyScout helps builders transform hackathon pages into actionable build plans and submission materials."
        ),
    )


def analyze(raw_text: str, url: Optional[str] = None) -> Dict:
    info = extract_info(raw_text=raw_text, url=url)
    score = score_opportunity(info)
    reco = recommend_project(info, score)
    draft = create_submission_draft(reco, info, score)

    return {
        "extracted": asdict(info),
        "score": asdict(score),
        "recommendation": asdict(reco),
        "submission_draft": asdict(draft),
    }
