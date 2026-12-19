# Queue: coordinate participant routing

## 1. A participant handles the hub's work with its usual skills

- Decision (approved by the user): in `skills/conversation/coordinate/SKILL.md`, section "Participant", say that a participant handles work from the hub as it would the same request from the user. It uses the skills and workflow it would normally use for that kind of work, such as its usual route for an implementation request. Where the work came from does not change that. A skill the hub suggests is one candidate in that choice, unless the hub's message explicitly requires it. Keep it short. The hub side stays as it is.
- Model: a fork of this session (a few lines in one skill). Review with `review-code` on the most capable model.
- Footprint: coordinate's SKILL.md, section "Participant". Check the README's coordinate paragraph for a needed change.
- Depends on: none.
- Status: in progress.
- Times: started 2026-12-19 17:02.
