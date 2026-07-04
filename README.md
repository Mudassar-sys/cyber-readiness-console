# Cyber Readiness Console

A small, production-style internal tool: a Red / Yellow / Green cybersecurity and compliance readiness scorecard. Answer across seven domains, get an instant score, a domain radar, and prioritized next steps. Built front-to-back to show how I ship.

**Live demo:** https://cyber-readiness-console.vercel.app  (live and interactive)

---

## Why I built this for Mostro

I read your post carefully. You are not looking for someone to explain cybersecurity to you, you are the expert. You are looking for a **builder** who:

- writes and debugs **Python** confidently,
- lives in **GitHub** (branches, PRs, clean commits),
- ships **websites, dashboards, and internal systems**,
- deploys on **Cloudflare**,
- builds fast with **AI-assisted coding** (Claude Code, Cursor, Copilot),
- and troubleshoots independently, without hand-holding.

So instead of writing "I can do that," I built something in your world. This is your Red/Yellow/Green readiness idea turned into a working tool in a few hours. **You own the security logic and the controls. I turn your specs into clean, deployable software.**

That is the whole pitch: you bring the domain, I bring the build.

---

## What it does

- 7 security and compliance domains: Identity & Access, Data Protection, Endpoint, Email Security, Backup & Recovery, Compliance / GRC, Incident Response.
- Live scoring engine: each answer (Yes / Partial / No) updates the overall score, a colored gauge, a domain radar chart, per-domain bars, and a prioritized action list, instantly.
- Red / Yellow / Green verdict with a plain-language posture summary.
- Zero dependencies on the frontend, so it drops onto any host.

## Stack

| Layer | Tech | Why |
| --- | --- | --- |
| Frontend | HTML, CSS, vanilla JS + SVG | Fast, dependency-free, easy to theme to a brand |
| Scoring engine | **Python** (`scorer.py`) | Single source of truth for scoring, weights, and recommendations |
| API | **FastAPI** (`app.py`) | Clean `/score` endpoint the frontend or other systems can call |
| Hosting | **Cloudflare Pages** (static) + Workers/API | Your stack, global edge, simple deploys |
| Source control | **GitHub** | Branches, PRs, versioned, reviewable |
| Build workflow | AI-assisted (Claude Code / Cursor) | Ship features fast, then review and harden |

## Architecture

```
Browser (index.html)
   |  answers (JSON)
   v
FastAPI  /score   (app.py)
   |
   v
scorer.py  ->  domain scores + overall + Red/Yellow/Green + recommendations
   |
   v
JSON back to the UI  ->  gauge, radar, bars, actions

Static UI hosted on Cloudflare Pages.
Scoring API deployable as a Worker / serverless function.
```

The frontend ships a mirrored copy of the scoring logic so the demo runs with no backend, and the same logic lives in `scorer.py` as the production source of truth.

## Run it locally

```bash
pip install -r requirements.txt
uvicorn app:app --reload      # API at http://localhost:8000/score
# open index.html in a browser for the UI
```

Example API call:

```bash
curl -X POST http://localhost:8000/score \
  -H "Content-Type: application/json" \
  -d '{"iam":["yes","part","no"],"data":["yes","yes","part"], "...":"..."}'
```

## How I work

- Small, readable commits and PRs, not one giant dump.
- I follow a build spec and ship it, then flag anything unclear early instead of guessing.
- I document what I build (this README is an example).
- Fast learner: point me at Claude Code, GoHighLevel, or a new API and I ramp quickly.

## About

Built by a full-stack builder (Python + web + Cloudflare), part of the CrewNexa team. Reliable, communicative, and here to ship real things, not push paper.
