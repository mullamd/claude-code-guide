# Lesson 10: Subagents

## In one picture

```mermaid
flowchart TB
    A[You] --> M[Main Claude<br/>the team lead]
    M -->|search the code| S1[Subagent 1]
    M -->|review the change| S2[Subagent 2]
    M -->|check the documents| S3[Subagent 3]
    S1 -->|short answer| R[Main Claude<br/>puts it together]
    S2 -->|short answer| R
    S3 -->|short answer| R
    R --> A2[You get one result]
    classDef you fill:#fff3d6,stroke:#b7791f,color:#1f2933
    classDef ai fill:#d5ecea,stroke:#0d7a73,color:#1f2933
    class A,A2 you
    class M,S1,S2,S3,R ai
```

## What

A **subagent** is a helper that Claude starts for one job. It has its own context window. It does the job and sends back only a short answer.

Think of a team lead who asks a colleague: "Please read these 50 files and tell me which one has the problem."

## Why

- **The main conversation stays clean.** The 50 files stay with the helper.
- **Work can run at the same time.** Three helpers can check three things.
- **You can limit it.** A reviewer can read files, but not change them.

It is not free. Every subagent uses its own tokens. For a small task, the main Claude is faster and cheaper.

## How

### 1. Use a built-in one

Claude Code already has some subagents and uses them when they fit:

| Name | Job |
|---|---|
| **Explore** | Searches the code, and does not edit files |
| **Plan** | Helps to make a plan |
| **general-purpose** | Does bigger tasks with many steps |

You can also ask:

```text
Use a subagent to find every place where we read from DynamoDB.
```

### 2. Make your own

Save this file as `.claude/agents/sql-reviewer.md`:

```markdown
---
name: sql-reviewer
description: Reviews SQL and dbt models. Use after a SQL file was changed.
tools: Read, Grep, Glob
---

You review SQL for a data engineering team.
Check the joins, NULL values, duplicates and the cost of the query.
For each problem, give the file, the line and a short reason.
```

It has only `Read`, `Grep` and `Glob`, so **it cannot change a file**.

### 3. Decide: subagent or not?

```mermaid
flowchart TB
    A{Is it a big search,<br/>or a separate check?} -->|yes| B[Use a subagent]
    A -->|no| C[The main Claude does it]
    classDef good fill:#d5ecea,stroke:#0d7a73,color:#1f2933
    class B,C good
```

## Example

My fraud project has three repositories. Before I made them public, each one needed a check for secrets. This kind of work fits subagents well, because the three checks do not depend on each other:

| Helper | Repository | Answer |
|---|---|---|
| 1 | `cloudformation-infra` | List of findings |
| 2 | `payment-fraud-platform` | List of findings |
| 3 | `risk-analytics-portal` | List of findings |

I still used a normal scan script as the main check. **A script finds the same pattern every time. An AI helper can miss something.**

## Common problems

| Problem | What to do |
|---|---|
| The usage is high | Use fewer subagents, and only for big tasks |
| The answer misses information | A new helper does not see your whole conversation. Give it the details. |
| Two helpers change the same file | Give each one different files, or let them only read |
| Claude does not use your subagent | Write a clearer description, or ask for it by name |
| The answer looks too good | Ask for the file and the line, and check them |

## Interview answer

> "Subagents are helpers with their own context. I use them for large searches and for independent reviews, so the main conversation stays focused. I give a reviewer only read tools. I do not use them for small tasks, because each one costs extra tokens."

## Learn more

- [Create custom subagents](https://code.claude.com/docs/en/sub-agents)

[Lesson 9](09-mcp-servers.md) · [Back to all lessons](../README.md)
