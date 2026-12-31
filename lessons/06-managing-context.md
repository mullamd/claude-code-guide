# Lesson 6: Managing context

## In one picture

```mermaid
flowchart LR
    A[Your messages] --> D[(Context window<br/>Claude's desk)]
    B[Files it reads] --> D
    C[Command output] --> D
    D --> E{Is the desk full of old papers?}
    E -->|new task| F["/clear<br/>an empty desk"]
    E -->|same task| G["/compact<br/>keep a summary"]
    classDef desk fill:#fff3d6,stroke:#b7791f,color:#1f2933
    classDef act fill:#d5ecea,stroke:#0d7a73,color:#1f2933
    class D desk
    class F,G act
```

## What

The **context window** is everything Claude can see now: your messages, the files it read, the results of commands and your CLAUDE.md.

Think of a desk. You can work well when the right papers are on it. When it is full of old papers, it is hard to find the important one.

Context is measured in **tokens**. A token is a small piece of text, often a part of a word.

## Why

- **Better answers.** Old, unrelated text makes it harder for Claude to focus.
- **Lower cost.** The conversation is sent again with every request, so a long one uses more.

## How

### Useful commands

| You type | What it does | When |
|---|---|---|
| `/context` | Shows what fills the window | When you want to check |
| `/clear` | Starts a new, empty conversation | Before a **different** task |
| `/compact` | Replaces the conversation with a summary | In the middle of a **long** task |
| `/btw` | Asks a quick side question that is not added to the conversation | For a small question |
| `/usage` | Shows your usage and limits | When you want to check the cost |

You can tell `/compact` what is important:

```text
/compact keep the list of changed files and the test commands
```

Claude Code also makes a summary by itself when the window is almost full.

### Four good habits

```mermaid
flowchart LR
    A[One task<br/>per session] --> B[Name the<br/>exact files]
    B --> C[Send big searches<br/>to a subagent]
    C --> D[Save important facts<br/>in CLAUDE.md]
```

**Say which file you mean.** "Look at `src/pfp/rules.py`" uses less than "look at the project".

## Example

My fraud project has three repositories, and the work took many days. A conversation that long is summarized again and again. So I kept important things **outside** the conversation:

| Information | Where it lives |
|---|---|
| Rules of the project | `CLAUDE.md` |
| Decisions and the next step | Auto memory |
| What changed and why | Git commits and merge requests |
| How the system works | `README.md` and the diagrams |

After a break, Claude read these files and continued from the correct step.

## Common problems

| Problem | What to do |
|---|---|
| Claude forgets an early rule | Put the rule in `CLAUDE.md`, not only in the chat |
| Claude mixes two tasks | Use `/clear` between them |
| Claude makes the same mistake after two corrections | Use `/clear` and write one better request |
| A long log fills the window | Ask only for the lines with errors |
| You need the old conversation again | Use `/resume` |

## Interview answer

> "The context window is what the model can see at one time. I keep it clean: one task per session, exact file names, and a summary for long work. I store important facts in files, not only in the chat. This gives better answers and a lower cost."

## Learn more

- [Explore the context window](https://code.claude.com/docs/en/context-window)
- [Manage costs](https://code.claude.com/docs/en/costs)

[Lesson 5](05-claude-md-and-memory.md) · [Back to all lessons](../README.md)
