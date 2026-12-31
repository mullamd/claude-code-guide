# Lesson 3: Your first session

## In one picture

```mermaid
flowchart LR
    A[1. Explore] --> B[2. Plan]
    B --> C[3. Small change]
    C --> D[4. Review and test]
    D --> E[5. Commit]
    D -->|not correct| C
    classDef you fill:#fff3d6,stroke:#b7791f,color:#1f2933
    classDef ai fill:#d5ecea,stroke:#0d7a73,color:#1f2933
    class A,B,C ai
    class D,E you
```

## What

A **session** is one conversation with Claude Code in one project folder. You ask, Claude works, and you review.

## Why

A good first session teaches you a safe habit: **understand first, then change, then check.** If you start with a big change, it is hard to see what happened.

## How

Follow these five steps. Start small.

### 1. Explore

These questions only need reading, so they are a safe start:

```text
What does this project do?
Explain the folders in simple words.
Where does the program start?
```

### 2. Ask for a plan

```text
I want to add a check for negative amounts.
Do not change anything yet. Show me your plan and the files you will change.
```

### 3. Make a small change

```text
The plan is good. Make the change and add a test for it.
```

Depending on your settings, Claude asks before it changes a file. Read the change first. Lesson 4 explains these settings.

### 4. Review and test

```text
Run the tests and show me the result.
Explain what you changed and why.
```

### 5. Commit

```text
Show me which files changed.
Commit them on a new branch with a clear message.
```

### How to write a good request

Say **what** is wrong, **where** it is, and **what the correct result is**.

| Not clear | Clear |
|---|---|
| Fix the bug | The live feed shows 479 payments, but there are 1,000. Find out why. |
| Make it better | Make the error message in `rules.py` easier to understand |
| Add tests | Add a test for a payment with a negative amount |

### Useful commands

| You type | What it does |
|---|---|
| `/help` | Shows the commands |
| `/clear` | Starts a new conversation |
| `/resume` | Opens an older conversation |
| `Shift+Tab` | Changes the permission mode |
| `Esc` twice | Goes back to an earlier point, in the terminal |
| `claude -c` | Continues the last conversation, from the terminal |

## Example

I wanted to publish my fraud project on GitHub. But my documents still had links to GitLab, which is private.

| Step | What happened |
|---|---|
| Explore | Claude searched all three repositories for the old links |
| Plan | It listed the 11 files to change, and the files it would not touch |
| Change | I said yes. It changed only the links, on a new branch in each repository. |
| Check | It checked that every new link goes to a real file |
| Commit | It committed. I pushed, reviewed and merged. |

The plan was the most important step. It showed me that the pipeline files would stay the same, because they need the GitLab name to work.

## Common problems

| Problem | What to do |
|---|---|
| Claude changes too much | Ask for a plan first, and give one small task at a time |
| Claude goes in the wrong direction | Stop it and explain what you want. You do not need to start again. |
| You do not like a change | Ask Claude to undo it, or go back with `Esc` twice |
| You want to undo something in AWS or a database | Claude Code cannot rewind it. Check these actions carefully before you say yes. |
| You start a different task | Use `/clear`, so the old conversation does not mix with the new task |

## Interview answer

> "I start by asking Claude Code to explain the project, because that is safe. Then I ask for a plan before any change. I give one small task at a time, run the tests and read the change myself. When it is correct, I commit it on a feature branch and open a pull request."

## Learn more

- [Quickstart](https://code.claude.com/docs/en/quickstart)
- [Best practices](https://code.claude.com/docs/en/best-practices)

[Lesson 2](02-install-and-set-up.md) · [Back to all lessons](../README.md)
