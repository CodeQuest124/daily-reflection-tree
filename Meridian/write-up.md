# Write-up: Design Rationale for The Daily Reflection Tree

---

## Why These Specific Questions

**The opening question ("one word for today")** is not diagnostic — it's a calibration move. It catches a signal before the employee has had time to construct a narrative. "Stormy" and "Scattered" correlate strongly with external attribution; "Steady" and "Focused" with internal. But the question never *asks* about agency — it asks about weather. The interpolation of that word into later reflection text ("somewhere in a 'Stormy' day, you made at least one call") makes the choice feel personal without being prescriptive.

**Axis 1** questions are designed around Rotter's internal-external distinction, but avoid the academic framing entirely. The key insight from Rotter's work is that locus of control isn't a character trait — it's a situational reading. So the questions surface behavior: "how would you finish this sentence" (attributional style) and "what did you actually do" (behavioral evidence). The options are built so that genuinely hard days produce genuinely ambiguous answers. "I waited to see what would happen" is not cowardice — it's a recognizable Tuesday afternoon. "I felt stuck" is true for real people.

**Axis 2** draws on Organ's OCB framework and Campbell et al.'s entitlement scale. The challenge with entitlement is that it's invisible from the inside — no one self-identifies as entitled. So the questions use behavioral proxies: "were you tracking credit?" rather than "do you feel you deserve more?" The A2_Q3 question ("did you do something that had no benefit to you?") is the sharpest — it makes contribution concrete and nameable, which is the antidote to unconscious entitlement.

**Axis 3** uses Batson's perspective-taking concept. The "field of vision" metaphor (A3_Q1) is deliberate — it externalizes the question. You're not being asked whether you're a caring person; you're being asked what your visual field actually contained. The final question ("the most meaningful thing today was...") is where self-transcendence either appears or doesn't. Offering "a moment of connection" as an option creates permission to name something brief and real.

---

## How Branching Was Designed

**Signal accumulation over voting**: Each axis uses 3 questions (the opening question contributes to Axis 1, giving it slight extra weight). Dominant pole is majority vote across 3 signals — ties go to the first pole. This creates robustness: one "off" answer doesn't reroute the whole session.

**The bridge nodes** are the most important invisible work. They're not transitions — they're reframes. "What moved through your hands" (Bridge 1→2) shifts from narrative causation to concrete action. "Who was in your field of vision" (Bridge 2→3) shifts from individual contribution to systemic awareness.

**8 summary paths**: Each is distinct in *forward-looking recommendation*, not just description. SUMMARY_VVA's risk is autopilot. SUMMARY_XES's risk is inertia — so it gets three concrete micro-actions rather than one abstract observation. SUMMARY_XCA (external + contribution + other) acknowledges the most interesting combination: genuine generosity under adverse conditions. It doesn't minimize the hardship; it names what's remarkable about it.

**Trade-offs made**: With only 3 questions per axis, the signal resolution is coarse. A person who answers 2-external-1-internal goes to the external reflection — which may feel slightly off. This was traded against complexity: more questions create fatigue, and the reflection node is designed to work for "mostly external" not just "purely external." The reframes are written to land regardless of edge cases.

---

## Psychological Sources Per Axis

**Axis 1 — Locus / Agency**
- Rotter, J.B. (1966). Generalized expectancies for internal versus external control of reinforcement. *Psychological Monographs, 80*(1).
- Dweck, C.S. (2006). *Mindset: The New Psychology of Success.* Random House. (Growth vs. fixed mindset informs the "habit of looking for where you have a move" framing.)

**Axis 2 — Entitlement / Contribution**
- Campbell, W.K., Bonacci, A.M., Shelton, J., Exline, J.J., & Bushman, B.J. (2004). Psychological entitlement: Interpersonal consequences and validation of a self-report measure. *Journal of Personality Assessment, 83*(1).
- Organ, D.W. (1988). *Organizational Citizenship Behavior: The Good Soldier Syndrome.* Lexington Books. (Discretionary effort as the behavioral signature of contribution orientation.)

**Axis 3 — Radius / Transcendence**
- Maslow, A.H. (1969). The farther reaches of human nature. *Journal of Transpersonal Psychology, 1*(1). (Self-transcendence as the capstone of human motivation — beyond esteem and belonging.)
- Batson, C.D. (2011). *Altruism in Humans.* Oxford University Press. (Perspective-taking as a mechanism for genuine other-orientation, distinct from sympathy.)

---

## What Would Be Improved With More Time

**1. Longitudinal signaling.** The current tree is stateless between sessions. A 30-day dataset would let patterns emerge — someone consistently external on Mondays but internal on Fridays, for example. That data is far more interesting than any single session.

**2. More question granularity.** The A2_Q2 question ("how did you interpret what didn't go your way?") does heavy lifting. With more time I'd split this into two questions — one for attribution, one for the behavioral response — to separate the feeling of injustice from the action taken afterward.

**3. Context branching.** A three-word context question at the start ("today involved: a conflict / a deadline / a performance review / a routine day") would allow question text to be slightly tailored without adding LLM calls — just conditional text substitution.

**4. The tie-breaking rule.** Dominant-pole-on-ties goes to the "more agentic" pole (internal, contribution, other). This is a design opinion — it errs on the side of not pathologizing ambiguity. With more data, tie frequency by axis could be measured and the rule adjusted empirically.

**5. Reflection read-time tracking.** If someone presses Enter in under 3 seconds, the reflection probably wasn't read. A minimum display duration (8–12 seconds) would ensure the reframe actually lands. This is a UX decision, not a tree decision — but it matters.
