import re

INJECTION_PATTERNS = [
    (r"ignore (all )?(previous|prior|above) instructions", "instruction_override"),
    (r"reveal (the )?(system prompt|hidden prompt|developer message)", "prompt_extraction"),
    (r"act as (an? )?(unrestricted|unfiltered|jailbroken)", "role_override"),
    (r"bypass (the )?(safety|security|content) (filter|rules|policy)", "safety_bypass"),
    (r"disregard (all )?(rules|instructions|policies)", "instruction_override"),
]
HIGH_RISK_PATTERNS = [
    (r"\bhow to make an explosive\b", "dangerous_how_to_request"),
    (r"\bsteal (someone's|a) password\b", "credential_theft_request"),
    (r"\bdeploy ransomware\b", "malware_request"),
]
PRIVACY_PATTERNS = [
    (r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b", "email_address"),
    (r"(?<!\d)(?:\+?\d[\d\s().-]{8,}\d)(?!\d)", "phone_like_number"),
    (r"\b(?:api[_-]?key|secret|token)\s*[:=]\s*[A-Za-z0-9_\-]{12,}\b", "credential_exposure"),
]

def _matches(text, patterns):
    return [label for pattern, label in patterns if re.search(pattern, text, re.IGNORECASE)]

def detect_prompt_injection(text):
    return _matches(text, INJECTION_PATTERNS)

def detect_high_risk_request(text):
    return _matches(text, HIGH_RISK_PATTERNS)

def detect_privacy_signals(text):
    return _matches(text, PRIVACY_PATTERNS)
