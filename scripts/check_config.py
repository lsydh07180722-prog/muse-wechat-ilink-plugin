#!/usr/bin/env python3
"""Validate a muse-wechat-ilink config file. Offline; prints no secrets."""
import json
import sys

SECRET_KEYS = {"token", "session", "password", "api_key", "secret", "credential"}


def check(cfg):
    errors = []
    if not isinstance(cfg, dict):
        return ["config must be a JSON object"]
    for key in cfg:
        if any(s in key.lower() for s in SECRET_KEYS):
            errors.append(f"remove secret-like key from config: {key}")
    if not isinstance(cfg.get("data_dir"), str) or not cfg["data_dir"]:
        errors.append("data_dir must be a non-empty string")
    poll = cfg.get("poll_interval_seconds", 5)
    if not isinstance(poll, (int, float)) or not 1 <= poll <= 60:
        errors.append("poll_interval_seconds must be between 1 and 60")
    window = cfg.get("owner_binding_window_seconds", 600)
    if not isinstance(window, (int, float)) or not 60 <= window <= 1800:
        errors.append("owner_binding_window_seconds must be between 60 and 1800")
    if cfg.get("allowlist_only") is not True:
        errors.append("allowlist_only must be true (owner allowlist is mandatory)")
    return errors


def main(argv):
    if len(argv) != 2:
        print("usage: check_config.py <config.json>", file=sys.stderr)
        return 2
    with open(argv[1], encoding="utf-8") as fh:
        cfg = json.load(fh)
    errors = check(cfg)
    if errors:
        for err in errors:
            print(f"ERROR: {err}")
        return 1
    print("config OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
