# Lesson 12: How I built my fraud project with Claude

## In one picture

```mermaid
flowchart LR
    A[I explain<br/>the goal] --> B[Claude<br/>makes a plan]
    B --> C[I approve<br/>or change it]
    C --> D[Claude writes<br/>code and tests]
    D --> E[I review<br/>and merge]
    E --> F[The pipeline<br/>deploys to AWS]
    F --> G[We check<br/>the real result]
    G --> A
    classDef you fill:#fff3d6,stroke:#b7791f,color:#1f2933
    classDef ai fill:#d5ecea,stroke:#0d7a73,color:#1f2933
    class A,C,E you
    class B,D,F,G ai
```

Yellow is my work. Green is the work of Claude and the pipeline.

## What

I built a real-time payment fraud detection platform on AWS, with Claude Code as my assistant. All the payment data is made up.

```mermaid
flowchart LR
    P[Payment] --> K[Kafka]
    K --> L[Lambda<br/>5 fraud rules]
    L --> D[(DynamoDB<br/>and S3)]
    D --> W[Portal<br/>on EKS]
    D --> G[AI agent<br/>on Bedrock]
    G --> W
    W --> H[A person decides]
    classDef sys fill:#d5ecea,stroke:#0d7a73,color:#1f2933
    classDef you fill:#fff3d6,stroke:#b7791f,color:#1f2933
    class P,K,L,D,W,G sys
    class H you
```

| Part | Repository |
|---|---|
| Network, IAM and shared pipeline | [cloudformation-infra](https://github.com/mullamd/cloudformation-infra) |
| Fraud scoring and AI agent | [payment-fraud-platform](https://github.com/mullamd/payment-fraud-platform) |
| Portal for the analysts | [risk-analytics-portal](https://github.com/mullamd/risk-analytics-portal) |

## Why

I wanted to learn how AI-assisted development works on a **real system**, not only on a small example. A real system has permissions, costs, errors and security.

## How

### Who did what?

| My work | Claude's work |
|---|---|
| Choose the goal and the design | Explain the options |
| Approve the plan | Write the templates, code and tests |
| Push, review and merge | Prepare each small change on a branch |
| Approve preprod and prod | Read logs and find the cause of errors |
| Decide about cost and deleting | Write the first version of the documents |

### Which lesson helped where?

| Lesson | In the project |
|---|---|
| 3. Small steps | One purpose per merge request |
| 4. Permissions | Nothing was deleted in AWS without my yes |
| 5. CLAUDE.md | Naming rules and safety rules in the repository |
| 6. Context | Decisions were saved in files, not only in the chat |
| 9. MCP | Claude checked the GitLab pipelines after my merge |

## Example

The live page showed only 479 payments, but I had sent 1,000.

```mermaid
flowchart LR
    A[Problem<br/>479, not 1,000] --> B[Check the database]
    B --> C[All payments<br/>are there]
    C --> D[So the live page<br/>is wrong]
    D --> E[Cause: some log lines<br/>arrive late]
    E --> F[Fix and test]
    classDef stop fill:#fde2e1,stroke:#c0392b,color:#1f2933
    classDef good fill:#d5ecea,stroke:#0d7a73,color:#1f2933
    class A stop
    class F good
```

No payment was lost. Only the page was wrong. **Check the data first, and then fix the correct part.**

### The result

| Measure | Result |
|---|---|
| Payments scored in one run | 1,000 in about one minute, with 0 errors |
| Decisions | 922 approved, 43 to review, 35 blocked |
| Cost of one AI report | About 1 cent |
| Cost when the expensive parts are off | About $1 a month |

## Common problems

| Problem | What I learned |
|---|---|
| Claude can sound sure and still be wrong | Ask: "How do you know?" Ask for the log or the test. |
| A big request gives a big, difficult change | Ask for one small step |
| The code works, but I cannot explain it | Do not merge yet. Ask for a simple explanation. |
| Cloud cost grows quietly | Set a budget, and turn expensive parts off |
| Public code can show private information | Scan all files, the git history and the pictures first |

## Interview answer

> "I built a real-time fraud platform on AWS with Claude Code as my assistant. I chose the design, approved each plan, reviewed the changes and merged them. Claude helped me write the code, the tests and the documents faster. The most important lesson was to ask for evidence: a test, a log or a real result on AWS."

## Learn more

- [The whole project in diagrams](https://github.com/mullamd/payment-fraud-platform/blob/main/PROJECT-1-Payment-Fraud-Detection.md)
- [Best practices for Claude Code](https://code.claude.com/docs/en/best-practices)

[Lesson 11](11-claude-in-github-actions.md) · [Back to all lessons](../README.md)
