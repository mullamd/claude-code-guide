# Lesson 11: Claude in GitHub Actions

## In one picture

```mermaid
flowchart LR
    A["A person writes<br/>@claude in a<br/>pull request"] --> B[GitHub Actions<br/>starts a job]
    B --> C[Claude reads<br/>the code]
    C --> D[Claude answers<br/>or pushes a commit]
    D --> E[CI checks<br/>lint and test]
    E --> F[A person reviews<br/>and merges]
    classDef you fill:#fff3d6,stroke:#b7791f,color:#1f2933
    classDef ai fill:#d5ecea,stroke:#0d7a73,color:#1f2933
    class A,F you
    class B,C,D,E ai
```

## What

**GitHub Actions** runs jobs automatically when something happens in a repository, for example a pull request.

Until now, Claude worked on your computer. With the official action, Claude can also work inside GitHub.

Do not mix up these two things:

| | Normal CI | Claude in GitHub Actions |
|---|---|---|
| **What it does** | Runs fixed checks | Reads, thinks and answers |
| **Result** | The same every time | Can be different each time |
| **Job** | Decides: green or red | Helps the person who reviews |

## Why

- Every pull request gets a first review, also late in the evening.
- A small fix can start from a comment.
- The team sees the question and the answer in one place.

## How

### 1. Start with normal CI

First have checks that are always the same. This guide has two jobs in [ci.yml](../.github/workflows/ci.yml):

```mermaid
flowchart LR
    A[Pull request] --> B[lint<br/>the format]
    B -->|green| C[test<br/>the content]
    C -->|green| D[Ready to merge]
    B -->|red| E[Fix it]
    C -->|red| E
    classDef good fill:#d5ecea,stroke:#0d7a73,color:#1f2933
    classDef stop fill:#fde2e1,stroke:#c0392b,color:#1f2933
    class B,C,D good
    class E stop
```

### 2. Connect Claude

You must be an admin of the repository. Open Claude Code in the project and type:

```text
/install-github-app
```

It installs the GitHub app, saves your key as a GitHub **secret** and prepares a pull request with the workflow files.

### 3. Understand the workflow

This is a short version of the example in the official documentation:

```yaml
name: Claude Code
on:
  issue_comment:
    types: [created]
jobs:
  claude:
    if: contains(github.event.comment.body, '@claude')
    runs-on: ubuntu-latest
    permissions:
      contents: write
      pull-requests: write
      issues: write
      id-token: write
    steps:
      - uses: actions/checkout@v7
      - uses: anthropics/claude-code-action@v1
        with:
          anthropic_api_key: ${{ secrets.ANTHROPIC_API_KEY }}
```

| Part | Meaning |
|---|---|
| `on` | When it starts: somebody writes a comment |
| `if` | Only when the comment has `@claude` |
| `permissions` | What the job can do in the repository |
| `secrets` | The key comes from GitHub, never from the code |

### 4. Use it

Write a comment in a pull request:

```text
@claude Explain this change in simple words and look for missing tests.
```

### 5. Keep it safe and cheap

- Protect the `main` branch, so a person must approve.
- Limit the number of steps with `--max-turns`.
- Remember that it uses GitHub minutes **and** Claude usage.

## Example

This guide uses **normal CI** today. Claude in GitHub Actions is not turned on here.

On the first day, my CI jobs stayed in the queue and never started. I checked one part at a time:

```mermaid
flowchart LR
    A[Workflow file<br/>correct] --> B[Settings and billing<br/>correct]
    B --> C[My own runner<br/>also got no job]
    C --> D[So the problem was<br/>probably not my code]
    D --> E[Next day:<br/>green, no change]
```

I never found the exact cause. But the test with my own runner saved time, because I stopped changing code that was already correct.

## Common problems

| Problem | What to do |
|---|---|
| The job stays "Queued" | Check the runner name, the billing page and the GitHub status page |
| Claude does not answer | Check that the app is installed and the comment has `@claude` |
| "Authentication failed" | Check the name of the secret |
| Another person tries to start it | By default, the person needs write access to the repository. Keep it like that. |
| The review sounds sure, but it is wrong | It is a helper. A person decides. |

## Interview answer

> "I use normal CI for checks that must be the same every time, such as lint and tests. Claude in GitHub Actions can add a first review or a small fix from a comment. The key is a GitHub secret, main is protected, and a person always approves the merge."

## Learn more

- [Claude Code GitHub Actions](https://code.claude.com/docs/en/github-actions)
- [GitHub Actions documentation](https://docs.github.com/en/actions)

[Lesson 10](10-subagents.md) · [Back to all lessons](../README.md)
