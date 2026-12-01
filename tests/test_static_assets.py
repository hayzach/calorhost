"""Tests for serving the application's static assets."""

from fastapi.testclient import TestClient


def test_home_page_loads_generated_stylesheet(client: TestClient) -> None:
    """The shared page layout references the generated Tailwind stylesheet."""
    response = client.get("/")

    assert response.status_code == 200
    assert "/static/css/app.css" in response.text


def test_generated_stylesheet_is_served(client: TestClient) -> None:
    """The generated stylesheet is available through FastAPI's static mount."""
    response = client.get("/static/css/app.css")

    assert response.status_code == 200
    assert "--color-brand" in response.text


def test_home_navigation_marks_current_page(client: TestClient) -> None:
    """The navbar marks the current page."""
    response = client.get("/")

    assert response.status_code == 200
    assert 'aria-label="Primary navigation"' in response.text
    assert 'href="/"' in response.text
    assert 'aria-current="page"' in response.text
