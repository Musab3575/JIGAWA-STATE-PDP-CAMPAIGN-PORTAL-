from datetime import datetime
from pydantic import BaseModel, EmailStr, Field


class LoginRequest(BaseModel):
    email: EmailStr
    password: str = Field(min_length=8)


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    refresh_token: str | None = None


class UserOut(BaseModel):
    id: int
    name: str
    email: str
    role: str
    is_active: bool
    model_config = {"from_attributes": True}


class RefreshRequest(BaseModel):
    refresh_token: str


class UserCreate(BaseModel):
    name: str = Field(min_length=2, max_length=150)
    email: EmailStr
    password: str = Field(min_length=12)
    role: str
    is_active: bool = True


class UserUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=2, max_length=150)
    role: str | None = None
    is_active: bool | None = None


class PasswordChange(BaseModel):
    current_password: str = Field(min_length=8)
    new_password: str = Field(min_length=12)


class AdminPasswordReset(BaseModel):
    new_password: str = Field(min_length=12)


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
    reference: str | None = None
    application_status: str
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


class MembershipReview(BaseModel):
    status: str
    correction_notes: str | None = None


class MeetingIn(BaseModel):
    title: str = Field(min_length=2)
    description: str | None = None
    starts_at: datetime
    ends_at: datetime | None = None
    venue: str | None = None
    directorate_id: int | None = None
    agenda: str | None = None


class MeetingOut(MeetingIn):
    id: int
    status: str
    minutes: str | None = None
    created_by_id: int
    created_at: datetime
    model_config = {"from_attributes": True}


class TaskIn(BaseModel):
    title: str = Field(min_length=2)
    description: str | None = None
    status: str = "Pending"
    priority: str = "Normal"
    due_date: str | None = None
    assignee_id: int | None = None
    directorate_id: int | None = None


class TaskOut(TaskIn):
    id: int
    created_by_id: int | None = None
    created_at: datetime
    model_config = {"from_attributes": True}


class FinanceRequestIn(BaseModel):
    description: str = Field(min_length=3)
    amount: float = Field(gt=0)
    category: str = Field(min_length=2)


class FinanceRequestOut(FinanceRequestIn):
    id: int
    reference: str
    status: str
    requested_by_id: int
    approver_id: int | None = None
    created_at: datetime
    model_config = {"from_attributes": True}


class FinanceDecision(BaseModel):
    decision: str
    comment: str | None = None


class NotificationOut(BaseModel):
    id: int
    title: str
    body: str
    type: str
    is_read: bool
    created_at: datetime
    model_config = {"from_attributes": True}


class GeographyIn(BaseModel):
    level: str
    name: str = Field(min_length=2)
    parent_id: int | None = None
    source: str | None = None
    verified_date: str | None = None
    is_verified: bool = False


class GeographyOut(GeographyIn):
    id: int
    model_config = {"from_attributes": True}


class DocumentOut(BaseModel):
    id: int
    title: str
    description: str | None = None
    category: str | None = None
    directorate_id: int | None = None
    reference: str | None = None
    original_name: str
    mime_type: str
    size_bytes: int
    status: str
    uploader_id: int
    created_at: datetime
    model_config = {"from_attributes": True}
