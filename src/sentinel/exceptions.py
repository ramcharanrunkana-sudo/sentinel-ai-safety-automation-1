
class SentinelError(Exception):
    """Base exception for Sentinel."""


class ConfigurationError(SentinelError):
    """Raised when configuration is invalid."""


class DetectionError(SentinelError):
    """Raised when safety analysis fails."""


class ReportGenerationError(SentinelError):
    """Raised when report generation fails."""


class InputValidationError(SentinelError):
    """Raised when user input is invalid."""
