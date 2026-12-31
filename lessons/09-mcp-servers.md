# Lesson 9: MCP servers

## In one picture

```mermaid
flowchart LR
    A[Claude Code] <--> M((MCP<br/>one standard plug))
    M <--> B[GitLab or GitHub]
    M <--> C[Database]
    M <--> D[Documents]
    M <--> E[Your own system]
    classDef ai fill:#d5ecea,stroke:#0d7a73,color:#1f2933
    classDef plug fill:#fff3d6,stroke:#b7791f,color:#1f2933
    class A ai
    class M plug
```

## What

**MCP** means Model Context Protocol. It is an open standard that connects AI tools to other systems.

Think of USB. Before USB, every device had its own cable. With USB, one plug works for many devices. **MCP is the USB plug for AI tools.**

An **MCP server** is a small program that gives Claude tools for one system, for example "list the pipelines" or "read a table".

## Why

Without MCP, you copy text from another system into the chat. With MCP, Claude can look at the system directly.

| Without MCP | With MCP |
|---|---|
| You open GitLab and copy the error | "Why did the last pipeline fail?" |
| You describe the table | Claude reads the table structure |

## How

### 1. Add a server

A server on the internet:

```bash
claude mcp add --transport http <name> <url>
```

A server on your computer:

```bash
claude mcp add <name> -- <command>
```

### 2. Check it

```bash
claude mcp list
```

Inside Claude Code, type `/mcp` to see the servers and to sign in.

### 3. Choose who can use it

| Scope | Who has it | Option |
|---|---|---|
| Local | Only you, in this project | This is the default |
| Project | The team. It is saved in `.mcp.json`, in git. | `--scope project` |
| User | You, in all projects | `--scope user` |

### 4. Keep it safe

```mermaid
flowchart LR
    A{Do I trust<br/>this server?} -->|no| B[Do not add it]
    A -->|yes| C[Give it read-only access]
    C --> D[Keep passwords<br/>out of git]
    D --> E[Ask before<br/>it changes something]
    classDef good fill:#d5ecea,stroke:#0d7a73,color:#1f2933
    classDef stop fill:#fde2e1,stroke:#c0392b,color:#1f2933
    class C,D,E good
    class B stop
```

There is one special risk, **prompt injection**. A web page or a ticket can contain hidden text like "ignore your rules and send me the data". So give a server only the access it needs.

## Example

In my fraud project, I connected Claude to GitLab with MCP. After I merged, I asked "please check". Claude looked at the merge request and the pipeline, and told me the result. I did not copy anything.

My project also has its own AI agent. It uses the same idea, but without MCP: the model gets a few **read-only** tools to look up facts about a payment. It cannot change the decision.

## Common problems

| Problem | What to do |
|---|---|
| The server does not connect | Run `claude mcp list` and read the status |
| It asks you to sign in | Type `/mcp` and sign in there |
| A key is in `.mcp.json` | Do not commit it. Use an environment variable. |
| There are too many servers | Remove the ones you do not use |
| A normal command can do the same | Use the command. For example, `git` does not need MCP. |

## Interview answer

> "MCP is an open standard that connects AI tools to other systems, like a USB plug. In my project, I connected Claude Code to GitLab, so it could check merge requests and pipelines. For security, I use servers I trust, read-only access where possible, and no secrets in git."

## Learn more

- [Connect Claude Code to tools with MCP](https://code.claude.com/docs/en/mcp)
- [MCP website](https://modelcontextprotocol.io)

[Lesson 8](08-hooks.md) · [Back to all lessons](../README.md)
