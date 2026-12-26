"""Profile-domain values and validation errors."""

from collections.abc import Mapping
from dataclasses import dataclass

WEIGHT_UNIT_OPTIONS = (("kg", "kg"), ("lbs", "lb"))
WEIGHT_UNIT_VALUES = frozenset(value for value, _ in WEIGHT_UNIT_OPTIONS)
TIMEZONE_OPTIONS = (
    ("Australia/Melbourne", "Australia/Melbourne"),
    ("UTC", "UTC"),
    ("America/New_York", "America/New_York"),
    ("Europe/London", "Europe/London"),
    ("Asia/Tokyo", "Asia/Tokyo"),
)
TIMEZONE_VALUES = frozenset(value for value, _ in TIMEZONE_OPTIONS)


@dataclass(frozen=True)
class ProfileSettings:
    """User settings displayed and edited on the profile page."""

    weight_display_unit: str
    timezone: str


class ProfileNotFoundError(LookupError):
    """Raised when a profile does not exist."""

    def __init__(self, user_id: str) -> None:
        """Create an error for a missing profile."""
        self.user_id = user_id
        super().__init__(f"Profile for user {user_id!r} was not found.")


class ProfileSettingsValidationError(ValueError):
    """Raised when profile settings contain unsupported values."""

    def __init__(self, field_errors: Mapping[str, str]) -> None:
        """Create a validation error with field-specific messages."""
        self.field_errors = dict(field_errors)
        super().__init__("The profile settings are invalid.")
