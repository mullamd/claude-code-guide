# Claude Code Guide

A step-by-step guide to AI-assisted development with Claude Code, for data and AI engineers.

There are 12 short lessons in simple words. The examples come from a real project: [Payment Fraud Detection on AWS](https://github.com/mullamd/payment-fraud-platform/blob/main/PROJECT-1-Payment-Fraud-Detection.md).

## The big idea

You explain the goal. Claude Code does the steps. You check the result.

```mermaid
flowchart LR
    A[You: the goal] --> B[Claude reads]
    B --> C[Claude changes]
    C --> D[Claude checks]
    D -->|not finished| B
    D -->|finished| E[You: review]
    classDef you fill:#fff3d6,stroke:#b7791f,color:#1f2933
    classDef ai fill:#d5ecea,stroke:#0d7a73,color:#1f2933
    class A,E you
    class B,C,D ai
```

## Your learning path

```mermaid
flowchart LR
    A[Start<br/>lessons 1 to 3] --> B[Work safely<br/>lessons 4 to 6]
    B --> C[Do more<br/>lessons 7 to 10]
    C --> D[Real work<br/>lessons 11 and 12]
    classDef ai fill:#d5ecea,stroke:#0d7a73,color:#1f2933
    class A,B,C,D ai
```

Every lesson starts with a picture. In most pictures, **yellow** is your part and **green** is the part of Claude or the system.

## Lessons

| # | Lesson | Status |
|---|---|---|
| **Start** | | |
| 01 | [What is Claude Code?](lessons/01-what-is-claude-code.md) | Ready |
| 02 | [Install and set up](lessons/02-install-and-set-up.md) | Ready |
| 03 | [Your first session](lessons/03-your-first-session.md) | Ready |
| **Work safely** | | |
| 04 | [Permissions](lessons/04-permissions.md) | Ready |
| 05 | [CLAUDE.md and memory](lessons/05-claude-md-and-memory.md) | Ready |
| 06 | [Managing context](lessons/06-managing-context.md) | Ready |
| **Do more** | | |
| 07 | [Skills and slash commands](lessons/07-skills-and-slash-commands.md) | Ready |
| 08 | [Hooks](lessons/08-hooks.md) | Ready |
| 09 | [MCP servers](lessons/09-mcp-servers.md) | Ready |
| 10 | [Subagents](lessons/10-subagents.md) | Ready |
| **Real work** | | |
| 11 | [Claude in GitHub Actions](lessons/11-claude-in-github-actions.md) | Ready |
| 12 | [How I built my fraud project with Claude](lessons/12-how-i-built-my-fraud-project.md) | Ready |

## How each lesson works

Every lesson has the same parts: In one picture, What, Why, How, Example, Common problems, Interview answer.

## Good to know

- Claude Code changes often. For the newest details, see the [official documentation](https://code.claude.com/docs/en/overview).
- This is a personal learning project. It is not an official Anthropic guide.
