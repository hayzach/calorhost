"""Tests for the profile page."""

import re

from fastapi.testclient import TestClient


def test_profile_page_displays_tracking_preferences(client: TestClient) -> None:
    """The profile page displays the designed tracking preference controls."""
    response = client.get("/profile")

    assert response.status_code == 200
    assert "Your profile" in response.text
    assert "Tracking preferences" in response.text
    assert "Applies to weight entries. You can override a unit per entry." in response.text
    assert 'id="weight-unit-help"' in response.text
    assert 'type="radio" name="weight_unit" value="kg" checked' in response.text
    assert 'aria-describedby="weight-unit-help"' in response.text
    assert 'type="radio" name="weight_unit" value="lbs"' in response.text
    assert 'id="timezone"' in response.text
    assert 'aria-describedby="timezone-help"' in response.text
    assert 'value="Australia/Melbourne" selected' in response.text


def test_profile_nav_link_is_enabled_and_active_on_profile(client: TestClient) -> None:
    """The Profile navbar link opens the profile page and is marked current."""
    response = client.get("/profile")

    profile_link = re.search(r'<a\s+href="/profile"(.*?)</a>', response.text, re.DOTALL)

    assert response.status_code == 200
    assert profile_link is not None
    assert 'aria-current="page"' in profile_link.group(1)
    assert 'aria-disabled="true"' not in profile_link.group(1)


def test_profile_nav_link_is_not_active_on_home(client: TestClient) -> None:
    """The Profile navbar link is not marked current on the home page."""
    response = client.get("/")

    profile_link = re.search(r'<a\s+href="/profile"(.*?)</a>', response.text, re.DOTALL)

    assert response.status_code == 200
    assert profile_link is not None
    assert 'aria-current="page"' not in profile_link.group(1)
