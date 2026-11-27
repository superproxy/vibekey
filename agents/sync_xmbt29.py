# -*- coding: utf-8 -*-
"""Sync 快意编程v1.axonkey-xmBt29.json to connected xmBt29 instance via axonkey-cli."""
from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

CLI = Path.home() / "AppData/Local/Axonkey/axonkey-cli.exe"
INST = "18ebc19fff90fc44-0"
ROOT = Path(__file__).resolve().parents[1]
SCHEME = ROOT / "04-应用方案" / "AxonKey" / "快意编程v1.axonkey-xmBt29.json"

BUTTON_MAP = {
    "power": "cmiotA15.power",
    "voice": "cmiotA15.voice",
    "up": "cmiotA15.up",
    "left": "cmiotA15.left",
    "confirm": "cmiotA15.confirm",
    "right": "cmiotA15.right",
    "down": "cmiotA15.down",
    "back": "cmiotA15.back",
    "volumeUp": "cmiotA15.volumeUp",
    "home": "cmiotA15.home",
    "volumeDown": "cmiotA15.volumeDown",
    "menu": "cmiotA15.menu",
    "mute": "cmiotA15.mute",
    "settings": "cmiotA15.settings",
    "channelUp": "cmiotA15.channelUp",
    "channelDown": "cmiotA15.channelDown",
    "m": "cmiotA15.m",
    "digit0": "xmBt29.digit0",
    "digit1": "xmBt29.digit1",
    "digit2": "xmBt29.digit2",
    "digit3": "xmBt29.digit3",
    "digit4": "xmBt29.digit4",
    "digit5": "xmBt29.digit5",
    "digit6": "xmBt29.digit6",
    "digit7": "xmBt29.digit7",
    "digit8": "xmBt29.digit8",
    "digit9": "xmBt29.digit9",
    "delete": "xmBt29.delete",
}


def axon(args: list[str]) -> dict:
    cmd = [str(CLI), *args]
    p = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    out = (p.stdout or "") + (p.stderr or "")
    if p.returncode != 0:
        raise RuntimeError(f"FAIL({p.returncode}): {' '.join(args)}\n{out}")
    # find last JSON object
    text = p.stdout.strip()
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        start = text.find("{")
        end = text.rfind("}")
        if start >= 0 and end > start:
            return json.loads(text[start : end + 1])
        raise RuntimeError(f"no json: {text}")


def seq_json(actions: list | None) -> str:
    if not actions:
        return "[]"
    cleaned = []
    for a in actions:
        item = {"enabled": bool(a.get("enabled", True)), "type": a["type"]}
        if a.get("id"):
            item["id"] = a["id"]
        if a["type"] == "key":
            item["key"] = a["key"]
        elif a["type"] == "shortcut":
            item["keys"] = list(a["keys"])
        elif a["type"] == "wheel":
            item["direction"] = a["direction"]
        cleaned.append(item)
    return json.dumps(cleaned, ensure_ascii=False, separators=(",", ":"))


def main() -> int:
    if not CLI.exists():
        print("axonkey-cli missing", CLI, file=sys.stderr)
        return 1
    scheme = json.loads(SCHEME.read_text(encoding="utf-8"))

    plist = axon(["profile", "list", "--instance", INST])
    existing = {p["name"]: p["id"] for p in plist["result"]["profiles"]}
    id_map: dict[str, str] = {}

    for prof in scheme["profiles"]:
        name = prof["name"]
        if name in existing:
            pid = existing[name]
            print(f"reuse {name} = {pid}")
        else:
            created = axon(["profile", "create", "--instance", INST, "--name", name])
            result = created.get("result", {})
            pid = (
                (result.get("profile") or {}).get("id")
                or result.get("id")
                or result.get("profileId")
            )
            if not pid:
                raise RuntimeError(f"create failed {name}: {created}")
            id_map[name] = pid
            existing[name] = pid
            print(f"created {name} = {pid}")
        id_map[name] = existing[name]

        for app_id in prof.get("applicationIds") or []:
            try:
                axon(
                    [
                        "profile",
                        "application-set",
                        "--instance",
                        INST,
                        "--application",
                        app_id,
                        "--profile",
                        name,
                    ]
                )
                print(f"  bind {app_id}")
            except Exception as e:
                print(f"  bind WARN {app_id}: {e}")

        keys = prof.get("keys") or {}
        for short, slot in keys.items():
            if short not in BUTTON_MAP:
                print(f"  skip unknown {short}")
                continue
            btn = BUTTON_MAP[short]
            for trigger in ("click", "doubleClick", "longPress"):
                seq = seq_json(slot.get(trigger) or [])
                axon(
                    [
                        "mapping",
                        "set",
                        "--instance",
                        INST,
                        "--profile",
                        name,
                        "--button",
                        btn,
                        "--trigger",
                        trigger,
                        "--sequence",
                        seq,
                    ]
                )
        print(f"  mappings ok {name}")

    for prof in scheme["profiles"]:
        pid = id_map[prof["name"]]
        prof["id"] = f"xmBt29:{pid}"
        prof["deviceId"] = "xmBt29"

    global_name = "快意编程v1-全局"
    scheme["activeProfileIds"] = {"xmBt29": f"xmBt29:{id_map[global_name]}"}
    scheme["applicationProfileSwitching"] = {"xmBt29": True}
    SCHEME.write_text(json.dumps(scheme, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    axon(["profile", "activate", "--instance", INST, "--profile", global_name])
    try:
        axon(["profile", "application-toggle", "--instance", INST, "--on"])
    except Exception as e:
        print("toggle WARN", e)

    # verify cursor confirm longPress + digit0
    for check_name in (global_name, "快意编程v1-Cursor"):
        m = axon(
            [
                "mapping",
                "list",
                "--instance",
                INST,
                "--profile",
                check_name,
                "--json",
            ]
        )
        interesting = [
            x
            for x in m["result"]["mappings"]
            if x["button"]
            in (
                "cmiotA15.confirm",
                "cmiotA15.home",
                "cmiotA15.voice",
                "xmBt29.digit0",
                "xmBt29.delete",
            )
            and x.get("actions")
        ]
        print(f"verify {check_name}:")
        for x in interesting:
            print(" ", x["button"], x["trigger"], x["actions"])

    print("DONE", id_map)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
