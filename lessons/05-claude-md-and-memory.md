# Lesson 5: CLAUDE.md and memory

## In one picture

```mermaid
flowchart LR
    A[CLAUDE.md<br/>you write the rules] --> C[New session]
    B[Auto memory<br/>Claude writes notes] --> C
    C --> D[Claude already knows<br/>your project]
    classDef you fill:#fff3d6,stroke:#b7791f,color:#1f2933
    classDef ai fill:#d5ecea,stroke:#0d7a73,color:#1f2933
    class A you
    class B,C,D ai
```

## What

Every new session starts empty. Claude does not remember yesterday's conversation by itself. Two things carry knowledge to the next session:

| | CLAUDE.md | Auto memory |
|---|---|---|
| **Who writes it?** | You | Claude |
| **What is inside?** | Rules and facts about the project | Notes from your corrections and choices |
| **Who can see it?** | The team, because it is in git | Only you, on your computer |

## Why

Without them, you explain the same things every day: "run the tests like this", "never change that folder". Write it once, and every session knows it.

Think of a new team member. **CLAUDE.md is the welcome document. Auto memory is their own notebook.**

## How

### 1. Create the file

Open Claude Code in your project and type:

```text
/init
```

Claude reads the project and writes a first `CLAUDE.md`. Read it and correct it.

### 2. Write good rules

A good rule is short, and you can check it.

| Weak | Strong |
|---|---|
| Test your changes | Run `python -m pytest` before every commit |
| Be careful with AWS | Never change `pfp-*` resources in the AWS console |
| Keep the code organized | Values live only in `environments/<env>/` |

Try to stay under 200 lines. If the file is too long, Claude follows it less well.

### 3. Know the places

```mermaid
flowchart TB
    U["~/.claude/CLAUDE.md<br/>me, in all my projects"] --> S[Claude reads them together]
    P["CLAUDE.md in the project<br/>the whole team"] --> S
    L["CLAUDE.local.md<br/>me, in this project only"] --> S
```

Do not commit `CLAUDE.local.md`. Add it to `.gitignore`.

### 4. Use the memory

You can say it in normal words:

```text
Remember that I want one small step at a time.
```

Type `/memory` to see the files and to turn auto memory on or off.

## Example

These rules are from the real [CLAUDE.md of my fraud project](https://github.com/mullamd/cloudformation-infra/blob/main/CLAUDE.md):

```text
- One purpose per merge request.
- Never put account IDs, resource IDs, user names or secrets in committed files.
- List the exact files to create or change and wait for approval before editing.
- When a change affects the diagrams, update them in the same merge request.
```

Each rule protects something: small reviews, safe public code, no surprises, and correct documents.

## Common problems

| Problem | What to do |
|---|---|
| Claude does not follow a rule | Make it shorter and more exact. Look for another rule that says the opposite. |
| The file is not loaded | Type `/context all` and look for it under memory files |
| The file is too long | Move long step-by-step work into a skill (lesson 7) |
| A rule must **never** be broken | CLAUDE.md is only advice. Use a deny rule (lesson 4) or a hook (lesson 8). |
| There is a password in the file | Remove it and change the password. The file is in git. |

## Interview answer

> "I keep a short CLAUDE.md in each repository with the build commands, the naming rules and the safety rules. It is in git, so the team shares it and reviews it like code. For rules that must never be broken, I do not trust text only. I use permissions, hooks and IAM."

## Learn more

- [How Claude remembers your project](https://code.claude.com/docs/en/memory)

[Lesson 4](04-permissions.md) · [Back to all lessons](../README.md)
