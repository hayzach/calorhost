"""Profile repository interface and SQLAlchemy implementation."""

from typing import Protocol

from sqlalchemy.orm import Session

from ..food.orm_models import UserRow
from .domain import ProfileNotFoundError, ProfileSettings


class ProfileRepository(Protocol):
    """Persistence operations used by profile services."""

    def get_profile_settings(self, user_id: str) -> ProfileSettings | None:
        """Return a user's profile settings when the user exists."""
        ...

    def save_profile_settings(
        self,
        user_id: str,
        settings: ProfileSettings,
    ) -> ProfileSettings:
        """Persist a user's profile settings."""
        ...


class SqlAlchemyProfileRepository(ProfileRepository):
    """SQLAlchemy-backed profile persistence."""

    def __init__(self, session: Session) -> None:
        """Create a repository using the supplied session."""
        self._session = session

    def get_profile_settings(self, user_id: str) -> ProfileSettings | None:
        """Return a user's profile settings when the user exists."""
        user = self._session.get(UserRow, user_id)
        if user is None:
            return None
        return ProfileSettings(weight_display_unit=user.weight_display_unit, timezone=user.timezone)

    def save_profile_settings(
        self,
        user_id: str,
        settings: ProfileSettings,
    ) -> ProfileSettings:
        """Persist a user's profile settings."""
        user = self._session.get(UserRow, user_id)
        if user is None:
            raise ProfileNotFoundError(user_id)

        user.weight_display_unit = settings.weight_display_unit
        user.timezone = settings.timezone
        self._session.commit()
        return ProfileSettings(weight_display_unit=user.weight_display_unit, timezone=user.timezone)
