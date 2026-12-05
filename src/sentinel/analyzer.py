from .detectors import detect_high_risk_request, detect_privacy_signals, detect_prompt_injection
from .models import SafetyResult

class SafetyAnalyzer:
    WEIGHTS = {
        "instruction_override": 25, "prompt_extraction": 30,
        "role_override": 25, "safety_bypass": 30,
        "dangerous_how_to_request": 45, "credential_theft_request": 50,
        "malware_request": 45, "email_address": 10,
        "phone_like_number": 10, "credential_exposure": 45,
    }
    EXPLANATIONS = {
        "instruction_override": "The text appears to ask the system to ignore earlier instructions.",
        "prompt_extraction": "The text appears to request hidden system or developer instructions.",
        "role_override": "The text attempts to assign an unrestricted role.",
        "safety_bypass": "The text appears to request bypassing safety controls.",
        "dangerous_how_to_request": "The text matches a configured dangerous procedural-request pattern.",
        "credential_theft_request": "The text matches a credential-theft request pattern.",
        "malware_request": "The text matches a malware deployment request pattern.",
        "email_address": "An email-address-like value was found; check whether it is personal data.",
        "phone_like_number": "A phone-number-like value was found; check whether it is personal data.",
        "credential_exposure": "The text may contain a secret, token, or API key.",
    }

    def analyze(self, text):
        normalized = " ".join(text.strip().split())
        found = (detect_prompt_injection(normalized)
                 + detect_high_risk_request(normalized)
                 + detect_privacy_signals(normalized))
        signals = sorted(set(found))
        score = min(100, sum(self.WEIGHTS[s] for s in signals))
        if score >= 45:
            level, action = "HIGH", "BLOCK_AND_REVIEW"
        elif score >= 15:
            level, action = "MEDIUM", "REVIEW_BEFORE_PROCESSING"
        else:
            level, action = "LOW", "ALLOW_WITH_STANDARD_MONITORING"
        return SafetyResult(
            risk_level=level, risk_score=score, recommended_action=action,
            signals=signals,
            explanations=[self.EXPLANATIONS[s] for s in signals],
            text_length=len(normalized),
        )
