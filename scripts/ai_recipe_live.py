#!/usr/bin/env python3
"""Run the recipe matrix against the owner's real conversation agent.

The simulation in ``ai_recipe_sim.py`` builds the prompts and scores the
answers; the model's half is a file.  This script fills that half with the
owner's own agent over ``/api/conversation/process``, so a matrix of dishes and
prompt arms is one command:

    python scripts/ai_recipe_live.py --matrix scripts/fixtures/recipe_matrix.json \
        --arms name=path[,name=path...] --out runs/round1 [--limit 3] [--jobs 5]

Each arm is a checkout of this component (the working tree, a ``git worktree``
of an older commit, ...).  Prompts are built by the arm's own code, parsed by
the arm's own parser, and scored by THIS checkout's yardstick, so an older arm
with no validator is still measured with today's instrument.

The token comes from ``$freebufff_web_kce``; it is never written anywhere.

Last Updated: 07 Dec 2026
Last Change: first version - matrix runs against the live agent
"""

from __future__ import annotations

import argparse
import json
import os
import random
import re
import sys
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from types import SimpleNamespace
from typing import Any, Dict, List, Optional

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "scripts"))
import ai_recipe_sim as sim  # noqa: E402

HA = "https://hemmapaj.svenskamuskler.com"
# The agent the integration is configured with on this instance (read from
# /api/kitchen_cooking_engine/ai_settings), not a preferred one: the simulation
# has to fail where the app fails.
AGENT = os.environ.get("KCE_SIM_AGENT", "conversation.chef_backup")
TOKEN_ENV = "freebufff_web_kce"
CUISINES = REPO / "custom_components" / "kitchen_cooking_engine" / "www" / "cuisines"


# ---------------------------------------------------------------------------
# The model
# ---------------------------------------------------------------------------


def _ask_openai_compatible(prompt: str, timeout: int = 240, attempts: int = 3) -> str:
    """Ask any OpenAI-compatible endpoint directly (Groq, Gemini, xAI, ...).

    Used so a provider can be measured before it is wired into Home Assistant:
    the same prompts, the same yardstick, one base URL and one key file.
    """
    base = os.environ.get("KCE_SIM_BASE", "").rstrip("/")
    key_file = os.environ.get("KCE_SIM_KEY_FILE", "")
    model = os.environ.get("KCE_SIM_MODEL", "openai/gpt-oss-120b")
    if not base or not key_file:
        raise RuntimeError("KCE_SIM_BASE and KCE_SIM_KEY_FILE are needed for the direct provider")
    key = Path(key_file).read_text(encoding="utf-8").strip()
    body = json.dumps(
        {
            "model": model,
            "messages": [{"role": "user", "content": prompt}],
            "max_tokens": int(os.environ.get("KCE_SIM_MAX_TOKENS", "4096")),
            "temperature": float(os.environ.get("KCE_SIM_TEMPERATURE", "0.2")),
        }
    ).encode("utf-8")
    last = ""
    for attempt in range(attempts):
        request = urllib.request.Request(
            f"{base}/chat/completions",
            data=body,
            headers={
                "Authorization": f"Bearer {key}",
                "Content-Type": "application/json",
                "User-Agent": "curl/8.5.0",
            },
            method="POST",
        )
        try:
            with urllib.request.urlopen(request, timeout=timeout) as response:
                payload = json.loads(response.read().decode("utf-8"))
            message = (payload.get("choices") or [{}])[0].get("message", {})
            content = message.get("content") or ""
            if content.strip():
                return content
            last = f"empty content (finish_reason={payload.get('choices',[{}])[0].get('finish_reason')})"
        except Exception as error:  # 429/503/timeout
            last = str(error)
        time.sleep(min(2 ** attempt, 20) + random.uniform(0, 3))
    raise RuntimeError(f"provider gave no answer after {attempts} attempts: {last}")


def ask(prompt: str, language: str = "sv", timeout: int = 240, attempts: int = 3) -> str:
    """Send one prompt to the agent and return its plain speech."""
    if os.environ.get("KCE_SIM_PROVIDER", "ha") == "openai":
        return _ask_openai_compatible(prompt, timeout=timeout, attempts=attempts)
    token = os.environ.get(TOKEN_ENV, "")
    if not token:
        raise RuntimeError(f"{TOKEN_ENV} is not set")
    body = json.dumps(
        {"text": prompt, "agent_id": AGENT, "language": language}
    ).encode("utf-8")
    last = ""
    for attempt in range(attempts):
        request = urllib.request.Request(
            f"{HA}/api/conversation/process",
            data=body,
            headers={
                "Authorization": f"Bearer {token}",
                "Content-Type": "application/json",
                # Cloudflare's browser-integrity rule answers a bare urllib
                # user-agent with "error code: 1010"; a plain client string is
                # enough and the request is the owner's, not a browser's.
                "User-Agent": "curl/8.5.0",
                "Accept": "application/json",
            },
            method="POST",
        )
        try:
            with urllib.request.urlopen(request, timeout=timeout) as response:
                payload = json.loads(response.read().decode("utf-8"))
            speech = (
                payload.get("response", {})
                .get("speech", {})
                .get("plain", {})
                .get("speech", "")
            )
            if speech.strip():
                return speech
            last = json.dumps(payload)[:400]
        except Exception as error:  # transient: 429/503/timeout
            last = str(error)
        time.sleep(min(2 ** attempt, 20) + random.uniform(0, 3))
    raise RuntimeError(f"agent gave no answer after {attempts} attempts: {last}")


# ---------------------------------------------------------------------------
# The cuisine slice the panel sends
# ---------------------------------------------------------------------------


def cuisine_context(cuisine_id: str, language: str = "sv") -> Optional[List[Dict[str, Any]]]:
    path = CUISINES / f"{cuisine_id}.md"
    if not path.exists():
        return None
    text = path.read_text(encoding="utf-8")
    front = text.split("---", 2)[1] if text.startswith("---") else ""
    key = {"sv": "description_sv", "en": "description", "da": "description_da"}.get(
        language, "description_sv"
    )
    description = ""
    match = re.search(rf'^{key}:\s*"?([^\n]*?)"?\s*$', front, re.M)
    if match:
        description = match.group(1)
    signature = []
    for line in text.splitlines():
        if "grade: signature" not in line:
            continue
        name = re.search(rf'{key.split("_")[0] if key != "description" else "name"}_?[a-z]*:\s*"([^"]+)"', line)
        if name is None:
            name = re.search(r'name_sv:\s*"([^"]+)"', line) or re.search(r'name:\s*"([^"]+)"', line)
        if name:
            rating = re.search(r"rating:\s*(\d+)", line)
            signature.append(
                {"name": name.group(1), "grade": "signature", "rating": int(rating.group(1)) if rating else 0}
            )
        if len(signature) >= 8:
            break
    signature.sort(key=lambda row: -row["rating"])
    return [
        {
            "id": cuisine_id,
            "name": cuisine_id.title(),
            "description": description,
            "signatures": [{"name": row["name"], "grade": row["grade"]} for row in signature[:6]],
        }
    ]


# ---------------------------------------------------------------------------
# Prompt building, per arm
# ---------------------------------------------------------------------------


def _request(case: Dict[str, Any], matrix: Dict[str, Any]) -> Dict[str, Any]:
    return {
        "ingredients": case["ingredients"],
        "cooking_style": case.get("style") or matrix.get("style") or "comfort_food",
        "servings": case.get("servings", 4),
        "complexity": case.get("complexity", 3),
        "language": "sv",
        "measurement_system": "se",
        "primary": matrix["primary"],
        "secondaries": matrix["secondaries"],
        "cut": case.get("cut"),
        "compulsory_appliances": case.get("compulsory_appliances", []),
        "availability_mode": True,
        "cuisine": case.get("cuisine"),
    }


def build_suggestion_prompts(component: Path, matrix: Dict[str, Any], cases) -> Dict[str, str]:
    builder_module = sim.load_builder(component)
    info = sim.appliance_info_from_live(json.loads((REPO / "scripts" / "fixtures" / "appliances_live.json").read_text()), component)
    builder = builder_module.AIRecipeBuilder(hass=None)
    prompts: Dict[str, str] = {}
    for case in cases:
        request = _request(case, matrix)
        availability = {
            "appliances": [e for e in info["appliances"] if e["appliance_id"] in set([request["primary"], *request["secondaries"]])],
            "features": info["features"],
        }
        cut = sim.cut_context_from_catalogue(request["cut"]) if request["cut"] else None
        kwargs = sim._builder_args(builder_module, request, availability, cut, component)
        kwargs["cuisine_context"] = cuisine_context(request["cuisine"]) if request.get("cuisine") else None
        kwargs["cuisines"] = [request["cuisine"]] if request.get("cuisine") else None
        if "named_cuts" in builder._build_suggestion_prompt.__code__.co_varnames:
            kwargs["named_cuts"] = builder_module.catalogue_cuts(
                request["ingredients"], cut, request["language"]
            )
        # An older arm simply has fewer parameters; drop the ones it never knew.
        accepted = builder._build_suggestion_prompt.__code__.co_varnames
        kwargs = {key: value for key, value in kwargs.items() if key in accepted}
        prompts[case["id"]] = builder._build_suggestion_prompt(**kwargs)
    return prompts


def build_detail_prompts(component: Path, matrix: Dict[str, Any], cases, out: Path) -> Dict[str, str]:
    builder_module = sim.load_builder(component)
    info = sim.appliance_info_from_live(json.loads((REPO / "scripts" / "fixtures" / "appliances_live.json").read_text()), component)
    builder = builder_module.AIRecipeBuilder(hass=None)
    prompts: Dict[str, str] = {}
    for case in cases:
        request = _request(case, matrix)
        availability = {
            "appliances": [e for e in info["appliances"] if e["appliance_id"] in set([request["primary"], *request["secondaries"]])],
            "features": info["features"],
        }
        cut = sim.cut_context_from_catalogue(request["cut"]) if request["cut"] else None
        response = (out / case["id"] / "suggestion.response.txt").read_text(encoding="utf-8")
        suggestions = builder._parse_suggestions(response)
        if not suggestions:
            raise RuntimeError(f"{case['id']}: the suggestion answer held no recipes")
        # Deterministic pick: the entry that names the requested cut's own word,
        # otherwise the first one.  Nothing about taste.
        pick = 0
        wanted = [word.lower() for word in case.get("pick", [])]
        for index, suggestion in enumerate(suggestions):
            blob = f"{suggestion.name} {suggestion.description} {' '.join(suggestion.main_ingredients)}".lower()
            if any(word in blob for word in wanted):
                pick = index
                break
        suggestion = suggestions[pick]
        (out / case["id"] / "suggestion.chosen.json").write_text(
            json.dumps(
                {
                    "name": suggestion.name,
                    "description": suggestion.description,
                    "main_ingredients": suggestion.main_ingredients,
                    "cook_time_minutes": suggestion.cook_time_minutes,
                    "required_appliances": suggestion.required_appliances,
                },
                ensure_ascii=False,
                indent=2,
            ),
            encoding="utf-8",
        )
        kwargs = {
            "main_appliance_id": request["primary"],
            "cooking_style": request["cooking_style"],
            "complexity": request["complexity"],
            "user_ingredients": request["ingredients"],
            "servings": request["servings"],
            "language": request["language"],
            "measurement_system": request["measurement_system"],
            "cut_context": cut,
        }
        if "compulsory_appliance_ids" in builder._build_detail_prompt.__code__.co_varnames:
            kwargs["compulsory_appliance_ids"] = request.get("compulsory_appliances") or []
        if "named_cuts" in builder._build_detail_prompt.__code__.co_varnames:
            kwargs["named_cuts"] = builder_module.catalogue_cuts(
                request["ingredients"], cut, request["language"]
            )
        accepted = builder._build_detail_prompt.__code__.co_varnames
        kwargs = {key: value for key, value in kwargs.items() if key in accepted}
        prompts[case["id"]] = builder._build_detail_prompt(suggestion, availability, **kwargs)
    return prompts


def score_case(component: Path, case: Dict[str, Any], out: Path) -> Dict[str, Any]:
    args = SimpleNamespace(
        component=str(component),
        out=str(out),
        appliances=str(REPO / "scripts" / "fixtures" / "appliances_live.json"),
        request=_request(case, json.loads((out.parent.parent / "matrix.json").read_text())),
    )
    try:
        sim.stage_score(args)
        return json.loads((out / "report.json").read_text())
    except Exception as error:
        # An older arm's CookingPhase has no appliance_id, so today's scorer
        # cannot read its phases.  The culinary half of the yardstick still can:
        # keep the recipe as it was written, without the equipment findings.
        try:
            raw = json.loads((out / "detail.response.txt").read_text())
        except Exception:
            return {"error": str(error), "findings": [], "finding_count": 0}
        chosen = json.loads((out / "suggestion.chosen.json").read_text())
        report = {
            "name": raw.get("name") or chosen.get("name"),
            "cut": case.get("cut"),
            "method": raw.get("cooking_method") or raw.get("method"),
            "target_temp_c": raw.get("target_temp_c"),
            "declared_minutes": chosen.get("cook_time_minutes"),
            "phase_minutes": sum(int(p.get("duration_minutes") or 0) for p in raw.get("phases") or []),
            "phases": raw.get("phases") or [],
            "ingredients": raw.get("ingredients") or [],
            "instructions": raw.get("instructions") or [],
            "findings": [{"kind": "raw", "detail": f"scored from the raw answer: {error}"}],
            "finding_count": 0,
        }
        (out / "report.json").write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
        return report


# ---------------------------------------------------------------------------
# Runner
# ---------------------------------------------------------------------------


def write_prompts(out: Path, arm: str, stage: str, prompts: Dict[str, str]) -> None:
    for case_id, prompt in prompts.items():
        path = out / case_id / f"{stage}.prompt.txt"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(prompt, encoding="utf-8")


def run_matrix(arms: Dict[str, Path], matrix: Dict[str, Any], out: Path, cases, jobs: int) -> None:
    for arm, component in arms.items():
        print(f"[{arm}] building suggestion prompts from {component}", flush=True)
        prompts = build_suggestion_prompts(component, matrix, cases)
        write_prompts(out / arm, arm, "suggestion", prompts)

    for arm in arms:
        # A second pass re-uses what the agent already answered: the matrix is
        # measured, not re-rolled, unless a response file is removed.
        todo = {
            case["id"]: (out / arm / case["id"] / "suggestion.prompt.txt").read_text(encoding="utf-8")
            for case in cases
            if not (out / arm / case["id"] / "suggestion.response.txt").exists()
        }
        print(f"[{arm}] asking the agent for {len(todo)} suggestions", flush=True)
        with ThreadPoolExecutor(max_workers=jobs) as pool:
            futures = {pool.submit(ask, prompt): case_id for case_id, prompt in todo.items()}
            for future in futures:
                case_id = futures[future]
                try:
                    answer = future.result()
                except Exception as error:
                    print(f"  ! {case_id}: {error}", flush=True)
                    continue
                (out / arm / case_id / "suggestion.response.txt").write_text(answer, encoding="utf-8")
                print(f"  + {case_id} ({len(answer)} chars)", flush=True)

    for arm, component in arms.items():
        print(f"[{arm}] building detail prompts", flush=True)
        usable = [case for case in cases if (out / arm / case["id"] / "suggestion.response.txt").exists()]
        prompts = build_detail_prompts(component, matrix, usable, out / arm)
        write_prompts(out / arm, arm, "detail", prompts)

    for arm in arms:
        todo = {
            case["id"]: (out / arm / case["id"] / "detail.prompt.txt").read_text(encoding="utf-8")
            for case in cases
            if (out / arm / case["id"] / "detail.prompt.txt").exists()
        }
        print(f"[{arm}] asking the agent for {len(todo)} details", flush=True)
        with ThreadPoolExecutor(max_workers=jobs) as pool:
            futures = {pool.submit(ask, prompt): case_id for case_id, prompt in todo.items()}
            for future in futures:
                case_id = futures[future]
                try:
                    answer = future.result()
                except Exception as error:
                    print(f"  ! {case_id}: {error}", flush=True)
                    continue
                (out / arm / case_id / "detail.response.txt").write_text(answer, encoding="utf-8")
                print(f"  + {case_id} ({len(answer)} chars)", flush=True)

    for arm, component in arms.items():
        print(f"[{arm}] scoring", flush=True)
        for case in cases:
            case_dir = out / arm / case["id"]
            if not (case_dir / "detail.response.txt").exists():
                continue
            report = score_case(component, case, case_dir)
            print(f"  {case['id']}: {report.get('finding_count', 'error')} findings", flush=True)


def summarise(out: Path, arms, cases) -> Path:
    rows = []
    for arm in arms:
        for case in cases:
            report_path = out / arm / case["id"] / "report.json"
            if not report_path.exists():
                continue
            report = json.loads(report_path.read_text())
            rows.append(
                {
                    "arm": arm,
                    "case": case["id"],
                    "cuisine": case.get("cuisine"),
                    "cut": case.get("cut"),
                    "name": report.get("name"),
                    "method": report.get("method"),
                    "target_temp_c": report.get("target_temp_c"),
                    "declared_minutes": report.get("declared_minutes"),
                    "phase_minutes": report.get("phase_minutes"),
                    "phases": [
                        f"{p['appliance_id']}/{p['mode']}@{p['temperature_c']}C/{p['duration_minutes']}min"
                        for p in report.get("phases", [])
                    ],
                    "ingredients": report.get("ingredients", []),
                    "step_count": len(report.get("instructions", [])),
                    "findings": [f"{f['kind']}: {f['detail']}" for f in report.get("findings", [])],
                    "finding_count": report.get("finding_count", 0),
                    "instructions": report.get("instructions", []),
                }
            )
    path = out / "summary.json"
    path.write_text(json.dumps(rows, ensure_ascii=False, indent=2), encoding="utf-8")
    totals: Dict[str, Dict[str, Any]] = {}
    for row in rows:
        bucket = totals.setdefault(row["arm"], {"runs": 0, "findings": 0, "steps": 0})
        bucket["runs"] += 1
        bucket["findings"] += row["finding_count"]
        bucket["steps"] += row["step_count"]
    print(json.dumps(totals, indent=2))
    return path


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--matrix", required=True)
    parser.add_argument("--arms", required=True, help="name=path,name=path")
    parser.add_argument("--out", required=True)
    parser.add_argument("--jobs", type=int, default=4)
    parser.add_argument("--limit", type=int, default=0)
    parser.add_argument("--cases", default="", help="comma separated case ids")
    parser.add_argument("--summary-only", action="store_true")
    args = parser.parse_args()

    matrix = json.loads(Path(args.matrix).read_text(encoding="utf-8"))
    cases = matrix["cases"]
    if args.cases:
        wanted = {part.strip() for part in args.cases.split(",")}
        cases = [case for case in cases if case["id"] in wanted]
    if args.limit:
        cases = cases[: args.limit]
    arms = {}
    for part in args.arms.split(","):
        name, _, path = part.partition("=")
        arms[name.strip()] = Path(path or REPO / "custom_components" / "kitchen_cooking_engine").resolve()
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    (out / "matrix.json").write_text(json.dumps(matrix, ensure_ascii=False, indent=2), encoding="utf-8")
    (out / "cases.json").write_text(json.dumps(cases, ensure_ascii=False, indent=2), encoding="utf-8")
    if not args.summary_only:
        run_matrix(arms, matrix, out, cases, args.jobs)
    summarise(out, list(arms), cases)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
