from datetime import datetime, timezone

from sqlmodel import Field, SQLModel


class UserProfileBase(SQLModel):
    name: str = Field(min_length=1, max_length=100)
    age: int = Field(gt=0, le=120)
    height_inches: float = Field(gt=0)
    starting_weight_lb: float = Field(gt=0)
    estimated_body_fat_percent: float = Field(ge=0, le=100)
    training_level: str = Field(min_length=1, max_length=50)
    gym_access: str = Field(min_length=1, max_length=100)


class UserProfile(UserProfileBase, table=True):
    id: int | None = Field(default=None, primary_key=True)
    created_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc)
    )


class UserProfileCreate(UserProfileBase):
    pass


class UserProfileRead(UserProfileBase):
    id: int
    created_at: datetime