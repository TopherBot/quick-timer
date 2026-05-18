#!/usr/bin/env python3
"""quick_timer – a tiny CLI timer.

Features:
- start / stop / status / reset commands
- persists state in ~/.quick-timer.json
- zero third‑party dependencies
"""

import argparse
import json
import os
import sys
import time
from datetime import datetime, timedelta

STATE_PATH = os.path.expanduser("~/.quick-timer.json")

def load_state():
    if not os.path.exists(STATE_PATH):
        return {"running": False, "start_ts": None, "elapsed": 0.0}
    try:
        with open(STATE_PATH, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        # Corrupt file – start fresh
        return {"running": False, "start_ts": None, "elapsed": 0.0}

def save_state(state):
    with open(STATE_PATH, "w", encoding="utf-8") as f:
        json.dump(state, f, indent=2)

def now_ts():
    return time.time()

def format_delta(seconds: float) -> str:
    return str(timedelta(seconds=round(seconds)))

def cmd_start(args):
    state = load_state()
    if state["running"]:
        print("Timer already running since", datetime.fromtimestamp(state["start_ts"]).isoformat())
        return
    state["running"] = True
    state["start_ts"] = now_ts()
    save_state(state)
    print("Timer started.")

def cmd_stop(args):
    state = load_state()
    if not state["running"]:
        print("No timer is running.")
        return
    elapsed_now = now_ts() - state["start_ts"]
    total = state["elapsed"] + elapsed_now
    state["running"] = False
    state["start_ts"] = None
    state["elapsed"] = total
    save_state(state)
    print(f"Timer stopped. Total elapsed: {format_delta(total)}")

def cmd_status(args):
    state = load_state()
    if state["running"]:
        elapsed_now = now_ts() - state["start_ts"]
        total = state["elapsed"] + elapsed_now
        print(f"Timer is RUNNING. Elapsed: {format_delta(total)}")
    else:
        total = state["elapsed"]
        print(f"Timer is STOPPED. Last total: {format_delta(total)}")

def cmd_reset(args):
    state = {"running": False, "start_ts": None, "elapsed": 0.0}
    save_state(state)
    print("Timer reset to zero.")

def build_parser():
    p = argparse.ArgumentParser(prog="qt", description="tiny persistent CLI timer")
    sub = p.add_subparsers(dest="command", required=True)

    sp_start = sub.add_parser("start", help="Start or resume the timer")
    sp_start.set_defaults(func=cmd_start)

    sp_stop = sub.add_parser("stop", help="Stop the timer and report elapsed")
    sp_stop.set_defaults(func=cmd_stop)

    sp_status = sub.add_parser("status", help="Show current timer state")
    sp_status.set_defaults(func=cmd_status)

    sp_reset = sub.add_parser("reset", help="Clear timer data")
    sp_reset.set_defaults(func=cmd_reset)

    return p

def main(argv=None):
    parser = build_parser()
    args = parser.parse_args(argv)
    args.func(args)

if __name__ == "__main__":
    main()
