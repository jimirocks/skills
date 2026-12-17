#!/usr/bin/env python3
"""Evaluate trigger accuracy (recall & precision) of ai-adoption-coach.

Installs all repo skills into an isolated /tmp workspace (so catalog collisions
with sibling skills like `czech-style` are tested honestly), runs each query
`--runs` times per `--model`, and terminates each run as soon as skill selection
(or a first turn without skill selection) is observed.

Usage:
    python3 tests/ai-adoption-coach/run_triggers.py \
        --model opencode-go/claude-haiku-5-5 \
        --model opencode-go/qwen4-max \
        --model opencode-go/gpt-6-luna \
        --runs 3
"""

from __future__ import annotations

import argparse
import concurrent.futures
import json
import os
import shutil
import signal
import subprocess
import sys
import tempfile
import time
from pathlib import Path

TARGET_SKILL = "ai-adoption-coach"
REPO_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_QUERIES = Path(__file__).resolve().parent / "triggers.json"
RESULTS_DIR = Path(__file__).resolve().parent / "results"


def prepare_workspace(base: Path) -> Path:
    ws = Path(tempfile.mkdtemp(prefix="oc-trig-", dir=str(base)))
    cfg = {
        "$schema": "https://opencode.ai/config.json",
        "policies": [
            {"action": "mcp.use", "resource": "*", "effect": "deny"},
            {"action": "websearch.use", "resource": "*", "effect": "deny"},
            {"action": "tool.use", "resource": "external_directory:*", "effect": "deny"},
            {"action": "tool.use", "resource": "webfetch:*", "effect": "deny"},
        ],
    }
    (ws / "opencode.json").write_text(json.dumps(cfg, indent=2), encoding="utf-8")
    skills_dst = ws / ".opencode" / "skills"
    skills_dst.mkdir(parents=True, exist_ok=True)
    for sd in (REPO_ROOT / "skills").iterdir():
        if sd.is_dir() and not sd.name.startswith("."):
            shutil.copytree(sd, skills_dst / sd.name)
    return ws


def run_single_probe(model: str, item: dict, run_idx: int, tmp_base: Path, timeout_s: int = 90) -> dict:
    ws = prepare_workspace(tmp_base)
    cmd = [
        "opencode",
        "run",
        "--archived",
        "--auto",
        "--format",
        "json",
        "--model",
        model,
        item["query"],
    ]
    t0 = time.monotonic()
    skills_called: list[str] = []
    tools_called: list[str] = []
    steps_finished = 0
    timed_out = False
    err_msg = ""

    proc = subprocess.Popen(
        cmd,
        cwd=str(ws),
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        start_new_session=True,
    )
    try:
        assert proc.stdout is not None
        while True:
            if time.monotonic() - t0 > timeout_s:
                timed_out = True
                break
            line = proc.stdout.readline()
            if not line:
                break
            line = line.strip()
            if not line.startswith("{"):
                continue
            try:
                ev = json.loads(line)
            except json.JSONDecodeError:
                continue
            part = ev.get("part", {})
            ptype = part.get("type")
            if ptype == "tool":
                tname = part.get("tool", "")
                tools_called.append(tname)
                if tname == "skill":
                    sid = part.get("state", {}).get("input", {}).get("id", "")
                    if sid:
                        skills_called.append(sid)
                    # Early stop as soon as target skill fires
                    if sid == TARGET_SKILL:
                        break
            elif ptype == "step-finish":
                steps_finished += 1
                reason = part.get("reason", "")
                # Turn completed without calling skill, or 3 tool steps passed without skill
                if reason == "stop" or (steps_finished >= 3 and TARGET_SKILL not in skills_called):
                    break
    finally:
        if proc.poll() is None:
            try:
                os.killpg(proc.pid, signal.SIGTERM)
                proc.wait(timeout=3)
            except Exception:
                try:
                    os.killpg(proc.pid, signal.SIGKILL)
                except Exception:
                    pass
        else:
            stderr_out = (proc.stderr.read() if proc.stderr else "").strip()
            if proc.returncode not in (0, None) and not skills_called and steps_finished == 0:
                err_msg = stderr_out[-300:]
        shutil.rmtree(ws, ignore_errors=True)

    elapsed = round(time.monotonic() - t0, 2)
    fired = TARGET_SKILL in skills_called
    return {
        "model": model,
        "id": item["id"],
        "split": item["split"],
        "lang": item["lang"],
        "should_trigger": item["should_trigger"],
        "expected_other_skill": item.get("expected_other_skill"),
        "run": run_idx,
        "fired": fired,
        "skills_called": skills_called,
        "tools_called": tools_called,
        "elapsed_s": elapsed,
        "timed_out": timed_out,
        "error": err_msg,
    }


def summarize_model(model: str, probes: list[dict], queries: list[dict]) -> dict:
    by_id: dict[str, list[dict]] = {}
    for p in probes:
        by_id.setdefault(p["id"], []).append(p)

    per_query = []
    for q in queries:
        runs = by_id.get(q["id"], [])
        n = len(runs)
        fires = sum(1 for r in runs if r["fired"])
        rate = fires / n if n else 0.0
        passed = (rate >= 0.5) if q["should_trigger"] else (rate < 0.5)
        other_skills = sorted({s for r in runs for s in r["skills_called"] if s != TARGET_SKILL})
        per_query.append(
            {
                "id": q["id"],
                "split": q["split"],
                "lang": q["lang"],
                "should_trigger": q["should_trigger"],
                "expected_other_skill": q.get("expected_other_skill"),
                "fires": fires,
                "runs": n,
                "trigger_rate": round(rate, 3),
                "passed": passed,
                "other_skills": other_skills,
                "note": q["note"],
            }
        )

    def metrics(subset: list[dict]) -> dict:
        pos = [x for x in subset if x["should_trigger"]]
        neg = [x for x in subset if not x["should_trigger"]]
        pos_pass = sum(1 for x in pos if x["passed"])
        neg_pass = sum(1 for x in neg if x["passed"])
        fp_runs = sum(x["fires"] for x in neg)
        neg_runs = sum(x["runs"] for x in neg)
        tp_runs = sum(x["fires"] for x in pos)
        pos_runs = sum(x["runs"] for x in pos)
        return {
            "queries": len(subset),
            "query_pass_rate": round((pos_pass + neg_pass) / len(subset), 3) if subset else 0.0,
            "pos_query_pass": f"{pos_pass}/{len(pos)}",
            "neg_query_pass": f"{neg_pass}/{len(neg)}",
            "run_recall": round(tp_runs / pos_runs, 3) if pos_runs else 0.0,
            "run_fp_rate": round(fp_runs / neg_runs, 3) if neg_runs else 0.0,
        }

    return {
        "model": model,
        "overall": metrics(per_query),
        "train": metrics([x for x in per_query if x["split"] == "train"]),
        "val": metrics([x for x in per_query if x["split"] == "val"]),
        "per_query": per_query,
    }


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--queries", type=Path, default=DEFAULT_QUERIES)
    ap.add_argument("--model", action="append", dest="models", help="Model ID (repeatable)")
    ap.add_argument("--runs", type=int, default=3)
    ap.add_argument("--workers", type=int, default=6)
    ap.add_argument("--split", choices=["all", "train", "val"], default="all")
    ap.add_argument("--tag", default="iter1")
    args = ap.parse_args()

    models = args.models or ["opencode-go/claude-haiku-5-5"]
    all_queries = json.loads(args.queries.read_text(encoding="utf-8"))
    queries = [q for q in all_queries if args.split == "all" or q["split"] == args.split]

    tmp_base = Path("/tmp/opencode")
    tmp_base.mkdir(parents=True, exist_ok=True)
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)

    jobs = [
        (m, q, r)
        for m in models
        for q in queries
        for r in range(1, args.runs + 1)
    ]
    print(f"Running {len(jobs)} trigger probes ({len(queries)} queries × {args.runs} runs × {len(models)} models)…", flush=True)

    probes: list[dict] = []
    done = 0
    with concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as pool:
        futs = [pool.submit(run_single_probe, m, q, r, tmp_base) for (m, q, r) in jobs]
        for fut in concurrent.futures.as_completed(futs):
            res = fut.result()
            probes.append(res)
            done += 1
            if done % 12 == 0 or done == len(jobs):
                print(f"  [{done}/{len(jobs)}] completed", flush=True)

    summaries = [summarize_model(m, [p for p in probes if p["model"] == m], queries) for m in models]
    out = {
        "tag": args.tag,
        "timestamp": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "runs_per_query": args.runs,
        "summaries": summaries,
        "probes": probes,
    }
    out_path = RESULTS_DIR / f"triggers-{args.tag}.json"
    out_path.write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")

    for s in summaries:
        print(f"\n=== {s['model']} ===")
        for bucket in ("overall", "train", "val"):
            b = s[bucket]
            if b["queries"] == 0:
                continue
            print(
                f"  {bucket:7s}: pass={b['query_pass_rate']*100:5.1f}% "
                f"(pos {b['pos_query_pass']}, neg {b['neg_query_pass']}) "
                f"| run recall={b['run_recall']*100:5.1f}%, FP={b['run_fp_rate']*100:4.1f}%"
            )
        misses = [q for q in s["per_query"] if not q["passed"] or (q["should_trigger"] and q["trigger_rate"] < 1.0) or (not q["should_trigger"] and q["fires"] > 0)]
        for q in misses:
            flag = "FAIL" if not q["passed"] else "WARN"
            extra = f" other={q['other_skills']}" if q["other_skills"] else ""
            print(
                f"    {flag} {q['id']} [{q['split']}/{q['lang']}] "
                f"should={q['should_trigger']} fired={q['fires']}/{q['runs']}{extra} — {q['note']}"
            )

    print(f"\nSaved: {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
