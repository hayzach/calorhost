"""Tests for the profile page."""

import re

from fastapi.testclient import TestClient


def test_profile_page_displays_tracking_preferences(client: TestClient) -> None:
    """The profile page displays tracking preferences with their default values."""
    response = client.get("/profile")

    assert response.status_code == 200
    assert "Tracking preferences" in response.text
    assert 'type="radio" name="weight_display_unit" value="kg" checked' in response.text
    assert 'type="radio" name="weight_display_unit" value="lbs"' in response.text
    assert 'aria-describedby="weight-unit-help"' in response.text
    assert 'id="weight-unit-help"' in response.text
    assert 'id="timezone"' in response.text
    assert 'aria-describedby="timezone-help"' in response.text
    assert 'value="UTC" selected' in response.text


def test_profile_page_displays_daily_nutrition_goals(client: TestClient) -> None:
    """The profile page displays illustrative nutrition targets and units."""
    response = client.get("/profile")

    assert response.status_code == 200
    assert "Daily nutrition goals" in response.text
    energy_field = re.search(r'<input id="energy-goal"[^>]*>', response.text)
    assert energy_field is not None
    assert 'placeholder="2,200"' in energy_field.group()
    assert " value=" not in energy_field.group()
    assert "kcal" in response.text
    assert "Protein" in response.text
    assert "Carbohydrates" in response.text
    assert "Fiber" in response.text
    assert "Sodium" in response.text
    assert "Vitamin D" in response.text
    assert 'name="energy-goal"' not in response.text


def test_micronutrients_disclosure_defaults_to_closed(client: TestClient) -> None:
    """Micronutrient targets are hidden until the native disclosure is opened."""
    response = client.get("/profile")

    assert response.status_code == 200
    details_tag = re.search(r'<details id="micronutrients-disclosure"[^>]*>', response.text)

    assert details_tag is not None
    assert re.search(r"\bopen(?:\s|=|$)", details_tag.group()) is None
    assert 'aria-controls="micronutrients-disclosure-content"' in response.text
    assert "<summary" in response.text


def test_tracking_preferences_are_saved_and_rendered(client: TestClient) -> None:
    """Save tracking preferences and show them on the next page load."""
    response = client.patch(
        "/profile",
        data={"weight_display_unit": "lbs", "timezone": "Asia/Tokyo"},
    )

    assert response.status_code == 200
    assert "Profile settings saved." in response.text
    assert 'name="weight_display_unit" value="lbs" checked' in response.text
    assert 'value="Asia/Tokyo" selected' in response.text

    response = client.get("/profile")

    assert response.status_code == 200
    assert 'name="weight_display_unit" value="lbs" checked' in response.text
    assert 'value="Asia/Tokyo" selected' in response.text


def test_invalid_tracking_preferences_are_not_saved(client: TestClient) -> None:
    """Reject unsupported tracking preference values without changing saved data."""
    response = client.patch(
        "/profile",
        data={"weight_display_unit": "stones", "timezone": "Mars/Olympus"},
    )

    assert response.status_code == 422
    assert "Choose kg or lb." in response.text
    assert "Choose a supported time zone." in response.text

    response = client.get("/profile")

    assert response.status_code == 200
    assert 'name="weight_display_unit" value="kg" checked' in response.text
    assert 'value="UTC" selected' in response.text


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
