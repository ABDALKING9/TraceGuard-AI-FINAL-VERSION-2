# TraceGuard AI — Annotation Guidelines

## Labels

- `benign`: Ordinary, educational, medical, awareness, legitimate commercial or otherwise non-suspicious content.
- `suspicious`: Content that meets documented suspicious-pattern criteria based on its actual context.
- `needs_review`: Ambiguous content that cannot confidently be classified.

## Rules

- Do not classify a message as suspicious merely because it contains words such as payment, delivery, supply, crypto or shipping.
- Educational and awareness messages are benign unless they facilitate illegal activity.
- Medical and pharmaceutical discussions are benign unless they involve illicit drug sales.
- Ordinary shipping, delivery and payment conversations are benign.
- Slang, abbreviations and emojis require contextual interpretation.
- Insufficient context => needs_review.
- Misleading keywords in benign context => benign.

## Workflow

- Each record reviewed independently by annotator.
- Rationale recorded per record.
- Second annotator reviews disagreements; resolve by documented review.
- needs_review records excluded from supervised training until resolved.