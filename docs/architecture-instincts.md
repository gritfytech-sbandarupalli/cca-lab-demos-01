# Architecture Instincts to Build

A great Claude architect is not just good at prompts. They know how to decompose systems.

## 1. Always separate planes

| Plane | Ask |
|---|---|
| Control plane | Who creates/configures the resource? |
| Data plane | What data moves and where? |
| Identity plane | Who/what authenticates? |
| Network plane | What path does traffic take? |
| Observability plane | How do we know it works? |
| Governance plane | What policy enforces it? |

## 2. Build matrices, not paragraphs

For enterprise architecture, tables force clarity:
- flow matrix
- DNS matrix
- RBAC matrix
- risk matrix
- cost matrix
- implementation backlog

## 3. Ask for failure modes

Every design should answer:
- What breaks if DNS fails?
- What breaks if private endpoint approval is delayed?
- What breaks if identity token acquisition fails?
- What breaks during regional outage?
- What does the operator do at 2 AM?

## 4. Learn to use Claude as a review board

Instead of one answer, ask for specialist reviews:
- platform
- security
- network
- data
- FinOps
- operations

Then synthesize.
