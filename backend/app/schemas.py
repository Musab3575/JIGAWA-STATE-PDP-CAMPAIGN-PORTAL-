from datetime import datetime
from pydantic import BaseModel, EmailStr, Field


class LoginRequest(BaseModel):
    email: EmailStr
    password: str = Field(min_length=8)


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"


class UserOut(BaseModel):
    id: int
    name: str
    email: str
    role: str
    is_active: bool
    model_config = {"from_attributes": True}


class CouncilMemberIn(BaseModel):
    name: str = Field(min_length=2, max_length=150)
    title: str | None = None
    position: str | None = None
    association: str | None = None
    email: str | None = None
    phone: str | None = None
    appointment_date: str | None = None
    is_active: bool = True


class CouncilMemberOut(CouncilMemberIn):
    id: int
    model_config = {"from_attributes": True}


class DirectorateIn(BaseModel):
    name: str
    description: str | None = None
    director_name: str | None = None
    is_active: bool = True


class DirectorateOut(DirectorateIn):
    id: int
    model_config = {"from_attributes": True}


class MembershipIn(BaseModel):
    full_name: str = Field(min_length=2)
    email: str | None = None
    phone: str = Field(min_length=7)
    lga: str
    ward: str | None = None


class MembershipOut(MembershipIn):
    id: int
    status: str
    created_at: datetime
    model_config = {"from_attributes": True}


class EventIn(BaseModel):
    title: str
    description: str | None = None
    location: str | None = None
    starts_at: str
    published: bool = False


class EventOut(EventIn):
    id: int
    model_config = {"from_attributes": True}


class AnnouncementIn(BaseModel):
    title: str
    body: str
    status: str = "draft"


class AnnouncementOut(AnnouncementIn):
    id: int
    published_at: datetime | None = None
    model_config = {"from_attributes": True}
