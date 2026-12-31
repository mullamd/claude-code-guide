# Lesson 2: Install and set up

## In one picture

```mermaid
flowchart LR
    A[1. Install] --> B[2. Sign in]
    B --> C[3. Check it]
    C --> D[4. Open your<br/>project folder]
    D --> E[Ready to work]
    classDef you fill:#fff3d6,stroke:#b7791f,color:#1f2933
    classDef ai fill:#d5ecea,stroke:#0d7a73,color:#1f2933
    class A,B,C,D you
    class E ai
```

## What

Claude Code has different versions for different people. You can choose one, or use more than one.

| Where | Good for |
|---|---|
| **Desktop app** | People who like windows and buttons. Easy to start. |
| **VS Code or JetBrains** | People who work in an editor all day |
| **Terminal** | People who like commands, and for automation |
| **Browser** (claude.ai/code) | Working without installing anything |

## Why

A correct setup saves problems later. After this lesson, you know that:

- Claude Code is installed
- You are signed in with the correct account
- It opens in the correct project folder

## How

### 1. Check what you need

- Windows 10 or newer, macOS 13 or newer, or Linux (for example Ubuntu 20.04 or newer)
- 4 GB of memory or more, and an internet connection
- A paid Claude plan or a Claude Console account. **The free Claude plan does not include Claude Code.**
- On Windows, [Git for Windows](https://git-scm.com/downloads/win) is recommended

### 2. Install

**Desktop app:** download it from the [official page](https://code.claude.com/docs/en/desktop-quickstart), sign in and open the **Code** tab.

**VS Code:** open Extensions, search for "Claude Code" and install the one from Anthropic.

**Terminal, Windows PowerShell:**

```powershell
irm https://claude.ai/install.ps1 | iex
```

**Terminal, macOS or Linux:**

```bash
curl -fsSL https://claude.ai/install.sh | bash
```

These commands download a program and run it. Do this only with commands from the official documentation.

### 3. Check the installation

Open a **new** terminal window:

```bash
claude --version
claude doctor
```

`claude --version` shows the version number. `claude doctor` checks the installation and shows problems.

### 4. Start it in your project

```bash
cd your-project
claude
```

The first time, your browser opens and you sign in. After that, Claude Code remembers you.

**The folder is important.** Claude Code works with the project in the folder where you start it.

## Example

My fraud project has three repositories, so I have three folders:

```text
VSCODE/
  cloudformation-infra/       the network and the shared pipeline
  payment-fraud-platform/     the fraud system
  risk-analytics-portal/      the portal
```

When I work on the portal, I open `risk-analytics-portal`. Then Claude Code sees the correct files and the correct git branch.

My first question in a project is always a safe one, because it only reads:

> "What does this project do? Explain the folders in simple words."

## Common problems

| Problem | What to do |
|---|---|
| `claude` is not found | Close the terminal and open a new one. Then see [the installation help](https://code.claude.com/docs/en/troubleshoot-install). |
| `irm` is not recognized | You are in CMD. Open PowerShell. |
| You cannot use it after you sign in | Check your plan. The free plan does not include Claude Code. |
| You are in the wrong account | Type `/login` in Claude Code to change it |
| Claude does not see your files | You started it in the wrong folder. Open the project folder and start again. |

## Interview answer

> "I use Claude Code in the desktop app, and I can also use it in VS Code or the terminal. I start it inside the project folder, so it works with the correct files and git branch. In a new project, I first ask it to explain the code before I ask for any change."

## Learn more

- [Quickstart](https://code.claude.com/docs/en/quickstart)
- [Advanced setup](https://code.claude.com/docs/en/setup)

[Lesson 1](01-what-is-claude-code.md) · [Back to all lessons](../README.md)
