"""Application operations for user profiles."""

from .domain import (
    TIMEZONE_VALUES,
    WEIGHT_UNIT_VALUES,
    ProfileNotFoundError,
    ProfileSettings,
    ProfileSettingsValidationError,
)
from .repository import ProfileRepository


class ProfileService:
    """Retrieve and update profile settings."""

    def __init__(self, repository: ProfileRepository, user_id: str) -> None:
        """Create a service for one user's profile."""
        self._repository = repository
        self._user_id = user_id

    def get_profile_settings(self) -> ProfileSettings:
        """Return the configured user's profile settings."""
        settings = self._repository.get_profile_settings(self._user_id)
        if settings is None:
            raise ProfileNotFoundError(self._user_id)
        return settings

    def update_profile_settings(self, settings: ProfileSettings) -> ProfileSettings:
        """Validate and save profile settings."""
        field_errors: dict[str, str] = {}
        if settings.weight_display_unit not in WEIGHT_UNIT_VALUES:
            field_errors["weight_display_unit"] = "Choose kg or lb."
        if settings.timezone not in TIMEZONE_VALUES:
            field_errors["timezone"] = "Choose a supported time zone."
        if field_errors:
            raise ProfileSettingsValidationError(field_errors)

        return self._repository.save_profile_settings(self._user_id, settings)
