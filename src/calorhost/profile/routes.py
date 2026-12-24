"""HTTP routes for profile pages."""

from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse

from ..templates import templates

router = APIRouter(prefix="/profile", tags=["profile"])


@router.get("", response_class=HTMLResponse)
def get_profile(request: Request) -> HTMLResponse:
    """Render the profile page."""
    return templates.TemplateResponse(request=request, name="profile.html")
