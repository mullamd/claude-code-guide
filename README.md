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
```

## Lessons

| # | Lesson | Status |
|---|---|---|
| **Start** | | |
| 01 | [What is Claude Code?](lessons/01-what-is-claude-code.md) | Ready |
| 02 | [Install and set up](lessons/02-install-and-set-up.md) | Ready |
| 03 | [Your first session](lessons/03-your-first-session.md) | Ready |
| **Work safely** | | |
| 04 | [Permissions](lessons/04-permissions.md) | Ready |
| 05 | CLAUDE.md and memory | Planned |
| 06 | Managing context | Planned |
| **Do more** | | |
| 07 | Skills and slash commands | Planned |
| 08 | Hooks | Planned |
| 09 | MCP servers | Planned |
| 10 | Subagents | Planned |
| **Real work** | | |
| 11 | Claude in GitHub Actions | Planned |
| 12 | How I built my fraud project with Claude | Planned |

## How each lesson works

Every lesson has the same parts: What, Why, How, Example, Common problems, Interview answer.

## Good to know

- Claude Code changes often. For the newest details, see the [official documentation](https://code.claude.com/docs/en/overview).
- This is a personal learning project. It is not an official Anthropic guide.
