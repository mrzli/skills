---
name: review-project
description: Take a brief look over a whole project and suggest what is missing and what to improve. Use when the user asks "what did I forget?", "what are we forgetting?", "what is missing?", or "how can we improve this project?". Use guide instead for what to do next, recap for what is left of the current work, and review-architecture for only the structure of the code.
---

Give a short ranked list of what the project is missing and what to improve. Stay broad and shallow. The skills the list names do the deep work.

Only suggest. Change nothing, and save no record unless the user asks for one.

## Read what is settled

First read the project's backlog and earlier decisions. Leave out what is already planned, decided, or rejected.

## Look at each area

Look briefly at each area, for what is missing as well as what is wrong:

- The product itself, including missing or weak features.
- The user interface, if the project has one:
  - Consistency: the same color, word, and control always mean the same thing, and the same thing always looks and is named the same.
  - Accessibility: keyboard use, contrast, and screen readers.
  - States: empty, loading, error, and very long or very many entries.
  - Feedback and safety: the user sees that an action worked, and can undo it or is asked first.
  - Window sizes: narrow, low, and very large.
  - First use: a newcomer understands what to do.
- The code and its structure.
- Tests.
- Performance.
- Security.
- Dependencies and licenses.
- Documentation.
- How the work is done.

## Report

Rank the points by how much they matter to the project. For each, give the evidence and the skill that would follow it up, such as `review-architecture` for structure or `optimize` for speed. When no skill fits a point, say so. Then say which areas look fine and which you did not examine.
