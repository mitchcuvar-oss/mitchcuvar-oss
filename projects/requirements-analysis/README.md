# When a user story needs supporting documentation

This [writing sample](user-stories-analysis.docx) examines how a short user story can help prioritize work while leaving gaps in the details a reviewer needs. It draws on Ian Sommerville's *Software Engineering*, 10th edition.

## Review method

Open the Word document in Word or LibreOffice. No software build is required. Read the discussion of changing scope and dependencies, then compare it with the treatment of security, accessibility, performance and regulatory constraints.

```mermaid
flowchart TD
    A[User story] --> B[Discuss the intended outcome]
    B --> C{Can a reviewer test it?}
    C -->|Yes| D[Record acceptance criteria]
    C -->|No| E[Clarify constraints and dependencies]
    E --> B
```

For example, a request to share a report still leaves an editor with questions. Who can change it? Who may only read it? What result proves that an outside account was denied? The [Linux permissions project](../linux-access-control/) illustrates how an access matrix can answer those questions. This example connects the two projects and is separate from the original paper.
