# Lesson 7: Skills and slash commands

## In one picture

```mermaid
flowchart LR
    A["You type<br/>/check-lesson"] --> S[SKILL.md<br/>the recipe]
    B[Or Claude sees<br/>that it fits] --> S
    S --> C[Step 1] --> D[Step 2] --> E[Same good result<br/>every time]
    classDef you fill:#fff3d6,stroke:#b7791f,color:#1f2933
    classDef ai fill:#d5ecea,stroke:#0d7a73,color:#1f2933
    class A you
    class B,S,C,D,E ai
```

## What

A **slash command** is something you type that starts with `/`, for example `/clear`.

A **skill** is a recipe that you write for Claude. It is a file named `SKILL.md` with steps to follow. Its folder name becomes a slash command.

| Type | Example | Who made it? |
|---|---|---|
| Built-in command | `/clear`, `/context` | Claude Code |
| Built-in skill | `/code-review`, `/doctor` | Claude Code |
| Your skill | `/check-lesson` | You or your team |

## Why

If you paste the same instructions again and again, write a skill. It saves time, and nobody forgets a step.

**CLAUDE.md or a skill?**

| CLAUDE.md | Skill |
|---|---|
| Short facts and rules | A list of steps |
| Loaded in every session | Its full text is loaded only when it is used |
| "Run the tests before a commit" | "How to release, step by step" |

## How

### 1. Create the folder and the file

```text
.claude/
  skills/
    check-lesson/
      SKILL.md
```

Skills in `.claude/skills/` are for the project and the team. Skills in `~/.claude/skills/` are for you, in all projects.

### 2. Write the recipe

```markdown
---
description: Checks a lesson before a commit. Use when a lesson was added or changed.
---

1. Run `python scripts/check_lessons.py lint`.
2. Run `python scripts/check_lessons.py test`.
3. Read the lesson. Find long sentences and difficult words.
4. Tell me what you found. Do not commit.
```

The **description** is important. Claude reads it to decide when the skill fits.

### 3. Use it

```text
/check-lesson
```

### 4. Stop automatic use when it is risky

For a skill that deploys or deletes something, add this line between the `---` lines. Then only you can start it.

```yaml
disable-model-invocation: true
```

## Example

In my fraud project, every change needed the same steps before a commit. This is a perfect job for a skill:

```mermaid
flowchart LR
    A[Check the YAML] --> B[Check the<br/>CloudFormation rules]
    B --> C[Run the tests]
    C --> D[Look for secrets<br/>and account numbers]
    D --> E[Show me the result]
```

I had these steps as rules in `CLAUDE.md`. In my next project, I plan to make them a skill.

## Common problems

| Problem | What to do |
|---|---|
| Claude does not use the skill | Write a clearer description with the words you normally use |
| Claude uses it at the wrong time | Make the description more exact, or allow only manual use |
| The command does not appear | Check the path: `.claude/skills/<name>/SKILL.md` |
| You found a skill on the internet | Read it first. It gives instructions to Claude, and it can include scripts. |

## Interview answer

> "A skill is a reusable recipe for Claude Code. When a task has the same steps each time, like a check before a release, I write a SKILL.md and keep it in git. The team gets the same process every time. For risky skills, such as a deployment, I allow only a person to start them."

## Learn more

- [Extend Claude with skills](https://code.claude.com/docs/en/skills)
- [All commands](https://code.claude.com/docs/en/commands)

[Lesson 6](06-managing-context.md) · [Back to all lessons](../README.md)
