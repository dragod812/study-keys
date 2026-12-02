# Diagram patterns

Adapt these to the source. The request/result example is illustrative; it is not
a claim about the system being explained. Names and step numbers agree across
the first two pictures. Dependency/ownership diagrams need relationship labels,
not invented event numbers.

**Figure 1 — Which components participate, and where?**

```mermaid
flowchart TB
  client["Client"]
  subgraph service["Service boundary"]
    api["API"]
    worker["Worker"]
  end
  client -->|"1. Submit task"| api
  api -->|"2. Execute task"| worker
  worker -->|"3. Return result"| api
  api -->|"4. Return result"| client
```

Read it as: the API is the boundary the client sees; the worker is internal.
Numbers indicate this example's interactions, not the identities of components.

**Figure 2 — What happens after the client submits?**

```mermaid
sequenceDiagram
  participant C as Client
  participant A as API
  participant W as Worker
  C->>A: 1. Submit task 42
  A->>W: 2. Execute task 42
  alt Worker succeeds
    W-->>A: 3. Result for task 42
    A-->>C: 4. Return result
  else Worker fails
    W-->>A: 3. Failure for task 42
    A-->>C: 4. Return explicit error
  end
```

Read it as: both outcomes are explicit; submission is not proof of completion.
Here solid arrows are requests and dashed arrows are returns.

**Figure 3 — How does the task's lifecycle change?**

```mermaid
stateDiagram-v2
  [*] --> Queued: submit
  Queued --> Running: worker accepts
  Running --> Succeeded: result persisted
  Running --> Failed: attempts exhausted
  Failed --> Queued: explicit retry
  Succeeded --> [*]: report completion
```

Read it as: retries return to a real prior state; failure is not silently success.
Confirm actual retry policy and durability before using this for a real system.

**Figure 4 — Which class owns the task and exposes its behavior?**

```mermaid
classDiagram
  class Task {
    +String id
    +TaskState state
    +complete(result)
    +fail(reason)
  }
  class TaskRepository {
    +save(task)
    +find(id) Task
  }
  TaskRepository "1" --> "0..*" Task : stores
```

Read it as: a repository stores many tasks; no execution order follows from
that relationship. For real code replace these illustrative members with the
actual definitions, then add a call sequence if explaining an execution path.

Sequence tips: use explicit message numbers rather than a second numbering
column; avoid semicolons/hash characters in message text and quote literals
using Mermaid entities when needed. Keep protocol state, ownership and process
boundaries distinct instead of putting all three into one overloaded graph.

**Figure 5 — What happens when a task cannot complete?**

```mermaid
flowchart TB
  check{"Task completed?"}
  check -->|Yes| success["Success · Return result"]
  check -->|No| failure["Failure · Report error"]
  classDef good fill:#dcfce7,stroke:#166534,color:#14532d
  classDef bad fill:#fee2e2,stroke:#b91c1c,color:#7f1d1d
  class success good
  class failure bad
```

The green and red mark outcomes. The branch and outcome labels carry the same
information in grayscale. For a distinct warning state, use a pale orange
fill with a dark border and label it explicitly.
