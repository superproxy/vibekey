# -*- coding: utf-8 -*-
"""Generate 快意编程v1.axonkey-xmBt29.json from arn9 scheme."""
from __future__ import annotations

import json
from copy import deepcopy
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "04-应用方案" / "AxonKey" / "快意编程v1.axonkey-arn9.json"
DST = ROOT / "04-应用方案" / "AxonKey" / "快意编程v1.axonkey-xmBt29.json"

EMPTY = {"click": [], "doubleClick": [], "longPress": []}


def empty_slot():
    return deepcopy(EMPTY)


def digit_keys():
    out = {}
    for n in range(10):
        out[f"digit{n}"] = {
            "click": [
                {
                    "id": f"digit{n}-click-key",
                    "enabled": True,
                    "type": "key",
                    "key": str(n),
                }
            ],
            "doubleClick": [],
            "longPress": [],
        }
    out["delete"] = {
        "click": [
            {
                "id": "delete-click-backspace",
                "enabled": True,
                "type": "key",
                "key": "Backspace",
            }
        ],
        "doubleClick": [],
        "longPress": [],
    }
    for extra in ("mute", "settings", "channelUp", "channelDown", "m"):
        out[extra] = empty_slot()
    return out


def transform_profile(profile: dict) -> dict:
    p = deepcopy(profile)
    old_id = p.get("id", "")
    uuid = old_id.split(":", 1)[-1] if ":" in old_id else old_id
    p["id"] = f"xmBt29:{uuid}"
    p["deviceId"] = "xmBt29"
    keys = p.setdefault("keys", {})
    # keep existing common keys; add digit pad + extras
    for k, v in digit_keys().items():
        keys[k] = v
    return p


def main():
    data = json.loads(SRC.read_text(encoding="utf-8"))
    out = {
        "format": "axonkey-xmBt29",
        "version": data.get("version", 2),
        "generatedAt": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.000Z"),
        "appVersion": data.get("appVersion", "1.9.6"),
        "title": data.get("title", "快意编程v1"),
        "activeProfileIds": {
            "xmBt29": "xmBt29:pending-global"
        },
        "applicationProfileSwitching": {
            "xmBt29": True
        },
        "profiles": [transform_profile(p) for p in data.get("profiles", [])],
        "savedBehaviors": [],
        "settings": data.get(
            "settings",
            {"enabled": True, "mouseEnabled": True, "showRemoteKeyGrid": True},
        ),
        "device": "xmBt29",
        "alias": ["chinamobile", "移动高清", "XM-BT-29", "RC-313"],
        "voice": {
            "status": "win-h-toggle",
            "note": "与 arn9 应用层一致：voice.click = Win+H；本机亦支持 cmiot-a15 BLE 语音（未接入应用层）",
        },
        "extraButtons": {
            "digit0-9": "type 0-9",
            "delete": "Backspace",
            "mute/settings/channelUp/channelDown/m": "preserve",
        },
        "cliButtonIds": {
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
        },
    }
    DST.write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"wrote {DST} profiles={len(out['profiles'])}")


if __name__ == "__main__":
    main()
