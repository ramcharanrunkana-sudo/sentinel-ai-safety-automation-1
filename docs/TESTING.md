# Testing Plan

Run `python -m pytest -q`.

Current tests cover instruction override, prompt extraction, email-like privacy signals, normal text, high-risk classification, and explainable results.

For stronger evaluation, create a labeled CSV with columns:
`case_id,input_text,expected_label,actual_label,notes`

Include benign, adversarial, privacy-containing, ambiguous, and multilingual cases. Review false positives and false negatives. Report precision and recall only after measuring them on the labeled set.
