from datetime import datetime, timedelta
from collections import defaultdict

from fastapi import Depends, FastAPI, HTTPException, Query, Request, status
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import func, select
from sqlalchemy.orm import Session

from .auth import create_access_token, get_current_user, hash_password, require_roles, verify_password
from .config import settings
from .database import Base, engine, get_db
from .models import (
    Announcement,
    AuditLog,
    CouncilMember,
    Directorate,
    Event,
    Membership,
    Task,
    User,
    UserRole,
)
from .schemas import (
    AnnouncementIn,
    AnnouncementOut,
    CouncilMemberIn,
    CouncilMemberOut,
    DirectorateIn,
    DirectorateOut,
    EventIn,
    EventOut,
    LoginRequest,
    MembershipIn,
    MembershipOut,
    TokenResponse,
    UserOut,
)

app = FastAPI(
    title="Jigawa PDP 2027 Campaign Portal API",
    version="1.0.0",
    docs_url="/api/docs",
    redoc_url="/api/redoc",
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=[origin.strip() for origin in settings.cors_origins.split(",")],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

Base.metadata.create_all(bind=engine)
ADMIN_ROLES = (
    UserRole.SUPER_ADMIN.value,
    UserRole.SYSTEM_ADMIN.value,
    UserRole.DIRECTOR_GENERAL.value,
    UserRole.SECRETARY.value,
)


def seed_database() -> None:
    from .database import SessionLocal

    db = SessionLocal()
    try:
        if db.scalar(select(User).where(User.email == "admin@jigawapdp.org")) is None:
            db.add(
                User(
                    name="Portal Administrator",
                    email="admin@jigawapdp.org",
                    password_hash=hash_password("ChangeMe123!"),
                    role=UserRole.SUPER_ADMIN.value,
                )
            )
        council = [
            ("HE Mustapha Sule Lamido", "HE", "Chairman"),
            ("HE Inuwa Muhammad Tahir Mni", "HE", "Deputy Chairman"),
            ("Sen. Mustapha Khabeeb", "Sen.", "Vice Chairman 1, Jigawa Central"),
            ("Amb. Ibrahim Musa Kazaure", "Amb.", "Vice Chairman 2, Northwest"),
            ("Hon. Yusuf Saleh Dunari", "Hon.", "Vice Chairman 3, Northeast"),
            ("Dr. Nuraddeen Mohammed", "Dr.", None),
            ("HE Babandi Gumel", "HE", None),
            ("Dr. Aminu Abdullahi Taura", "Dr.", None),
            ("IG Suleiman Abba Esq, CFR, Mni", "IG", None),
            ("Hon. Salisu Mamuda", "Hon.", None),
            ("Dr. Mohammed Abdu Mago", "Dr.", None),
            ("Dr. Tafida Abubakar", "Dr.", None),
            ("Hon. Mohd Habeeb Barde", "Hon.", None),
            ("Hon. Nasir Umar Roni", "Hon.", None),
            ("Hon. Suraja Garba", "Hon.", None),
            ("Eng. Rabi'u Haruna", "Eng.", None),
            ("Rt. Hon. Isah Zakari Bosuwa", "Rt. Hon.", None),
            ("Hon. Ali Idris Diginsa", "Hon.", None),
            ("Hon. Umar Danjani", "Hon.", None),
            ("Hon. Mannir Muhammad Turmi", "Hon.", None),
            ("Rt. Hon. Idris Alhaji Garba Kareka", "Rt. Hon.", None),
            ("Hon. Aminu Wada Abubakar", "Hon.", None),
            ("Rt. Hon. Isa Idris", "Rt. Hon.", None),
            ("Hon. Yakubu Adamu Danmaliki", "Hon.", None),
            ("Hon. Nasir Mohammad", "Hon.", None),
            ("Hon. Shehu Liman Wan", "Hon.", None),
            ("Hon. Adamu Shu'aibu Jigawa Tsada", "Hon.", None),
            ("Alhaji Muhammad Zangi Kafin Hausa", "Alhaji", None),
            ("Hon. Garba Bako Tambale", "Hon.", None),
            ("Hon. Ibrahim Nasir", "Hon.", None),
            ("Dr. Umar Hassan Birniwa", "Dr.", None),
            ("Dr. Auwal Muhammad Gwaram", "Dr.", None),
            ("Dr. Anas Abdu Gemu", "Dr.", None),
        ]
        if db.scalar(select(CouncilMember).limit(1)) is None:
            db.add_all(CouncilMember(name=name, title=title, position=position) for name, title, position in council)
        db.commit()
    finally:
        db.close()


seed_database()

login_attempts: dict[str, list[datetime]] = defaultdict(list)


@app.get("/api/health")
def health() -> dict:
    return {"status": "ok", "service": "Jigawa PDP Campaign Portal"}


@app.post("/api/auth/login", response_model=TokenResponse)
def login(payload: LoginRequest, request: Request, db: Session = Depends(get_db)) -> TokenResponse:
    key = request.client.host if request.client else "unknown"
    now = datetime.utcnow()
    login_attempts[key] = [value for value in login_attempts[key] if value > now - timedelta(minutes=15)]
    if len(login_attempts[key]) >= 5:
        raise HTTPException(status_code=429, detail="Too many login attempts. Try again later.")
    login_attempts[key].append(now)
    user = db.scalar(select(User).where(User.email == payload.email.lower()))
    if user is None or not verify_password(payload.password, user.password_hash) or not user.is_active:
        raise HTTPException(status_code=401, detail="Invalid email or password")
    return TokenResponse(access_token=create_access_token(user))


@app.get("/api/me", response_model=UserOut)
def me(user: User = Depends(get_current_user)) -> User:
    return user


@app.get("/api/council", response_model=list[CouncilMemberOut])
def public_council(search: str | None = None, db: Session = Depends(get_db)):
    stmt = select(CouncilMember).where(CouncilMember.is_active.is_(True)).order_by(CouncilMember.id)
    if search:
        stmt = stmt.where(CouncilMember.name.ilike(f"%{search}%"))
    return db.scalars(stmt).all()


@app.post("/api/council", response_model=CouncilMemberOut)
def create_council_member(
    payload: CouncilMemberIn,
    db: Session = Depends(get_db),
    user: User = Depends(require_roles(*ADMIN_ROLES)),
):
    member = CouncilMember(**payload.model_dump())
    db.add(member)
    db.commit()
    db.refresh(member)
    db.add(AuditLog(user_id=user.id, action="create", resource="council_member", resource_id=member.id))
    db.commit()
    return member


@app.get("/api/directorates", response_model=list[DirectorateOut])
def directorates(db: Session = Depends(get_db)):
    return db.scalars(select(Directorate).where(Directorate.is_active.is_(True)).order_by(Directorate.name)).all()


@app.post("/api/directorates", response_model=DirectorateOut)
def create_directorate(
    payload: DirectorateIn,
    db: Session = Depends(get_db),
    user: User = Depends(require_roles(*ADMIN_ROLES)),
):
    if db.scalar(select(Directorate).where(Directorate.name == payload.name)):
        raise HTTPException(409, "Directorate already exists")
    item = Directorate(**payload.model_dump())
    db.add(item)
    db.commit()
    db.refresh(item)
    db.add(AuditLog(user_id=user.id, action="create", resource="directorate", resource_id=item.id))
    db.commit()
    return item


@app.post("/api/membership", response_model=MembershipOut, status_code=201)
def register_membership(payload: MembershipIn, db: Session = Depends(get_db)):
    item = Membership(**payload.model_dump())
    db.add(item)
    db.commit()
    db.refresh(item)
    return item


@app.get("/api/membership", response_model=list[MembershipOut])
def list_memberships(
    status_filter: str | None = Query(None, alias="status"),
    db: Session = Depends(get_db),
    user: User = Depends(require_roles(
        UserRole.SUPER_ADMIN.value,
        UserRole.SYSTEM_ADMIN.value,
        UserRole.DIRECTOR_GENERAL.value,
        UserRole.SECRETARY.value,
        UserRole.MEMBERSHIP_OFFICER.value,
        UserRole.AUDITOR.value,
    )),
):
    stmt = select(Membership).order_by(Membership.created_at.desc())
    if status_filter:
        stmt = stmt.where(Membership.status == status_filter)
    return db.scalars(stmt).all()


@app.get("/api/events", response_model=list[EventOut])
def public_events(db: Session = Depends(get_db)):
    return db.scalars(select(Event).where(Event.published.is_(True)).order_by(Event.starts_at)).all()


@app.post("/api/events", response_model=EventOut)
def create_event(
    payload: EventIn,
    db: Session = Depends(get_db),
    user: User = Depends(require_roles(*ADMIN_ROLES)),
):
    item = Event(**payload.model_dump())
    db.add(item)
    db.commit()
    db.refresh(item)
    return item


@app.get("/api/announcements", response_model=list[AnnouncementOut])
def public_announcements(db: Session = Depends(get_db)):
    return db.scalars(
        select(Announcement).where(Announcement.status == "published").order_by(Announcement.published_at.desc())
    ).all()


@app.post("/api/announcements", response_model=AnnouncementOut)
def create_announcement(
    payload: AnnouncementIn,
    db: Session = Depends(get_db),
    user: User = Depends(require_roles(*ADMIN_ROLES)),
):
    item = Announcement(**payload.model_dump())
    if item.status == "published":
        item.published_at = datetime.utcnow()
    db.add(item)
    db.commit()
    db.refresh(item)
    db.add(AuditLog(user_id=user.id, action="create", resource="announcement", resource_id=item.id))
    db.commit()
    return item


@app.get("/api/dashboard")
def dashboard(
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    return {
        "council_members": db.scalar(select(func.count()).select_from(CouncilMember)) or 0,
        "directorates": db.scalar(select(func.count()).select_from(Directorate)) or 0,
        "memberships": db.scalar(select(func.count()).select_from(Membership)) or 0,
        "pending_memberships": db.scalar(
            select(func.count()).select_from(Membership).where(Membership.status == "pending")
        ) or 0,
        "published_events": db.scalar(
            select(func.count()).select_from(Event).where(Event.published.is_(True))
        ) or 0,
        "tasks": db.scalar(select(func.count()).select_from(Task)) or 0,
    }
