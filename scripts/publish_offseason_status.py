#!/usr/bin/env python3
"""Publish an explicit, current WNBA off-season prediction feed."""

from __future__ import annotations

import datetime as dt
import json
from pathlib import Path

OUTPUT_PATH = Path(__file__).resolve().parents[1] / "frontend" / "public" / "data" / "predictions.json"


def publish_offseason_status(output_path: Path = OUTPUT_PATH) -> dict:
    payload = {
        "schema_version": 1,
        "generated_at": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z"),
        "league_key": "wnba",
        "status": "off_season",
        "games": [],
    }
    output_path.parent.mkdir(parents=True, exist_ok=True)
    temporary = output_path.with_suffix(output_path.suffix + ".tmp")
    temporary.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    temporary.replace(output_path)
    return payload


if __name__ == "__main__":
    payload = publish_offseason_status()
    print(f"[WNBA] Published {payload['status']} feed at {payload['generated_at']}")
