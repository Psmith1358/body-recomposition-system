from contextlib import asynccontextmanager
from typing import Annotated

from fastapi import Depends, FastAPI, HTTPException, status
from sqlmodel import Session, select

from database import create_database_and_tables, get_session
from models import UserProfile, UserProfileCreate, UserProfileRead


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Create database tables when the application starts."""
    create_database_and_tables()
    yield


app = FastAPI(
    title="Body Recomposition System API",
    description=(
        "API for tracking body composition, training, nutrition, "
        "recovery, and progress."
    ),
    version="0.1.0",
    lifespan=lifespan,
)


SessionDependency = Annotated[Session, Depends(get_session)]


@app.get("/")
def health_check() -> dict[str, str]:
    """Confirm that the API is running."""
    return {
        "status": "running",
        "application": "Body Recomposition System",
    }


@app.post(
    "/profile",
    response_model=UserProfileRead,
    status_code=status.HTTP_201_CREATED,
)
def create_profile(
    profile_data: UserProfileCreate,
    session: SessionDependency,
) -> UserProfile:
    """Create the user's initial profile."""
    existing_profile = session.exec(select(UserProfile)).first()

    if existing_profile:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="A profile already exists.",
        )

    profile = UserProfile.model_validate(profile_data)

    session.add(profile)
    session.commit()
    session.refresh(profile)

    return profile


@app.get(
    "/profile",
    response_model=UserProfileRead,
)
def get_profile(
    session: SessionDependency,
) -> UserProfile:
    """Return the saved user profile."""
    profile = session.exec(select(UserProfile)).first()

    if not profile:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="No profile has been created.",
        )

    return profile