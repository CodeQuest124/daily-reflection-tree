# The Daily Reflection Tree

A deterministic end-of-day reflection tool for employees. No LLM calls. No free text. Same answers always produce the same path.

---

## Project Structure

```
/tree/
  reflection-tree.json       ← The complete decision tree (31 nodes)
  tree-diagram.md            ← Mermaid diagram of all branches

/agent/
  agent.py                   ← Runnable Python CLI agent

/transcripts/
  persona-1-victor-transcript.md   ← Full session: internal+contribution+other
  persona-2-victim-transcript.md   ← Full session: external+entitlement+self

write-up.md                  ← Design rationale (2 pages)
README.md                    ← This file
```

---

## How to Run the Agent

**Requirements:** Python 3.6+. No pip installs. No external dependencies.

```bash
# Basic run (from the agent/ directory)
python3 agent.py

# Specify a custom tree path
python3 agent.py --tree ../tree/reflection-tree.json

# Save a transcript of the session
python3 agent.py --transcript

# Disable typewriter animation
python3 agent.py --no-typewriter

# Pipe inputs for testing (non-interactive)
echo "1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1" | python3 agent.py --no-typewriter
```

---

## How to Read the Tree

`reflection-tree.json` is a flat array of nodes under the `"nodes"` key. Each node has:

| Field | Meaning |
|-------|---------|
| `id` | Unique string identifier |
| `parentId` | Visual parent (not used for routing) |
| `type` | `start`, `question`, `decision`, `reflection`, `bridge`, `summary`, `end` |
| `text` | What the employee sees. Supports `{NODE_ID.answer}` and `{NODE_ID.label}` interpolation. |
| `options` | For questions: array of `{label, value, signal}`. For decisions: array of `{condition, target}`. |
| `target` | Next node ID for non-branching nodes. |
| `signal` | Optional signal tag on the node itself (used on start/end nodes). |

### Node types at a glance

- **start / bridge / end** — Auto-advance. Employee reads, no input required.
- **question** — Employee picks from 3–5 options. Each option has a `signal` that accumulates in state.
- **decision** — Invisible. Evaluates conditions and routes silently.
- **reflection** — Employee reads a reframe, presses Enter.
- **summary** — End-of-session synthesis. References path via interpolation.

### Signal system

As the employee answers, signals tally up:

```
axis1:internal    axis1:external
axis2:contribution    axis2:entitlement
axis3:other    axis3:self
```

Decision nodes check which pole has more signal. Ties go to the first pole listed.

### Condition syntax (decision nodes)

```
axis1.dominant=internal          ← majority signal check
axis2.dominant=contribution
axis3.dominant=other
A AND B                          ← logical AND
```

---

## The Three Axes

The tool walks through three psychological axes in sequence:

| Axis | Poles | Psychology |
|------|-------|-----------|
| **1 — Agency** | Internal ↔ External | Rotter (1966) Locus of Control; Dweck (2006) Growth Mindset |
| **2 — Orientation** | Contribution ↔ Entitlement | Organ (1988) OCB; Campbell et al. (2004) Entitlement Scale |
| **3 — Radius** | Other ↔ Self | Maslow (1969) Self-Transcendence; Batson (2011) Perspective-Taking |

Each axis is resolved to a dominant pole. The three dominants combined (2³ = 8 combinations) route to one of 8 distinct summary endings.

---

## The 8 Summary Paths

| Code | Combination | Theme |
|------|------------|-------|
| SUMMARY_VVA | internal + contribution + other | Ownership + generosity + perspective |
| SUMMARY_VVS | internal + contribution + self | Ownership + generosity, frame still close |
| SUMMARY_VEA | internal + entitlement + other | Agency + care, accounting in the middle |
| SUMMARY_VES | internal + entitlement + self | Agency present, aim it outward |
| SUMMARY_XCA | external + contribution + other | Generosity under friction |
| SUMMARY_XCS | external + contribution + self | Effort without presence |
| SUMMARY_XEA | external + entitlement + other | Empathy without agency |
| SUMMARY_XES | external + entitlement + self | The hardest combination to see |

---

## Transcript Flag

Running with `--transcript` saves a Markdown file to `/transcripts/session_TIMESTAMP.md` containing:
- Axis summary table
- Full node path taken
- Every question, answer, and reflection in order
- Final signal counts

---

## Design Principles

1. **No moralizing.** The tool is a mirror, not a judge. The external-locus reflection doesn't say "you didn't take responsibility." It says "that's an honest response to a hard day."

2. **No obviously right options.** Every option must be genuinely chooseable by a real person at 7pm on a real workday.

3. **No labels visible to the employee.** The words "victim", "entitled", "selfish", and "external locus" appear nowhere in the tree text.

4. **Deterministic.** Same answers → same path → same reflection. Every time.

