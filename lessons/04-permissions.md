# Lesson 4: Permissions

## In one picture

```mermaid
flowchart LR
    A[Claude wants<br/>to do something] --> G[allow<br/>run the tests]
    A --> Y[ask<br/>push the code]
    A --> R[deny<br/>delete a stack]
    G --> G2[It runs]
    Y --> Y2[You decide]
    R --> R2[Blocked]
    classDef go fill:#d5ecea,stroke:#0d7a73,color:#1f2933
    classDef wait fill:#fff3d6,stroke:#b7791f,color:#1f2933
    classDef stop fill:#fde2e1,stroke:#c0392b,color:#1f2933
    class G,G2 go
    class Y,Y2 wait
    class R,R2 stop
```

## What

**Permissions** decide what Claude Code can do alone, when it must ask you, and what it can never do.

There are two parts:

- A **permission mode** is the general level of freedom for the session.
- A **permission rule** is about one tool or one command, for example `git push`.

## Why

Claude Code can change files and run commands on your computer. A data or AI engineer often has access to databases and cloud accounts too. One wrong command can delete data or cost money. Permissions keep the work fast, but safe.

## How

### 1. Choose a mode

Press `Shift+Tab` in the terminal to change the mode. The bottom of the screen shows the active mode.

| Mode | What Claude does without asking you | Good for |
|---|---|---|
| **Manual** | Reads files in your project | Important work and new projects |
| **Accept edits** | Also changes files | Work that you review as you go |
| **Plan** | Reads and makes a plan, but does not change your files | Understanding before a change |
| **Auto** | Works alone, and a safety check reviews its actions | Long tasks |

In newer versions, a terminal session usually starts in **Auto**. So look at the mode before you start important work.

There is also a mode that skips almost all questions, `bypassPermissions`. Use it only in an isolated container or virtual machine, never on your normal computer.

### 2. Add rules

Rules live in a settings file. For a team project, this file is `.claude/settings.json`:

```json
{
  "permissions": {
    "allow": ["Bash(git status)", "Bash(python -m pytest *)"],
    "ask": ["Bash(git push *)"],
    "deny": ["Read(.env)", "Bash(aws cloudformation delete-stack *)"]
  }
}
```

| Rule | Meaning |
|---|---|
| `allow` | Do it without asking |
| `ask` | Always ask me first |
| `deny` | Never do it |

The `*` means "any text here". On Windows, Claude can also use PowerShell, and it needs its own rules, for example `PowerShell(git push *)`.

You can also type `/permissions` in the terminal to see and change the rules.

### 3. Know the order

```mermaid
flowchart LR
    A[Claude wants to act] --> B{deny rule?}
    B -->|yes| C[Blocked]
    B -->|no| D{ask rule?}
    D -->|yes| E[Asks you]
    D -->|no| F{allow rule?}
    F -->|yes| G[Runs]
    F -->|no| H[The mode decides]
    classDef go fill:#d5ecea,stroke:#0d7a73,color:#1f2933
    classDef wait fill:#fff3d6,stroke:#b7791f,color:#1f2933
    classDef stop fill:#fde2e1,stroke:#c0392b,color:#1f2933
    class G go
    class E wait
    class C stop
```

**Deny always wins**, in every mode.

### 4. Do not trust one rule only

A rule compares text. `Bash(git push *)` does not match `git -C . push`, which does the same thing. So protect important systems in a second place too:

- Give the AWS role only the permissions it needs.
- Protect the `main` branch.
- Keep passwords out of the project folder.

## Example

This is how I worked with Claude on my fraud project:

| Action | Who decided |
|---|---|
| Read the code and run the tests | Claude, alone |
| Look at AWS without changing it | Claude, alone |
| Change files on a feature branch | Claude, and I reviewed the changes |
| Push and merge | I did it myself |
| Delete something in AWS | Only after my clear yes |
| Make the repositories public | Only after a security check and my clear yes |

The idea is simple: **the harder it is to undo, the more a person must decide.**

## Common problems

| Problem | What to do |
|---|---|
| Claude asks too many questions | Add an `allow` rule for safe commands that you use often |
| An `allow` rule does not work | Look for a `deny` or `ask` rule. They come first. |
| Claude runs something you did not expect | Check the mode, and add an `ask` or `deny` rule |
| A blocked command runs in another form | Rules compare text. Protect the system itself too. |

## Interview answer

> "I control Claude Code with modes and rules. I use Plan mode to understand a change first. Safe commands, like tests, are allowed. Pushing code needs my approval, and deleting infrastructure is denied. But rules are not enough, so I also use least-privilege IAM roles and protected branches."

## Learn more

- [Choose a permission mode](https://code.claude.com/docs/en/permission-modes)
- [Configure permissions](https://code.claude.com/docs/en/permissions)

[Lesson 3](03-your-first-session.md) · [Back to all lessons](../README.md)
