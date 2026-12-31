# Lesson 1: What is Claude Code?

## In one picture

```mermaid
flowchart LR
    N[Normal AI chat] --> A1[You ask] --> A2[AI gives text] --> A3[You do the work]
    K[Claude Code] --> B1[You ask] --> B2[Claude does<br/>the work] --> B3[You check it]
    classDef you fill:#fff3d6,stroke:#b7791f,color:#1f2933
    classDef ai fill:#d5ecea,stroke:#0d7a73,color:#1f2933
    class A1,A3,B1,B3 you
    class A2,B2 ai
```

## What

Claude Code is an AI coding assistant that can **do** the work, not only talk about it. It reads your files, changes them, runs commands and checks the result.

| A normal AI chat | Claude Code |
|---|---|
| You copy code into the chat | It reads the files in your project |
| It gives you an answer | It makes the change |
| You run the test | It can run the test |
| You paste the error back | It sees the error and tries again |

You can use it in the terminal, VS Code, JetBrains, the desktop app and the browser.

## Why

- **It sees the whole project.** One change often touches many files, for example code, a test and a document.
- **It saves time on slow work,** such as writing tests, finding errors and updating documents.
- **It helps you learn.** You can ask "why?" about any file.

## How

Claude Code works in a loop:

```mermaid
flowchart LR
    A[Your request] --> B[1. Gather context]
    B --> C[2. Take action]
    C --> D[3. Verify results]
    D -->|not done| B
    D -->|done| E[You review]
    classDef you fill:#fff3d6,stroke:#b7791f,color:#1f2933
    classDef ai fill:#d5ecea,stroke:#0d7a73,color:#1f2933
    class A,E you
    class B,C,D ai
```

| Step | What happens | Examples |
|---|---|---|
| 1. Gather context | It finds out what it needs to know | Read files, search code, look at git |
| 2. Take action | It makes a change | Edit a file, run a command |
| 3. Verify results | It checks the change | Run the tests, read the output |

Two parts make this possible:

- **The model** thinks and decides the next step.
- **The tools** do the step, such as reading, editing and running commands.

You can stop it at any time and give a new direction.

## Example

In my fraud project, a small Python script shows payment decisions live. One day it showed only 479 of 1,000 payments.

| Step | What Claude Code did |
|---|---|
| Gather context | It read the script and compared it with the saved logs |
| Take action | Some log lines arrived late, so it made the script look back 30 seconds each time |
| Verify results | It tested the script with late log lines |

Then I reviewed the change and merged it. On the next real run, all 1,000 payments were there.

**My part was important:** I saw that the number was wrong, and I decided to merge.

## Common problems

| Problem | What to do |
|---|---|
| The request is too general: "fix my code" | Say what is wrong, where, and what the correct result is |
| It says "done", but it is not correct | Ask it to run the test and show you the result |
| You do not understand the change | Ask it to explain before you accept |
| Secrets in the project | Never put passwords or keys in your files or in the chat |

## Interview answer

> "Claude Code is an AI coding assistant that works inside my project. It reads the files, makes a change, runs the tests and tries again if something fails. I used it to build a fraud detection project on AWS. I give clear goals, and I review every change before I merge it, because I am responsible for the code."

## Learn more

- [Overview](https://code.claude.com/docs/en/overview)
- [How Claude Code works](https://code.claude.com/docs/en/how-claude-code-works)

[Back to all lessons](../README.md)
