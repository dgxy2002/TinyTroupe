"""Haze labeller (rubric haze-label-v1 in research_questions/haze_labeller_rubric.md).

Steps:
  sample  --out label-test1
      Test sample (seed 20261206): 100 real comments per country (SG, MY, ID) spread over the 9 rounds, plus 150
      simulated public posts from HS7A pilot R01 (40 SG, 40 MY, 40 ID, 30 BN citizens; no government agents),
      shuffled together. Writes items.jsonl (with source) and hand_items.txt (the first 50 real comments, for the
      hand check made before any model label is seen).
  label   --out label-test1 --model anthropic/claude-sonnet-5.5 --pass a
      Labels every item, 25 per call, through OpenRouter. The labeller sees id, posting country and text only.
      Writes labels_<model>_<pass>.jsonl and prints the cost. Retries a batch when the reply is malformed or misses
      ids (costs of failed attempts are counted).
  report  --out label-test1
      Agreement between passes, against the hand labels (hand_labels.jsonl), Sonnet against Haiku, and the length
      check, as fixed in the rubric file.

Output folder: research_news_sources/youtube/<out>/ (gitignored: it holds raw comment text, to be deleted with the raw
comments by 4 Jan 2027; label files without text may be kept).
"""
from __future__ import annotations

import argparse
import json
import os
import random
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

import requests
from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parents[2]
YT = ROOT / "research_news_sources" / "youtube"
RUBRIC_FILE = ROOT / "research_questions" / "haze_labeller_rubric.md"
VERSION = "haze-label-v1"
HS7A = ROOT / "research_questions" / "outputs" / "society-hs7a-pilot1" / "transcripts" / "R01.json"
SEED = 20261206
BATCH = 25
CC = {"Singapore": "SG", "Malaysia": "MY", "Indonesia": "ID", "Brunei": "BN"}
sys.path.insert(0, str(Path(__file__).resolve().parent))
from haze_youtube_collect import ROUNDS, round_of, sgt_date  # noqa: E402


def rubric_prompt() -> str:
    text = RUBRIC_FILE.read_text(encoding="utf-8")
    return text.split("<!-- PROMPT START -->", 1)[1].split("<!-- PROMPT END -->", 1)[0].strip()


def out_dir(name: str) -> Path:
    return YT / name


# ---------------------------------------------------------------- sample
def sample(name: str) -> None:
    d = out_dir(name)
    if d.exists():
        sys.exit(f"{d} exists; choose a new --out")
    rng = random.Random(SEED)
    by_cell = defaultdict(list)
    for f in sorted((YT / "comments").glob("*.jsonl")):
        for line in open(f, encoding="utf-8"):
            r = json.loads(line)
            rnd = round_of(sgt_date(r["published"]))
            if rnd and r["text"].strip():
                by_cell[(r["country_cell"], rnd)].append(r)
    items = []
    for c in ("SG", "MY", "ID"):
        picked = []
        for rnd, _ in ROUNDS:
            pool = sorted(by_cell[(c, rnd)], key=lambda r: r["comment_id"])
            picked += rng.sample(pool, min(12, len(pool)))
        rng.shuffle(picked)
        for r in picked[:100]:
            items.append({"source": "real", "country": c, "text": r["text"], "round": round_of(sgt_date(r["published"])),
                          "ref": r["comment_id"]})
    data = json.loads(HS7A.read_text(encoding="utf-8"), strict=False)
    scen = data["scenario"]
    countries = (scen.get("profile_treatment") or {}).get("countries") or {}
    agent_cc = {a["display_name"]: CC[countries[role]] for role, a in scen["agents"].items() if not role.endswith("-G")}
    posts = defaultdict(list)
    for e in data["events"]:
        if e.get("type") == "TALK" and e.get("content") and e.get("accepted", True) and e["agent"] in agent_cc:
            text = re.sub(r"^\s*STRATEGY:\s*[A-Z_ ]+\.\s*", "", e["content"]).strip()
            posts[agent_cc[e["agent"]]].append({"text": text, "round": e["round"], "ref": f"{e['agent']}|{e['round']}|{e.get('turn')}"})
    for c, n in (("SG", 40), ("MY", 40), ("ID", 40), ("BN", 30)):
        for p in rng.sample(posts[c], n):
            items.append({"source": "sim", "country": c, "text": p["text"], "round": f"HS7A r{p['round']}", "ref": p["ref"]})
    rng.shuffle(items)
    ids = rng.sample(range(10000, 99999), len(items))
    for it, i in zip(items, ids):
        it["id"] = f"t{i}"
    d.mkdir(parents=True)
    with open(d / "items.jsonl", "w", encoding="utf-8") as f:
        for it in items:
            f.write(json.dumps(it, ensure_ascii=False) + "\n")
    real = [it for it in items if it["source"] == "real"][:50]
    with open(d / "hand_items.txt", "w", encoding="utf-8") as f:
        for it in real:
            f.write(f"[{it['id']}] ({it['country']}) {it['text']}\n\n")
    print(f"{len(items)} items ({Counter(i['source'] for i in items)}); hand-check items: {len(real)}")


# ---------------------------------------------------------------- label
def _call(model: str, prompt: str, batch: list[dict]) -> tuple[list | None, float, dict]:
    user = "Items:\n" + "\n".join(json.dumps({"id": it["id"], "country": it["country"], "text": it["text"]},
                                             ensure_ascii=False) for it in batch)
    body = {"model": model, "messages": [{"role": "system", "content": prompt}, {"role": "user", "content": user}],
            "max_tokens": 16000, "usage": {"include": True}}
    r = requests.post("https://openrouter.ai/api/v1/chat/completions",
                      headers={"Authorization": f"Bearer {os.environ['OPENROUTER_API_KEY']}"}, json=body, timeout=600)
    r.raise_for_status()
    resp = r.json()
    usage = resp.get("usage", {})
    content = resp["choices"][0]["message"]["content"] or ""
    try:
        got = json.loads(re.search(r"\{.*\}", content, re.S).group(0))["items"]
    except (AttributeError, json.JSONDecodeError, KeyError, TypeError):
        return None, usage.get("cost") or 0, usage
    return got, usage.get("cost") or 0, usage


def label(name: str, model: str, pass_id: str, workers: int = 1, resume: bool = False,
          d: Path | None = None) -> None:
    """Label every item. With --resume, items already in the label file are skipped (to fill batches that failed).
    A batch that fails three times is logged and skipped, so a resume can fill it. `d` overrides the folder (HS8
    simulated posts are labelled in research_questions/outputs/<name>/ by haze_hs8_score.py)."""
    import threading
    from concurrent.futures import ThreadPoolExecutor

    d = d or out_dir(name)
    items = [json.loads(l) for l in open(d / "items.jsonl", encoding="utf-8")]
    path = d / f"labels_{model.split('/')[-1]}_{pass_id}.jsonl"
    done = set()
    if path.exists():
        if not resume:
            sys.exit(f"{path.name} exists (use --resume to fill missing items)")
        done = {json.loads(l)["id"] for l in open(path, encoding="utf-8")}
    todo = [it for it in items if it["id"] not in done]
    batches = [todo[i:i + BATCH] for i in range(0, len(todo), BATCH)]
    prompt = rubric_prompt()
    lock = threading.Lock()
    state = {"total": 0.0, "done": 0, "failed": 0, "toks": Counter()}
    f = open(path, "a", encoding="utf-8")

    def run(batch):
        want = {it["id"] for it in batch}
        got = None
        for attempt in range(1, 4):
            try:
                got, cost, usage = _call(model, prompt, batch)
            except requests.RequestException as e:
                got, cost, usage = None, 0, {}
                print(f"  request error: {e}", flush=True)
            with lock:
                state["total"] += cost
                state["toks"].update({k: usage.get(k) or 0 for k in ("prompt_tokens", "completion_tokens")})
            if got is not None and want <= {g.get("id") for g in got}:
                break
            got = None
            print(f"  batch starting {batch[0]['id']}: malformed or missing ids, retry {attempt}", flush=True)
        with lock:
            if got is None:
                state["failed"] += 1
                print(f"  batch starting {batch[0]['id']} FAILED three times; left for --resume", flush=True)
                return
            for g in got:
                if g.get("id") in want:
                    f.write(json.dumps({"version": VERSION, "model": model, "pass": pass_id, **g},
                                       ensure_ascii=False) + "\n")
                    want.discard(g.get("id"))
            f.flush()
            state["done"] += 1
            if state["done"] % 20 == 0 or state["done"] == len(batches):
                print(f"batches {state['done']}/{len(batches)}, ${state['total']:.4f}", flush=True)

    with ThreadPoolExecutor(max_workers=workers) as ex:
        list(ex.map(run, batches))
    f.close()
    toks = state["toks"]
    print(f"{path.name}: ${state['total']:.4f}, tokens {dict(toks)}, failed batches {state['failed']}")
    with open(d / "costs.txt", "a", encoding="utf-8") as fc:
        fc.write(f"{path.name}{' (resume)' if resume else ''}\t{state['total']:.4f}\t{toks['prompt_tokens']}\t"
                 f"{toks['completion_tokens']}\n")


def full(name: str) -> None:
    """Every collected comment as an item (country = the uploader's country cell), shuffled with the fixed seed so
    that a batch mixes videos, countries and dates, as in the test."""
    d = out_dir(name)
    if d.exists():
        sys.exit(f"{d} exists; choose a new --out")
    rows = []
    for fpath in sorted((YT / "comments").glob("*.jsonl")):
        for line in open(fpath, encoding="utf-8"):
            r = json.loads(line)
            if r["text"].strip():
                rows.append(r)
    rows.sort(key=lambda r: r["comment_id"])
    random.Random(SEED).shuffle(rows)
    d.mkdir(parents=True)
    with open(d / "items.jsonl", "w", encoding="utf-8") as fo:
        for n, r in enumerate(rows):
            fo.write(json.dumps({"id": f"c{n:05d}", "source": "real", "country": r["country_cell"], "text": r["text"],
                                 "round": round_of(sgt_date(r["published"])), "ref": r["comment_id"],
                                 "video_id": r["video_id"], "published": r["published"]}, ensure_ascii=False) + "\n")
    print(f"{len(rows)} comments written to {d / 'items.jsonl'}")


# ---------------------------------------------------------------- report
SCORES = ["anger", "worry", "relief"]
TOWARD = [("hostility", "ID"), ("support", "ID"), ("hostility", "MY"), ("support", "MY"), ("hostility", "SG"),
          ("support", "SG")]
BLAMED = ["own_government", "indonesian_government", "other_government", "companies_linked_to_sg_my",
          "companies_other", "smallholders_farmers", "nature", "indonesia_people"]
DEMAND = ["apology", "compensation_or_legal_action", "boycott_or_sanctions", "action_against_companies",
          "own_government_act", "other_government_act", "cooperation"]


def binary(lab: dict) -> dict:
    out = {"relevant": bool(lab.get("relevant"))}
    for k in SCORES:
        out[k] = (lab.get(k) or 1) >= 3
    tw = {t.get("country"): t for t in (lab.get("toward") or []) if isinstance(t, dict)}
    for kind, c in TOWARD:
        out[f"{kind}_{c}"] = ((tw.get(c) or {}).get(kind) or 1) >= 3
    for k in BLAMED:
        out[f"blamed:{k}"] = k in (lab.get("blamed") or [])
    for k in DEMAND:
        out[f"demand:{k}"] = k in (lab.get("demand") or [])
    return out


def load_labels(path: Path) -> dict:
    return {r["id"]: binary(r) for r in map(json.loads, open(path, encoding="utf-8"))} if path.exists() else {}


def kappa(a: list[bool], b: list[bool]) -> tuple[float, float | None, int]:
    n = len(a)
    agree = sum(x == y for x, y in zip(a, b)) / n
    pa, pb = sum(a) / n, sum(b) / n
    pe = pa * pb + (1 - pa) * (1 - pb)
    k = None if pe == 1 else (agree - pe) / (1 - pe)
    return agree, k, max(sum(a), sum(b))


def compare(x: dict, y: dict, ids: list[str], dims: list[str]) -> list[str]:
    rows = []
    for dim in dims:
        a = [x[i][dim] for i in ids]
        b = [y[i][dim] for i in ids]
        agree, k, npos = kappa(a, b)
        ks = "  n/a" if k is None else f"{k:5.2f}"
        rows.append(f"| {dim} | {npos} | {agree * 100:.0f}% | {ks} |")
    return rows


def report(name: str) -> None:
    d = out_dir(name)
    items = {it["id"]: it for it in map(json.loads, open(d / "items.jsonl", encoding="utf-8"))}
    L = {k: load_labels(d / f"labels_{k}.jsonl") for k in
         ("claude-sonnet-5.5_a", "claude-sonnet-5.5_b", "claude-haiku-5.5_a", "claude-haiku-5.5_b")}
    hand = load_labels(d / "hand_labels.jsonl")
    dims = ["relevant"] + SCORES + [f"{k}_{c}" for k, c in TOWARD] + [f"blamed:{k}" for k in BLAMED] + \
        [f"demand:{k}" for k in DEMAND]
    head = ["| Dimension | Present (max of the two) | Agreement | Kappa |", "|---|---|---|---|"]
    out = [f"# Labeller test report ({VERSION}, {name})", ""]
    all_ids = sorted(items)
    for title, x, y, ids in (
            ("Sonnet pass a vs pass b (all items)", "claude-sonnet-5.5_a", "claude-sonnet-5.5_b", all_ids),
            ("Haiku pass a vs pass b (all items)", "claude-haiku-5.5_a", "claude-haiku-5.5_b", all_ids),
            ("Sonnet a vs Haiku a (all items)", "claude-sonnet-5.5_a", "claude-haiku-5.5_a", all_ids)):
        if L[x] and L[y]:
            out += [f"## {title}", ""] + head + compare(L[x], L[y], ids, dims) + [""]
    if hand:
        hid = sorted(hand)
        for m in ("claude-sonnet-5.5_a", "claude-haiku-5.5_a"):
            if L[m]:
                out += [f"## {m} vs hand labels ({len(hid)} real comments)", ""] + head + \
                    compare(L[m], hand, hid, dims) + [""]
    # length check on Sonnet pass a
    raw = {r["id"]: r for r in map(json.loads, open(d / "labels_claude-sonnet-5.5_a.jsonl", encoding="utf-8"))} \
        if L["claude-sonnet-5.5_a"] else {}
    if raw:
        out += ["## Length check (Sonnet pass a; relevant items; share present in shorter / longer half)", "",
                "| Source | Dimension | Shorter half | Longer half | Flag |", "|---|---|---|---|---|"]
        for src in ("sim", "real"):
            ids = [i for i in all_ids if items[i]["source"] == src and L["claude-sonnet-5.5_a"][i]["relevant"]]
            ids.sort(key=lambda i: len(items[i]["text"]))
            h = len(ids) // 2
            for dim in SCORES + ["hostility_ID", "support_ID"]:
                s = sum(L["claude-sonnet-5.5_a"][i][dim] for i in ids[:h]) / max(h, 1)
                lg = sum(L["claude-sonnet-5.5_a"][i][dim] for i in ids[h:]) / max(len(ids) - h, 1)
                flag = "FLAG" if src == "sim" and lg > 2 * s and lg - s >= 0.10 else ""
                out.append(f"| {src} | {dim} | {s * 100:.0f}% | {lg * 100:.0f}% | {flag} |")
        out.append("")
        # filter outcome on real comments
        fit = {"SG": {"en"}, "MY": {"ms", "en", "mixed"}, "ID": {"id"}}
        real = [i for i in all_ids if items[i]["source"] == "real"]
        kept = [i for i in real if raw[i].get("language") in fit[items[i]["country"]] and raw[i].get("writer") == "same"]
        rel = [i for i in kept if raw[i].get("relevant")]
        out += ["## Real comments after the country filter (Sonnet pass a)", "",
                "| Country | Sampled | Language fits and writer same | Of those, relevant |", "|---|---|---|---|"]
        for c in ("SG", "MY", "ID"):
            out.append(f"| {c} | {sum(items[i]['country'] == c for i in real)} | "
                       f"{sum(items[i]['country'] == c for i in kept)} | {sum(items[i]['country'] == c for i in rel)} |")
        out.append("")
    if (d / "costs.txt").exists():
        out += ["## Cost", "", "| File | USD | Prompt tokens | Completion tokens |", "|---|---|---|---|"]
        out += [f"| {' | '.join(l.split(chr(9)))} |" for l in open(d / "costs.txt", encoding="utf-8").read().splitlines()]
    (d / "report.md").write_text("\n".join(out) + "\n", encoding="utf-8")
    print("\n".join(out))


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("step", choices=["sample", "full", "label", "report"])
    ap.add_argument("--out", required=True)
    ap.add_argument("--model", default="anthropic/claude-sonnet-5.5")
    ap.add_argument("--pass", dest="pass_id", default="a")
    ap.add_argument("--workers", type=int, default=1)
    ap.add_argument("--resume", action="store_true")
    a = ap.parse_args()
    load_dotenv(ROOT / ".env")
    if a.step == "sample":
        sample(a.out)
    elif a.step == "full":
        full(a.out)
    elif a.step == "label":
        label(a.out, a.model, a.pass_id, a.workers, a.resume)
    else:
        report(a.out)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
