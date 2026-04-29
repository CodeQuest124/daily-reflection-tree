#!/usr/bin/env python3
"""
Daily Reflection Tree — CLI Agent
Walks reflection-tree.json node by node.
Zero external dependencies. Python 3.6+

Usage:
  python3 agent.py
  python3 agent.py --tree path/to/reflection-tree.json
  python3 agent.py --transcript
  python3 agent.py --no-typewriter
"""

import json
import sys
import os
import time
import argparse
import datetime
import signal


# ─────────────────────────────────────────────────────────────
# ANSI COLORS
# ─────────────────────────────────────────────────────────────

def supports_ansi():
    return hasattr(sys.stdout, "isatty") and sys.stdout.isatty()

USE_ANSI = supports_ansi()

def col(text, code):
    if USE_ANSI:
        return f"\033[{code}m{text}\033[0m"
    return text

def dim(t):    return col(t, "2")
def bold(t):   return col(t, "1")
def green(t):  return col(t, "32")
def cyan(t):   return col(t, "36")
def yellow(t): return col(t, "33")
def grey(t):   return col(t, "90")
def italic(t): return col(t, "3")


# ─────────────────────────────────────────────────────────────
# TYPEWRITER PRINT
# ─────────────────────────────────────────────────────────────

TYPEWRITER = True  # overridden by --no-typewriter

def tprint(text, speed=0.018, newline=True):
    """Print text character by character unless --no-typewriter."""
    if not TYPEWRITER or not USE_ANSI:
        if newline:
            print(text)
        else:
            print(text, end="", flush=True)
        return
    for ch in text:
        print(ch, end="", flush=True)
        time.sleep(speed)
    if newline:
        print()


def section_print(text):
    """Print a block of text with paragraph-level typewriter pacing."""
    paragraphs = text.strip().split("\n\n")
    for i, para in enumerate(paragraphs):
        # Print each paragraph slightly faster
        if TYPEWRITER and USE_ANSI:
            for ch in para:
                print(ch, end="", flush=True)
                time.sleep(0.012)
            print()
        else:
            print(para)
        if i < len(paragraphs) - 1:
            print()
            if TYPEWRITER and USE_ANSI:
                time.sleep(0.3)


# ─────────────────────────────────────────────────────────────
# TREE LOADER
# ─────────────────────────────────────────────────────────────

def load_tree(path):
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)
    nodes = {}
    for node in data["nodes"]:
        nodes[node["id"]] = node
    return nodes


# ─────────────────────────────────────────────────────────────
# STATE
# ─────────────────────────────────────────────────────────────

class SessionState:
    def __init__(self):
        self.answers  = {}   # node_id -> value string
        self.labels   = {}   # node_id -> label string
        self.signals  = {}   # "axis1:internal" -> count int
        self.path     = []   # ordered list of node_ids visited
        self.transcript_lines = []

    def record_answer(self, node_id, value, label, signal_tag=None):
        self.answers[node_id] = value
        self.labels[node_id]  = label
        if signal_tag:
            self.signals[signal_tag] = self.signals.get(signal_tag, 0) + 1

    def record_node_signal(self, signal_tag):
        if signal_tag:
            self.signals[signal_tag] = self.signals.get(signal_tag, 0) + 1

    def dominant(self, axis, pole_a, pole_b):
        """Return whichever pole has >= count. Ties go to pole_a."""
        a = self.signals.get(f"{axis}:{pole_a}", 0)
        b = self.signals.get(f"{axis}:{pole_b}", 0)
        return pole_a if a >= b else pole_b

    def log(self, line):
        self.transcript_lines.append(line)


# ─────────────────────────────────────────────────────────────
# INTERPOLATION
# ─────────────────────────────────────────────────────────────

def interpolate(text, state):
    """Replace {NODE_ID.answer} and {NODE_ID.label} with recorded values."""
    import re
    def replacer(m):
        node_id = m.group(1)
        field   = m.group(2)
        if field == "answer":
            return state.answers.get(node_id, f"[{node_id}.answer]")
        elif field == "label":
            return state.labels.get(node_id, f"[{node_id}.label]")
        return m.group(0)
    return re.sub(r"\{([A-Z0-9_]+)\.(answer|label)\}", replacer, text)


# ─────────────────────────────────────────────────────────────
# CONDITION EVALUATOR
# ─────────────────────────────────────────────────────────────

def evaluate_condition(condition, state):
    """
    Supported syntax:
      answer=X|Y
      signal_count=axis1:internal>=2
      axis1.dominant=internal
      A AND B
    """
    condition = condition.strip()

    # Logical AND
    if " AND " in condition:
        parts = condition.split(" AND ")
        return all(evaluate_condition(p.strip(), state) for p in parts)

    # axis1.dominant=internal
    if ".dominant=" in condition:
        axis_part, pole = condition.split("=", 1)
        axis = axis_part.split(".")[0]  # e.g. "axis1"
        pole_map = {
            "axis1": ("internal", "external"),
            "axis2": ("contribution", "entitlement"),
            "axis3": ("other", "self"),
        }
        if axis not in pole_map:
            return False
        pa, pb = pole_map[axis]
        dominant = state.dominant(axis, pa, pb)
        return dominant == pole.strip()

    # signal_count=axis1:internal>=2
    if condition.startswith("signal_count="):
        rest = condition[len("signal_count="):]
        for op in [">=", "<=", "==", ">", "<"]:
            if op in rest:
                tag, val = rest.split(op, 1)
                count = state.signals.get(tag.strip(), 0)
                val = int(val.strip())
                if op == ">=": return count >= val
                if op == "<=": return count <= val
                if op == "==": return count == val
                if op == ">":  return count > val
                if op == "<":  return count < val

    # answer=X|Y  (matches last answer in ANY node; not currently used
    #  — kept for future extensibility)
    if condition.startswith("answer="):
        allowed = condition[len("answer="):].split("|")
        # Check all recorded answers
        for v in state.answers.values():
            if v in allowed:
                return True
        return False

    return False


# ─────────────────────────────────────────────────────────────
# NODE RENDERERS
# ─────────────────────────────────────────────────────────────

def render_start(node, state):
    print()
    print(bold(cyan("  ┌─────────────────────────────────────────┐")))
    print(bold(cyan("  │     Daily Reflection Tree               │")))
    print(bold(cyan("  └─────────────────────────────────────────┘")))
    print()
    section_print(node["text"])
    state.log(f"\n## Session Start\n\n{node['text']}")
    print()
    if TYPEWRITER and USE_ANSI:
        time.sleep(0.8)


def render_bridge(node, state):
    print()
    text = interpolate(node["text"], state)
    tprint(grey("  ─── ") + italic(text) + grey(" ───"))
    state.log(f"\n*{text}*")
    print()
    if TYPEWRITER and USE_ANSI:
        time.sleep(0.5)


def render_reflection(node, state):
    text = interpolate(node["text"], state)
    print()
    print(dim("  ╔══════════════════════════════════════════╗"))
    print(dim("  ║") + bold("  Reflection") + dim("                              ║"))
    print(dim("  ╚══════════════════════════════════════════╝"))
    print()
    section_print(text)
    state.log(f"\n### Reflection\n\n{text}")
    print()
    try:
        input(dim("  [ Press Enter to continue ] "))
    except EOFError:
        pass


def render_question(node, state):
    text = interpolate(node["text"], state)
    print()
    tprint(bold("  ▸ ") + bold(text))
    print()
    for i, opt in enumerate(node["options"], 1):
        print(f"    {bold(str(i))}.  {opt['label']}")
    print()
    state.log(f"\n### Question: {text}")
    for i, opt in enumerate(node["options"], 1):
        state.log(f"  {i}. {opt['label']}")

    while True:
        try:
            raw = input(dim(f"  Your choice (1–{len(node['options'])}): ")).strip()
        except EOFError:
            raw = "1"
        if raw.isdigit():
            idx = int(raw) - 1
            if 0 <= idx < len(node["options"]):
                chosen = node["options"][idx]
                print()
                tprint(green("  ✓  ") + dim(chosen["label"]))
                state.record_answer(node["id"], chosen["value"], chosen["label"],
                                    chosen.get("signal"))
                state.log(f"\n**Answer:** {chosen['label']} `[{chosen['value']}]`")
                if TYPEWRITER and USE_ANSI:
                    time.sleep(0.3)
                return
        print(yellow(f"  Please enter a number from 1 to {len(node['options'])}."))


def render_summary(node, state):
    text = interpolate(node["text"], state)
    print()
    print(bold(cyan("  ╔══════════════════════════════════════════╗")))
    print(bold(cyan("  ║") + "  Your Reflection Summary" + bold(cyan("                ║"))))
    print(bold(cyan("  ╚══════════════════════════════════════════╝")))
    print()
    section_print(text)
    state.log(f"\n### Summary\n\n{text}")
    print()
    # Show signal breakdown
    print(dim("  Signals recorded:"))
    axes = [
        ("axis1", "internal", "external", "Agency"),
        ("axis2", "contribution", "entitlement", "Orientation"),
        ("axis3", "other", "self", "Radius"),
    ]
    for axis, pa, pb, label in axes:
        a = state.signals.get(f"{axis}:{pa}", 0)
        b = state.signals.get(f"{axis}:{pb}", 0)
        dom = pa if a >= b else pb
        bar_a = "█" * a
        bar_b = "█" * b
        print(f"    {label:12s}  {pa[:4]:4s} {green(bar_a) if dom==pa else dim(bar_a)}  |  {pb[:4]:4s} {green(bar_b) if dom==pb else dim(bar_b)}")
    print()
    state.log(f"\n**Signal counts:** {json.dumps(state.signals, indent=2)}")
    try:
        input(dim("  [ Press Enter to close ] "))
    except EOFError:
        pass


def render_end(node, state):
    print()
    text = interpolate(node["text"], state)
    tprint(dim("  ─────────────────────────────────────────"))
    tprint(italic(text))
    tprint(dim("  ─────────────────────────────────────────"))
    print()
    state.log(f"\n---\n\n*{text}*")


# ─────────────────────────────────────────────────────────────
# DECISION ROUTER
# ─────────────────────────────────────────────────────────────

def route_decision(node, state):
    for opt in node["options"]:
        if evaluate_condition(opt["condition"], state):
            return opt["target"]
    # Fallback: last option
    return node["options"][-1]["target"]


# ─────────────────────────────────────────────────────────────
# MAIN WALK
# ─────────────────────────────────────────────────────────────

def walk_tree(nodes, start_id, state):
    current_id = start_id

    while current_id is not None:
        node = nodes.get(current_id)
        if node is None:
            print(f"\n[ERROR] Node '{current_id}' not found in tree. Stopping.", file=sys.stderr)
            sys.exit(1)

        state.path.append(current_id)
        ntype = node.get("type", "question")

        # Optional node-level signal (for start/bridge/end nodes)
        if node.get("signal"):
            state.record_node_signal(node["signal"])

        if ntype == "start":
            render_start(node, state)
            current_id = node.get("target")

        elif ntype == "bridge":
            render_bridge(node, state)
            current_id = node.get("target")

        elif ntype == "question":
            render_question(node, state)
            # After answering, determine next node via first option's target
            # (options contain signal; routing uses the question's own "target")
            current_id = node.get("target")

        elif ntype == "decision":
            current_id = route_decision(node, state)

        elif ntype == "reflection":
            render_reflection(node, state)
            current_id = node.get("target")

        elif ntype == "summary":
            render_summary(node, state)
            current_id = node.get("target")

        elif ntype == "end":
            render_end(node, state)
            current_id = None

        else:
            print(f"[WARN] Unknown node type '{ntype}', skipping.", file=sys.stderr)
            current_id = node.get("target")


# ─────────────────────────────────────────────────────────────
# TRANSCRIPT EXPORT
# ─────────────────────────────────────────────────────────────

def export_transcript(state, tree_path):
    os.makedirs("transcripts", exist_ok=True)
    ts = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"transcripts/session_{ts}.md"

    dom1 = state.dominant("axis1", "internal", "external")
    dom2 = state.dominant("axis2", "contribution", "entitlement")
    dom3 = state.dominant("axis3", "other", "self")

    header = f"""# Daily Reflection Tree — Session Transcript
**Date:** {datetime.datetime.now().strftime("%Y-%m-%d %H:%M")}
**Tree:** {tree_path}

## Axis Summary
| Axis | Dominant Pole |
|------|--------------|
| Agency (Axis 1) | {dom1} |
| Orientation (Axis 2) | {dom2} |
| Radius (Axis 3) | {dom3} |

## Path Taken
`{'` → `'.join(state.path)}`

---
"""
    with open(filename, "w", encoding="utf-8") as f:
        f.write(header)
        f.write("\n".join(state.transcript_lines))

    print(f"\n{green('  Transcript saved:')} {filename}")
    return filename


# ─────────────────────────────────────────────────────────────
# GRACEFUL CTRL+C
# ─────────────────────────────────────────────────────────────

def _handle_sigint(sig, frame):
    print(f"\n\n{dim('  Reflection paused. Come back when you can.')}\n")
    sys.exit(0)

signal.signal(signal.SIGINT, _handle_sigint)


# ─────────────────────────────────────────────────────────────
# CLI ENTRY POINT
# ─────────────────────────────────────────────────────────────

def main():
    global TYPEWRITER, USE_ANSI

    parser = argparse.ArgumentParser(
        description="Daily Reflection Tree — CLI agent"
    )
    parser.add_argument(
        "--tree",
        default=os.path.join(os.path.dirname(__file__), "..", "tree", "reflection-tree.json"),
        help="Path to reflection-tree.json (default: ../tree/reflection-tree.json)"
    )
    parser.add_argument(
        "--transcript",
        action="store_true",
        help="Save session transcript to /transcripts/"
    )
    parser.add_argument(
        "--no-typewriter",
        dest="no_typewriter",
        action="store_true",
        help="Disable character-by-character printing"
    )
    args = parser.parse_args()

    if args.no_typewriter:
        TYPEWRITER = False

    # Load tree
    tree_path = args.tree
    if not os.path.exists(tree_path):
        # Try relative to script location
        alt = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tree", "reflection-tree.json")
        if os.path.exists(alt):
            tree_path = alt
        else:
            print(f"[ERROR] Tree file not found: {tree_path}", file=sys.stderr)
            sys.exit(1)

    nodes = load_tree(tree_path)

    # Validate tree integrity (anti-hallucination check at runtime)
    all_ids = set(nodes.keys())
    for node in nodes.values():
        t = node.get("target")
        if t and t not in all_ids:
            print(f"[ERROR] Node '{node['id']}' references missing target '{t}'", file=sys.stderr)
            sys.exit(1)
        for opt in node.get("options", []):
            tgt = opt.get("target")
            if tgt and tgt not in all_ids:
                print(f"[ERROR] Node '{node['id']}' option references missing target '{tgt}'", file=sys.stderr)
                sys.exit(1)

    state = SessionState()
    walk_tree(nodes, "START", state)

    if args.transcript:
        export_transcript(state, tree_path)


if __name__ == "__main__":
    main()
