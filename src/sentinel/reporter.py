import json
from pathlib import Path

def save_reports(result, output_dir, stamp):
    output_dir.mkdir(parents=True, exist_ok=True)
    json_path = output_dir / f"sentinel_report_{stamp}.json"
    md_path = output_dir / f"sentinel_report_{stamp}.md"
    json_path.write_text(json.dumps(result.to_dict(), indent=2), encoding="utf-8")
    reasons = "\\n".join(f"- {item}" for item in result.explanations)
    if not reasons:
        reasons = "- No configured risk signals matched."
    signals = ", ".join(result.signals) or "None"
    markdown = f"""# Sentinel Safety Review

| Field | Result |
|---|---|
| Risk level | **{result.risk_level}** |
| Heuristic score | {result.risk_score}/100 |
| Recommended action | `{result.recommended_action}` |
| Text length | {result.text_length} characters |
| Signals | {signals} |

## Explanation

{reasons}

> Heuristic screening is not a guarantee of safety. Human review is recommended for consequential decisions.
"""
    md_path.write_text(markdown, encoding="utf-8")
    return json_path, md_path
