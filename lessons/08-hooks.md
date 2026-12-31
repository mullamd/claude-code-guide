# Lesson 8: Hooks

## In one picture

```mermaid
flowchart LR
    A[Claude wants to<br/>change a file] --> H{Your hook<br/>checks it}
    H -->|OK| B[The change can continue]
    H -->|not OK| C[Blocked<br/>Claude sees the reason]
    B --> D[Another hook can<br/>format the file]
    classDef hook fill:#fff3d6,stroke:#b7791f,color:#1f2933
    classDef good fill:#d5ecea,stroke:#0d7a73,color:#1f2933
    classDef stop fill:#fde2e1,stroke:#c0392b,color:#1f2933
    class H hook
    class A,B,D good
    class C stop
```

## What

A **hook** is a small command that Claude Code runs **automatically** at a certain moment, for example before a file is changed.

Think of a security gate at an airport. The gate checks every passenger, every time. It does not forget.

## Why

A rule in `CLAUDE.md` is advice, and Claude can miss it. A hook is a program, so it runs every time.

| You want | Use |
|---|---|
| "Please prefer short functions" | `CLAUDE.md` |
| "Never edit the `.env` file" | A deny rule or a hook |
| "Format every file after a change" | A hook |

## How

### The most useful moments

| Name | When it runs | Example |
|---|---|---|
| `PreToolUse` | **Before** an action. It can block it. | Protect a file |
| `PostToolUse` | **After** an action worked | Format the code |
| `Notification` | Claude waits for you | Show a message on the screen |
| `SessionStart` | A session starts | Load information |

### 1. Write the check

This Python script protects the `.env` file. Save it as `.claude/hooks/protect_files.py`:

```python
import json
import sys

data = json.load(sys.stdin)
path = data.get("tool_input", {}).get("file_path", "")

if path.endswith(".env"):
    print("Blocked: .env files can contain secrets.", file=sys.stderr)
    sys.exit(2)
```

Claude Code sends the details to the script. **Exit code 2 means "block it".** Claude then reads your message.

### 2. Connect it

Add this to `.claude/settings.json`:

```json
{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "Edit|Write",
        "hooks": [
          {
            "type": "command",
            "command": "python \"$CLAUDE_PROJECT_DIR/.claude/hooks/protect_files.py\""
          }
        ]
      }
    ]
  }
}
```

On macOS and Linux, write `python3`. On Windows, this example needs Git for Windows.

### 3. Test it

Type `/hooks` to see it in the list. Then ask Claude to change a test `.env` file. It should be blocked.

## Example

### Try it: protect AWS and Databricks

A data engineer can delete a lot with one command. This hook stops dangerous commands before they run:

```mermaid
flowchart LR
    A[Claude wants to run<br/>a command or SQL] --> H{Hook: is it<br/>dangerous?}
    H -->|"list, read, SELECT"| B[It can continue]
    H -->|"delete, destroy, DROP"| C[Blocked]
    B --> D[AWS]
    B --> E[Databricks]
    classDef hook fill:#fff3d6,stroke:#b7791f,color:#1f2933
    classDef good fill:#d5ecea,stroke:#0d7a73,color:#1f2933
    classDef stop fill:#fde2e1,stroke:#c0392b,color:#1f2933
    class H hook
    class A,B,D,E good
    class C stop
```

Save it as `.claude/hooks/protect_cloud.py`:

```python
import json
import re
import sys

DANGEROUS = [
    r"aws\b.*\bdelete-",               # aws cloudformation delete-stack
    r"aws\b.*\bs3\s+(rm|rb)\b",        # delete files or a bucket
    r"databricks\b.*\b(delete|destroy)\b",  # a job, or a whole bundle
    r"\b(drop|truncate)\s+(table|schema|catalog)\b",
    r"\bdelete\s+from\b",
]

data = json.load(sys.stdin)
request = json.dumps(data.get("tool_input", {})).replace("\\n", " ")

for pattern in DANGEROUS:
    if re.search(pattern, request, re.IGNORECASE):
        print("Blocked: this can delete data. A person must do it.", file=sys.stderr)
        sys.exit(2)
```

Connect it like the first hook, but with this matcher. It checks terminal commands and MCP tools (lesson 9):

```json
"matcher": "Bash|PowerShell|mcp__.*"
```

| Claude wants to run | Result |
|---|---|
| `aws s3 ls` | It can continue |
| `aws cloudformation delete-stack ...` | Blocked |
| `databricks jobs list` | It can continue |
| `databricks bundle destroy` | Blocked |
| `SELECT * FROM sales.orders LIMIT 10` | It can continue |
| `DROP TABLE sales.orders` | Blocked |

This hook is a helper, not a wall. A command can be written in another way, or hidden inside a script. So also use a **read-only IAM role** in AWS and **read-only permissions in Unity Catalog** in Databricks.

### The same idea in my fraud project

My fraud project uses the same idea in its pipeline: a program checks, not a person's memory.

| Automatic check | What it stops |
|---|---|
| Secret detection | A password in the code |
| Check before a deployment | A change that removes or replaces a resource by surprise |

```mermaid
flowchart LR
    A[Hook<br/>on my computer] --> B[Pipeline<br/>on the server] --> C[IAM role<br/>in AWS]
    classDef s fill:#d5ecea,stroke:#0d7a73,color:#1f2933
    class A,B,C s
```

A hook is the first gate, on your computer. The pipeline and the IAM role are the next gates.

## Common problems

| Problem | What to do |
|---|---|
| The hook does not block | Only exit code **2** blocks here. With an error like exit code 1, the action can continue. |
| The hook does not run | Check the name after `matcher`. Big and small letters matter. |
| Claude changes the file with a shell command | This hook checks only `Edit` and `Write`. Protect the file in other ways too. |
| Every change is slow | Keep hooks small and fast |
| The hook came from somebody else | Read it first. It runs on your computer. |

## Interview answer

> "Hooks run my own checks automatically at fixed moments. I use PreToolUse to block a dangerous action and PostToolUse to format the code. The difference from CLAUDE.md is that a hook does not depend on the model. It is a program, so it runs every time."

## Learn more

- [Automate actions with hooks](https://code.claude.com/docs/en/hooks-guide)
- [Hooks reference](https://code.claude.com/docs/en/hooks)

[Lesson 7](07-skills-and-slash-commands.md) · [Back to all lessons](../README.md)
