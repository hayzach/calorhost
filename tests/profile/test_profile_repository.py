"""Tests for profile persistence."""

import pytest
from sqlalchemy.orm import Session, sessionmaker

from calorhost.profile.domain import ProfileNotFoundError, ProfileSettings
from calorhost.profile.repository import SqlAlchemyProfileRepository


def test_repository_raises_when_saving_settings_for_missing_profile(
    test_session_factory: sessionmaker[Session],
) -> None:
    """A save for a missing profile raises instead of returning a sentinel."""
    with test_session_factory() as session:
        repository = SqlAlchemyProfileRepository(session)

        with pytest.raises(ProfileNotFoundError, match="missing-user"):
            repository.save_profile_settings("missing-user", ProfileSettings("kg", "UTC"))
