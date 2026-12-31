# Architecture

## Current prototype
```mermaid
flowchart TD
  A[Farmer photo and observations] --> B[Rule-based illustrative assessment]
  B --> C{Demo connection}
  C -->|Offline| D[In-memory saved case]
  D -->|Simulated sending| E[Officer queue]
  C -->|Online| E
  E --> F[Simulated officer review]
  F --> G[Farmer sees feedback]
  F --> H[Review comparison and consented candidate view]
  E --> I[Reported sightings dashboard]
```
All operations run within the same browser session. The photograph is previewed, not analysed. No network transport, persistence, authentication or retraining is present.

## Proposed production architecture
```mermaid
flowchart TD
  A[Farmer report and optional consent] --> B[Local draft and photo]
  B --> C[Validated image classifier]
  C --> D[Preliminary identity or uncertainty]
  D --> E[Authenticated case API and storage]
  E --> F[Prioritised specialist review]
  F --> G[Reviewed feedback to farmer]
  F --> H{Consent and quality review}
  H -->|Approved labelled records| I[Curated training dataset]
  I --> J[Controlled training and independent validation]
  J --> K[Approved model release]
  K --> C
  E --> L[Aggregated sighting trends]
```
The proposed on-device implementation is subject to model-size and device feasibility testing; the operational design uses durable storage and actual synchronisation. Unreviewed reports are not verified pest occurrences.
