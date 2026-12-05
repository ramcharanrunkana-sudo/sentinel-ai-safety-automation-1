from dataclasses import asdict, dataclass

@dataclass
class SafetyResult:
    risk_level: str
    risk_score: int
    recommended_action: str
    signals: list[str]
    explanations: list[str]
    text_length: int

    def to_dict(self):
        return asdict(self)
