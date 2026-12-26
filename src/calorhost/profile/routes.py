"""HTTP routes for the profile page."""

from collections.abc import Mapping
from typing import Annotated, TypedDict

from fastapi import APIRouter, Depends, HTTPException, Request
from fastapi.responses import HTMLResponse
from sqlalchemy.orm import Session

from ..app_config import AppConfig
from ..db import get_session
from ..templates import templates
from .domain import (
    TIMEZONE_OPTIONS,
    WEIGHT_UNIT_OPTIONS,
    ProfileNotFoundError,
    ProfileSettings,
    ProfileSettingsValidationError,
)
from .repository import SqlAlchemyProfileRepository
from .service import ProfileService

router = APIRouter(prefix="/profile", tags=["profile"])
app_config = AppConfig()


class ProfileFormTemplateContext(TypedDict):
    """Template values for the profile form."""

    field_errors: Mapping[str, str]
    profile_settings: ProfileSettings
    success_message: str | None
    timezones: tuple[tuple[str, str], ...]
    weight_units: tuple[tuple[str, str], ...]


def get_profile_service(session: Annotated[Session, Depends(get_session)]) -> ProfileService:
    """Build a service for the single configured user."""
    return ProfileService(SqlAlchemyProfileRepository(session), app_config.default_user_id)


@router.get("", response_class=HTMLResponse)
def get_profile(request: Request, service: Annotated[ProfileService, Depends(get_profile_service)]) -> HTMLResponse:
    """Render the profile page."""
    try:
        profile_settings = service.get_profile_settings()
    except ProfileNotFoundError as error:
        raise HTTPException(status_code=404, detail=str(error)) from error

    context: ProfileFormTemplateContext = {
        "field_errors": {},
        "profile_settings": profile_settings,
        "success_message": None,
        "timezones": TIMEZONE_OPTIONS,
        "weight_units": WEIGHT_UNIT_OPTIONS,
    }
    return templates.TemplateResponse(
        request=request,
        name="profile/index.html",
        context=dict(context),
    )


@router.patch("", response_class=HTMLResponse)
async def update_profile(
    request: Request,
    service: Annotated[ProfileService, Depends(get_profile_service)],
) -> HTMLResponse:
    """Save the profile's settings."""
    form_data = await request.form()
    weight_unit_value = form_data.get("weight_display_unit")
    timezone_value = form_data.get("timezone")
    weight_unit = weight_unit_value if isinstance(weight_unit_value, str) else ""
    timezone = timezone_value if isinstance(timezone_value, str) else ""
    profile_settings = ProfileSettings(weight_display_unit=weight_unit, timezone=timezone)

    try:
        saved_settings = service.update_profile_settings(profile_settings)
    except ProfileSettingsValidationError as error:
        error_context: ProfileFormTemplateContext = {
            "field_errors": error.field_errors,
            "profile_settings": profile_settings,
            "success_message": None,
            "timezones": TIMEZONE_OPTIONS,
            "weight_units": WEIGHT_UNIT_OPTIONS,
        }
        return templates.TemplateResponse(
            request=request,
            name="profile/form.html",
            context=dict(error_context),
            status_code=422,
        )
    except ProfileNotFoundError as error:
        raise HTTPException(status_code=404, detail=str(error)) from error

    success_context: ProfileFormTemplateContext = {
        "field_errors": {},
        "profile_settings": saved_settings,
        "success_message": "Profile settings saved.",
        "timezones": TIMEZONE_OPTIONS,
        "weight_units": WEIGHT_UNIT_OPTIONS,
    }
    return templates.TemplateResponse(
        request=request,
        name="profile/form.html",
        context=dict(success_context),
    )
