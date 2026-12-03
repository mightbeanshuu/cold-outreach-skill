#!/usr/bin/env python3
"""Build Satyam's cold-email drafts from CONTACTS-*.tsv + COMPANY info below.
Every fact comes from SATYAM-FACTS.md. Output: drafts.json + drafts.txt (for review)."""
import csv, json, sys, pathlib

HERE = pathlib.Path(__file__).parent
RESUME = "https://drive.google.com/file/d/10Ta6C1w4BjucNNPgTZyIpka0IRmSkhx-/view?usp=sharing"

P = {  # project bullets (verbatim facts from his resume)
 "voice": [
  "Memory Card Voice Bot: a real-time voice agent on Pipecat (Deepgram STT/TTS + Groq LLM) over WebRTC, with FastAPI, Redis and Postgres.",
  "A deterministic Python engine judges every answer in code, so the game state never reaches the LLM; dual Host/Coach agents share one voice channel.",
  "Redis-backed TTS/LLM caching, snapshot-based mid-game reconnects and prompt-injection guardrails.",
 ],
 "agent": [
  "Cogent: a terminal autonomous coding agent (TypeScript/Node) on Gemini and Groq, with filesystem and shell tools in a read-act loop.",
  "Context compaction, session persistence, incremental diff previews and per-tool approval gates, so every action stays reviewable during long runs.",
  "LFX Mentee at The Linux Foundation (Knative): extended the MCP toolchain connecting LLM agents to cloud-native infra, and shipped a Go fix to Knative's MCP server with regression tests.",
 ],
 "infra": [
  "LimitPlane: an AI-aware multi-tenant rate limiter in Go, sustaining 11.3M checks/sec in-process and 47k req/sec over HTTP with zero allocations per check.",
  "Lock-striped token buckets gave a 4.5x gain (3.9M to 17.4M checks/sec on 8 cores); I wrote the Redis RESP client, JWT auth and Stripe webhook verification from scratch.",
  "A Kubernetes operator with CRDs, an XDP fast path and a live WebSocket dashboard.",
 ],
}
CRED_ENG = [
 "LFX Mentee, The Linux Foundation (Knative): Go fix to Knative's MCP server, with regression tests.",
 "Open-source contributor to Dipy: 29 PRs (17 merged) on numerical edge cases and CI reliability.",
 "Ranked 129 out of 34,000+ in ICPC; National Finalist at SEBI TechSprint (Top 150 of 3,000+ teams).",
]

PROJ = {
 "voice": "Memory Card Voice Bot: real-time voice agent on Pipecat (Deepgram STT/TTS + Groq LLM) over WebRTC; a deterministic Python engine judges answers so game state never reaches the LLM; Redis caching, mid-game reconnects, prompt-injection guardrails.",
 "agent": "Cogent: terminal autonomous coding agent (TypeScript) on Gemini and Groq with filesystem/shell tools, context compaction, diff previews and per-tool approval gates.",
 "infra": "LimitPlane: AI-aware multi-tenant rate limiter in Go, 11.3M checks/sec in-process and 47k req/sec over HTTP; lock-striped token buckets (4.5x), K8s operator with CRDs and an XDP fast path.",
}
ORDER = {"voice":["voice","infra","agent"], "agent":["agent","infra","voice"], "infra":["infra","agent","voice"]}
EXP = [
 "LFX Mentee, The Linux Foundation (Knative), Jun-Aug 2026: extended the MCP toolchain connecting LLM agents to cloud-native infra; shipped a Go fix to Knative's MCP server with regression tests.",
 "Open-source SDE, Dipy (Feb 2026-present): 29 PRs (17 merged) on numerical edge cases; GitHub Actions CI, +15% test coverage.",
]
ACH = "Ranked 129 out of 34,000+ in ICPC; National Finalist at SEBI TechSprint and Huawei (Top 150 of 3,000+ teams)."

def art(role):
    return ("an " if role[0].upper() in "AEIOU" else "a ") + role

def body(c):
    first = c["first"]; co = c["company"]; role = c["role"]; kind = c["kind"]
    also = "\n\nI have also written to a couple of your colleagues, so apologies if this reaches you more than once." if c.get("also") == "1" else ""
    head = (f"Hi {first},\n\n"
            f"I'm Satyam Kumar, a final-year B.Tech AI & ML student at BIT Mesra (2027, CGPA 8/10), "
            f"writing about {art(role)} role at {co} in Bengaluru. I can join immediately.\n\n")
    if kind == "hr":
        return (head +
            f"About {co}: {c['desc']}\n\n"
            f"Why I'm a fit:\n{c["align"].replace("\\n","\n")}\n\n"
            f"Experience:\n- Selected as an LFX Mentee by The Linux Foundation (Knative), where my code fix was shipped.\n"
            f"- Open-source developer on Dipy, a scientific Python library: 17 merged contributions.\n\n"
            f"Achievements:\n- {ACH}\n\n"
            f"Could you let me know if there is a fit, or point me to the right hiring manager? A 10-minute call works too.{also}\n\n"
            f"Resume: {RESUME}\n\n")
    projs = "\n".join("- " + PROJ[k] for k in ORDER[c["fit"]][:2])
    exps = "\n".join("- " + e for e in EXP)
    return (head +
        f"About {co}: {c['desc']}\n\n"
        f"How my work lines up:\n{c["align"].replace("\\n","\n")}\n\n"
        f"Experience:\n{exps}\n\n"
        f"Projects:\n{projs}\n\n"
        f"Achievements:\n- {ACH}\n\n"
        f"Would you have 15 minutes this week for a quick call? If someone else owns this hiring, a pointer would mean a lot.{also}\n\n"
        f"Resume: {RESUME}\n\n")

SIG = "Best regards,\nSatyam Kumar\nB.Tech AI & ML, BIT Mesra | +91-7992401933\ngithub.com/satyambitm | linkedin.com/in/satyambitm"

def main(paths):
    out = []
    for p in paths:
        for c in csv.DictReader(open(p), delimiter="\t"):
            if not c.get("email") or c["email"] in ("NONE", ""):
                continue
            subj = f"{c['role']} | Satyam Kumar, BIT Mesra (2027)"
            out.append({"to": c["email"], "company": c["company"], "name": c["first"], "kind": c["kind"],
                        "subject": subj, "body": body(c) + SIG})
    seen = set(); dedup = []
    for d in out:
        if d["to"].lower() in seen: continue
        seen.add(d["to"].lower()); dedup.append(d)
    (HERE / "drafts.json").write_text(json.dumps(dedup, indent=1))
    with open(HERE / "drafts.txt", "w") as f:
        for d in dedup:
            f.write(f"=== {d['company']} -> {d['to']} [{d['kind']}]\nSubject: {d['subject']}\n\n{d['body']}\n\n")
    print(len(dedup), "drafts")

if __name__ == "__main__":
    main(sys.argv[1:])
