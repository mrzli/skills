---
name: restate
description: Restate the user's goals and the problem they are trying to solve. Use to put a long, dictated, or tangled request into clear words the user can check.
argument-hint: "[text or focus]"
disable-model-invocation: true
---

By default, restate the other text in the same user prompt as this skill invocation, whether it appears before or after the invocation. If that text points to a topic or earlier context rather than supplying content to restate, use it as guidance about what to restate.

If the user prompt contains only the skill invocation, restate the user's current goal and the problem they are trying to solve in the active conversation. Use earlier context where relevant, giving priority to the user's latest corrections.

Restate your understanding in your own words. Keep it concise, and distinguish assumptions or uncertainties from what the user has stated.

Then stop. Act on the restatement only after the user confirms or corrects it.

After a correction, act on it right away when it is clear. When it could be read more than one way, restate only the changed part and wait for the user to confirm it again.
