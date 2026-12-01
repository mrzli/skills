# GLOSSARY.md format

`GLOSSARY.md` defines the teaching workspace's canonical terminology. Use it in all lessons, exercises, and learning records. The agent records each term with the user's own definition, corrected as needed. Putting a concise definition in their own words is part of learning and provides evidence of understanding.

## Structure

```md
# {Topic} Glossary

{One or two sentence description of the topic this glossary covers.}

## Terms

**Hypertrophy**:
Muscle growth driven by mechanical tension and metabolic stress over repeated training sessions.
_Avoid_: Bulking, getting big

**Progressive overload**:
Systematically increasing the demand on a muscle over time, via load, volume, or intensity.
_Avoid_: Pushing harder, leveling up

**RPE (Rate of Perceived Exertion)**:
A 1–10 self-rating of how hard a set felt, where 10 is failure and 8 means two reps left in the tank.
_Avoid_: Effort score, intensity rating
```

## Rules

- Add a term only once the user can use the concept correctly.
- **Choose one term per concept.** When several words exist for the same concept, pick the best one and list the rest as aliases to avoid.
- **Keep definitions tight.** Use one or two sentences to define what the term means, rather than describing its effects or giving instructions.
- **Use the glossary's own terms.** Prefer established terms everywhere, including when defining other concepts.
- **Group under subheadings** within `## Terms` when natural clusters emerge, such as `### Anatomy` and `### Programming`. A flat list is fine when terms cohere.
- **Flag ambiguities explicitly.** If a term is used loosely in the wider field, note the resolution: "In this workspace, 'set' always means a working set; warm-ups are tracked separately."
- **Revise as understanding deepens.** A definition recorded in week one may be wrong by week six. Update in place. Do not leave stale entries.
