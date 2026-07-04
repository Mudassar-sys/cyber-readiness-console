"""
Cyber Readiness scoring engine.

Single source of truth for the Red / Yellow / Green readiness scorecard.
The frontend mirrors this logic for a zero-backend demo; in production the
frontend (or any other system) calls the FastAPI /score endpoint which uses
this module.

You (the security team) own the questions, weights, and thresholds.
This code turns your inputs into a defensible, repeatable score.
"""
from __future__ import annotations
from dataclasses import dataclass, field
from typing import Dict, List


# Answer -> points
ANSWER_POINTS: Dict[str, int] = {"yes": 100, "part": 50, "no": 0}

# Thresholds for the verdict bands
GREEN_MIN = 80
YELLOW_MIN = 50


@dataclass(frozen=True)
class Domain:
    key: str
    name: str
    questions: List[str]
    weight: float = 1.0  # tune to make some domains count more


DOMAINS: List[Domain] = [
    Domain("iam", "Identity & Access",
           ["MFA enforced for all users", "Least-privilege / RBAC in place", "Automated offboarding process"], 1.2),
    Domain("data", "Data Protection",
           ["Encryption at rest and in transit", "Data classification defined", "DLP controls active"], 1.1),
    Domain("end", "Endpoint Security",
           ["EDR deployed everywhere", "Patch management automated", "Full-disk encryption on devices"], 1.0),
    Domain("mail", "Email Security",
           ["SPF, DKIM and DMARC configured", "Advanced phishing filtering", "Staff phishing training run"], 1.0),
    Domain("bak", "Backup & Recovery",
           ["Automated backups running", "Offsite / immutable copies", "Restore tested in last 90 days"], 1.2),
    Domain("grc", "Compliance & GRC",
           ["Framework mapped (SOC2/HIPAA/NIST)", "Policies documented & signed", "Risk register maintained"], 1.1),
    Domain("ir", "Incident Response",
           ["Incident response plan exists", "Central logging / SIEM", "Tabletop drill in last year"], 1.0),
]

RECOMMENDATIONS: Dict[str, str] = {
    "iam": "Enforce MFA everywhere and tighten role-based access — the fastest risk reduction.",
    "data": "Turn on encryption and data classification so sensitive data is provably protected.",
    "end": "Deploy EDR and automate patching to close the most-exploited endpoint gaps.",
    "mail": "Set SPF/DKIM/DMARC and add phishing training — email is the top attack vector.",
    "bak": "Add offsite immutable backups and test a restore — your ransomware safety net.",
    "grc": "Map to a framework and document policies so you are defensible under audit.",
    "ir": "Write an IR plan and enable central logging so you can detect and respond fast.",
}


def verdict(score: float) -> str:
    if score >= GREEN_MIN:
        return "GREEN"
    if score >= YELLOW_MIN:
        return "YELLOW"
    return "RED"


def domain_score(answers: List[str]) -> int:
    if not answers:
        return 0
    total = sum(ANSWER_POINTS.get(a, 0) for a in answers)
    return round(total / len(answers))


def assess(responses: Dict[str, List[str]]) -> dict:
    """
    responses: {domain_key: [answer, ...]} where answer in {"yes","part","no"}
    returns a full scorecard dict.
    """
    per_domain = {}
    weighted_sum = 0.0
    weight_total = 0.0
    for d in DOMAINS:
        ds = domain_score(responses.get(d.key, []))
        per_domain[d.key] = {"name": d.name, "score": ds, "verdict": verdict(ds)}
        weighted_sum += ds * d.weight
        weight_total += d.weight

    overall = round(weighted_sum / weight_total) if weight_total else 0

    gaps = sorted(
        ({"key": d.key, "name": d.name, "score": per_domain[d.key]["score"],
          "action": RECOMMENDATIONS[d.key]}
         for d in DOMAINS if per_domain[d.key]["score"] < GREEN_MIN),
        key=lambda g: g["score"],
    )

    return {
        "overall": overall,
        "verdict": verdict(overall),
        "domains": per_domain,
        "priority_actions": gaps[:4],
    }


if __name__ == "__main__":
    sample = {d.key: ["yes", "part", "no"] for d in DOMAINS}
    from json import dumps
    print(dumps(assess(sample), indent=2))
