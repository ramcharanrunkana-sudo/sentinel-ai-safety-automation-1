# Architecture

```text
CLI (main.py)
    |
    v
SafetyAnalyzer
    |
    +--> Prompt-injection detector
    +--> High-risk-request detector
    +--> Privacy-signal detector
    |
    v
SafetyResult (risk, score, reasons)
    |
    v
JSON + Markdown report exporter
```

Detectors are independent functions. `SafetyAnalyzer` combines their signals using documented weights. `SafetyResult` is the output contract. The reporter creates machine-readable and human-readable reports.

The score is a sum of unique matched-signal weights, capped at 100:
- 0–14 LOW
- 15–44 MEDIUM
- 45–100 HIGH

These prototype thresholds must be calibrated against a labeled evaluation set.
