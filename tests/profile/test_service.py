"""Tests for profile application operations."""

import pytest

from calorhost.profile.domain import ProfileNotFoundError, ProfileSettings, ProfileSettingsValidationError
from calorhost.profile.repository import ProfileRepository
from calorhost.profile.service import ProfileService


class InMemoryProfileRepository:
    """Store profile settings for service tests."""

    def __init__(self, settings: ProfileSettings | None) -> None:
        """Create a repository with optional existing profile settings."""
        self.settings = settings

    def get_profile_settings(self, user_id: str) -> ProfileSettings | None:
        """Return the configured profile settings."""
        return self.settings

    def save_profile_settings(
        self,
        user_id: str,
        settings: ProfileSettings,
    ) -> ProfileSettings:
        """Update settings for an existing profile."""
        if self.settings is None:
            raise ProfileNotFoundError(user_id)
        self.settings = settings
        return settings


def test_service_updates_profile_settings() -> None:
    """Save valid settings for the configured profile."""
    repository: ProfileRepository = InMemoryProfileRepository(ProfileSettings("kg", "UTC"))
    service = ProfileService(repository, "user-1")

    settings = service.update_profile_settings(ProfileSettings("lbs", "Asia/Tokyo"))

    assert settings == ProfileSettings("lbs", "Asia/Tokyo")


def test_service_rejects_invalid_settings_without_saving() -> None:
    """Reject unsupported settings and leave the repository unchanged."""
    original_settings = ProfileSettings("kg", "UTC")
    repository = InMemoryProfileRepository(original_settings)
    service = ProfileService(repository, "user-1")

    with pytest.raises(ProfileSettingsValidationError) as error:
        service.update_profile_settings(ProfileSettings("stones", "Mars/Olympus"))

    assert error.value.field_errors == {
        "weight_display_unit": "Choose kg or lb.",
        "timezone": "Choose a supported time zone.",
    }
    assert repository.settings == original_settings


def test_service_raises_when_profile_does_not_exist() -> None:
    """Report a missing profile when reading or updating settings."""
    service = ProfileService(InMemoryProfileRepository(None), "user-1")

    with pytest.raises(ProfileNotFoundError):
        service.get_profile_settings()
    with pytest.raises(ProfileNotFoundError):
        service.update_profile_settings(ProfileSettings("kg", "UTC"))
