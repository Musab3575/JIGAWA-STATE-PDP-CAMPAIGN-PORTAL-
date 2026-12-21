from datetime import datetime, timedelta
from uuid import uuid4
from collections import defaultdict

from pathlib import Path
from fastapi import Depends, FastAPI, File, HTTPException, Query, Request, UploadFile, status
from fastapi.responses import FileResponse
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
    Geography,
    Meeting,
    Notification,
    FinancialRequest,
    FinancialTransaction,
    TaskComment,
    FinanceBudget,
    DirectorateOfficer,
    Role,
    Permission,
    RolePermission,
    Document,
    Task,
    User,
    UserRole,
)
from .schemas import (
    AnnouncementIn,
    AnnouncementOut,
    FinanceDecision,
    FinanceRequestIn,
    FinanceRequestOut,
    DocumentOut,
    GeographyIn,
    GeographyOut,
    MeetingIn,
    MeetingOut,
    MembershipReview,
    NotificationOut,
    TaskIn,
    TaskOut,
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
            ("Alhaji Hamisu Magajin Mallam Hadejia", "Alhaji", None),
            ("Alhaji Danjuma Mai Siminti", "Alhaji", None),
            ("Alhaji Kabiru Turaki", "Alhaji", None),
            ("Alhaji Dahiru Step-by-step", "Alhaji", None),
            ("Alhaji Bashir Dabuwaran", "Alhaji", None),
            ("Alhaji Abba Alasan", "Alhaji", None),
            ("Alhaji Guda Bamaina", "Alhaji", None),
            ("Alhaji Haruna Maitaimako", "Alhaji", None),
            ("Alhaji Isa Ahmed Duniya Bahutu", "Alhaji", None),
            ("Alhaji Magaji Galadima", "Alhaji", None),
            ("Prof. Mustapha Jarumi", "Prof.", None),
            ("All Members of State Working Committee", None, "Organisational Entry"),
            ("Director General", None, "Organisational Entry"),
            ("Secretary", None, "Organisational Entry"),
        ]
        if db.scalar(select(CouncilMember).limit(1)) is None:
            db.add_all(CouncilMember(name=name, title=title, position=position) for name, title, position in council)
        directorate_seed = [
            ("Director General", "Office of the Director General", "Hon. Shehu Liman Wan"),
            ("Secretary", "Organisational secretariat", "Hon. Nasir Mohammed"),
            ("Strategy and Mobilization", "Strategy and mobilisation coordination", "Dr. Nuraddeen Muhammad"),
            ("Security", "Restricted administrative security coordination", "IG Suleiman Abba"),
            ("Finance", "Finance and budget administration", "Hon. Aminu Wada Abubakar"),
            ("Media and Publicity", "Official news and publication administration", "Hon. Umar Kyari"),
            ("Planning, Research, Organization, Documentation and Venues", "Planning and organisational documentation", "Dr. Umar H. Birniwa"),
            ("Youth and Support Groups", "Youth and support group administration", "Fahad Hashim"),
            ("Women Mobilization", "Women mobilisation administration", "Hajiya Murja Aliyu Garki"),
        ]
        if db.scalar(select(Directorate).limit(1)) is None:
            db.add_all(
                Directorate(name=name, description=description, director_name=director)
                for name, description, director in directorate_seed
            )
        db.commit()
    finally:
        db.close()


seed_database()

login_attempts: dict[str, list[datetime]] = defaultdict(list)


@app.get("/api/health")
@app.get("/api/v1/health")
def health() -> dict:
    return {"status": "ok", "service": "Jigawa PDP Campaign Portal"}


@app.post("/api/auth/login", response_model=TokenResponse)
@app.post("/api/v1/auth/login", response_model=TokenResponse)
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
@app.get("/api/v1/me", response_model=UserOut)
def me(user: User = Depends(get_current_user)) -> User:
    return user


@app.get("/api/council", response_model=list[CouncilMemberOut])
@app.get("/api/v1/council", response_model=list[CouncilMemberOut])
def public_council(search: str | None = None, db: Session = Depends(get_db)):
    stmt = select(CouncilMember).where(
        CouncilMember.is_active.is_(True),
        CouncilMember.public_profile.is_(True),
    ).order_by(CouncilMember.id)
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
@app.get("/api/v1/directorates", response_model=list[DirectorateOut])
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
@app.post("/api/v1/memberships", response_model=MembershipOut, status_code=201)
def register_membership(payload: MembershipIn, db: Session = Depends(get_db)):
    duplicate = db.scalar(
        select(Membership).where(Membership.phone == payload.phone, Membership.lga == payload.lga)
    )
    if duplicate:
        raise HTTPException(status_code=409, detail="A registration with this phone number already exists.")
    item = Membership(
        **payload.model_dump(),
        reference=f"MEM-{datetime.utcnow().strftime('%Y%m%d')}-{uuid4().hex[:8].upper()}",
        application_status="Application Submitted",
    )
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


@app.patch("/api/membership/{membership_id}", response_model=MembershipOut)
def review_membership(
    membership_id: int,
    payload: MembershipReview,
    db: Session = Depends(get_db),
    user: User = Depends(require_roles(
        UserRole.SUPER_ADMIN.value,
        UserRole.SYSTEM_ADMIN.value,
        UserRole.DIRECTOR_GENERAL.value,
        UserRole.SECRETARY.value,
        UserRole.MEMBERSHIP_OFFICER.value,
    )),
):
    item = db.get(Membership, membership_id)
    if item is None:
        raise HTTPException(404, "Membership application not found")
    allowed = {
        "Under Review": "Under Review",
        "Approved": "Approved",
        "Rejected": "Rejected",
        "Correction Requested": "Correction Requested",
    }
    if payload.status not in allowed:
        raise HTTPException(422, "Invalid membership application status")
    item.application_status = allowed[payload.status]
    item.status = payload.status.lower().replace(" ", "_")
    item.correction_notes = payload.correction_notes
    item.reviewed_by_id = user.id
    if payload.status == "Approved":
        item.approved_at = datetime.utcnow()
    db.commit()
    db.refresh(item)
    db.add(AuditLog(user_id=user.id, action="review", resource="membership", resource_id=item.id, detail=payload.status))
    db.commit()
    return item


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


@app.get("/api/v1/meetings", response_model=list[MeetingOut])
@app.get("/api/meetings", response_model=list[MeetingOut])
def list_meetings(db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    return db.scalars(select(Meeting).order_by(Meeting.starts_at)).all()


@app.post("/api/v1/meetings", response_model=MeetingOut)
@app.post("/api/meetings", response_model=MeetingOut)
def create_meeting(
    payload: MeetingIn,
    db: Session = Depends(get_db),
    user: User = Depends(require_roles(*ADMIN_ROLES)),
):
    item = Meeting(**payload.model_dump(), created_by_id=user.id)
    db.add(item)
    db.commit()
    db.refresh(item)
    db.add(AuditLog(user_id=user.id, action="create", resource="meeting", resource_id=item.id))
    db.commit()
    return item


@app.get("/api/v1/tasks", response_model=list[TaskOut])
@app.get("/api/tasks", response_model=list[TaskOut])
def list_tasks(db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    return db.scalars(select(Task).order_by(Task.created_at.desc())).all()


@app.post("/api/v1/tasks", response_model=TaskOut)
@app.post("/api/tasks", response_model=TaskOut)
def create_task(
    payload: TaskIn,
    db: Session = Depends(get_db),
    user: User = Depends(require_roles(*ADMIN_ROLES)),
):
    item = Task(**payload.model_dump(), created_by_id=user.id)
    db.add(item)
    db.commit()
    db.refresh(item)
    if item.assignee_id:
        db.add(Notification(
            user_id=item.assignee_id,
            title="New task assigned",
            body=item.title,
            type="Task",
        ))
        db.commit()
    db.add(AuditLog(user_id=user.id, action="create", resource="task", resource_id=item.id))
    db.commit()
    return item


@app.get("/api/v1/finance/requests", response_model=list[FinanceRequestOut])
@app.get("/api/finance/requests", response_model=list[FinanceRequestOut])
def list_finance_requests(db: Session = Depends(get_db), user: User = Depends(require_roles(
    UserRole.SUPER_ADMIN.value,
    UserRole.SYSTEM_ADMIN.value,
    UserRole.DIRECTOR_GENERAL.value,
    UserRole.SECRETARY.value,
    UserRole.FINANCE_OFFICER.value,
    UserRole.AUDITOR.value,
))):
    return db.scalars(select(FinancialRequest).order_by(FinancialRequest.created_at.desc())).all()


@app.post("/api/v1/finance/requests", response_model=FinanceRequestOut)
@app.post("/api/finance/requests", response_model=FinanceRequestOut)
def create_finance_request(
    payload: FinanceRequestIn,
    db: Session = Depends(get_db),
    user: User = Depends(require_roles(
        UserRole.SUPER_ADMIN.value,
        UserRole.SYSTEM_ADMIN.value,
        UserRole.DIRECTOR_GENERAL.value,
        UserRole.SECRETARY.value,
        UserRole.FINANCE_OFFICER.value,
    )),
):
    item = FinancialRequest(
        **payload.model_dump(),
        reference=f"FIN-{datetime.utcnow().strftime('%Y%m%d')}-{uuid4().hex[:8].upper()}",
        requested_by_id=user.id,
    )
    db.add(item)
    db.commit()
    db.refresh(item)
    db.add(AuditLog(user_id=user.id, action="create", resource="financial_request", resource_id=item.id))
    db.commit()
    return item


@app.post("/api/v1/finance/requests/{request_id}/decision", response_model=FinanceRequestOut)
@app.post("/api/finance/requests/{request_id}/decision", response_model=FinanceRequestOut)
def decide_finance_request(
    request_id: int,
    payload: FinanceDecision,
    db: Session = Depends(get_db),
    user: User = Depends(require_roles(
        UserRole.SUPER_ADMIN.value,
        UserRole.DIRECTOR_GENERAL.value,
        UserRole.SECRETARY.value,
    )),
):
    item = db.get(FinancialRequest, request_id)
    if item is None:
        raise HTTPException(404, "Financial request not found")
    if item.requested_by_id == user.id:
        raise HTTPException(403, "Separation of duties prevents requesting and approving the same record")
    if payload.decision not in {"Approved", "Rejected"}:
        raise HTTPException(422, "Decision must be Approved or Rejected")
    item.status = payload.decision
    item.approver_id = user.id
    db.commit()
    db.refresh(item)
    db.add(AuditLog(user_id=user.id, action=payload.decision.lower(), resource="financial_request", resource_id=item.id, detail=payload.comment))
    db.commit()
    return item


@app.get("/api/v1/notifications", response_model=list[NotificationOut])
@app.get("/api/notifications", response_model=list[NotificationOut])
def list_notifications(db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    return db.scalars(
        select(Notification).where(Notification.user_id == user.id).order_by(Notification.created_at.desc())
    ).all()


@app.patch("/api/v1/notifications/{notification_id}/read")
@app.patch("/api/notifications/{notification_id}/read")
def mark_notification_read(
    notification_id: int,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    item = db.get(Notification, notification_id)
    if item is None or item.user_id != user.id:
        raise HTTPException(404, "Notification not found")
    item.is_read = True
    db.commit()
    return {"status": "read"}


@app.get("/api/v1/geography", response_model=list[GeographyOut])
@app.get("/api/geography", response_model=list[GeographyOut])
def list_geography(
    level: str | None = None,
    parent_id: int | None = None,
    db: Session = Depends(get_db),
):
    stmt = select(Geography).order_by(Geography.level, Geography.name)
    if level:
        stmt = stmt.where(Geography.level == level)
    if parent_id is not None:
        stmt = stmt.where(Geography.parent_id == parent_id)
    return db.scalars(stmt).all()


@app.post("/api/v1/geography", response_model=GeographyOut)
@app.post("/api/geography", response_model=GeographyOut)
def create_geography(
    payload: GeographyIn,
    db: Session = Depends(get_db),
    user: User = Depends(require_roles(
        UserRole.SUPER_ADMIN.value,
        UserRole.SYSTEM_ADMIN.value,
        UserRole.SECRETARY.value,
    )),
):
    if payload.level not in {"State", "LGA", "Ward", "Polling Unit"}:
        raise HTTPException(422, "Invalid geography level")
    duplicate = db.scalar(
        select(Geography).where(
            Geography.level == payload.level,
            Geography.name == payload.name,
            Geography.parent_id == payload.parent_id,
        )
    )
    if duplicate:
        raise HTTPException(409, "Duplicate geography record")
    item = Geography(**payload.model_dump())
    db.add(item)
    db.commit()
    db.refresh(item)
    db.add(AuditLog(user_id=user.id, action="create", resource="geography", resource_id=item.id))
    db.commit()
    return item


@app.get("/api/v1/reports/overview")
@app.get("/api/reports/overview")
def report_overview(
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    return {
        "memberships": {
            "total": db.scalar(select(func.count()).select_from(Membership)) or 0,
            "approved": db.scalar(select(func.count()).select_from(Membership).where(Membership.status == "approved")) or 0,
            "pending": db.scalar(select(func.count()).select_from(Membership).where(Membership.status.in_(["pending", "under_review"]))) or 0,
        },
        "tasks": {
            "total": db.scalar(select(func.count()).select_from(Task)) or 0,
            "completed": db.scalar(select(func.count()).select_from(Task).where(Task.status == "Completed")) or 0,
        },
        "meetings": db.scalar(select(func.count()).select_from(Meeting)) or 0,
        "financial_requests": db.scalar(select(func.count()).select_from(FinancialRequest)) or 0,
        "audited_as_of": datetime.utcnow().isoformat(),
    }


DOCUMENT_ROOT = Path(__file__).resolve().parents[1] / "storage" / "documents"
DOCUMENT_ROOT.mkdir(parents=True, exist_ok=True)
ALLOWED_DOCUMENT_TYPES = {
    "application/pdf": ".pdf",
    "application/msword": ".doc",
    "application/vnd.openxmlformats-officedocument.wordprocessingml.document": ".docx",
    "application/vnd.ms-excel": ".xls",
    "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet": ".xlsx",
    "text/plain": ".txt",
    "text/csv": ".csv",
    "image/png": ".png",
    "image/jpeg": ".jpg",
}


@app.post("/api/v1/documents")
@app.post("/api/documents")
async def upload_document(
    file: UploadFile = File(...),
    title: str = Query(...),
    category: str | None = None,
    directorate_id: int | None = None,
    db: Session = Depends(get_db),
    user: User = Depends(require_roles(*ADMIN_ROLES)),
):
    if file.content_type not in ALLOWED_DOCUMENT_TYPES:
        raise HTTPException(415, "Unsupported document type")
    content = await file.read()
    if len(content) > 10 * 1024 * 1024:
        raise HTTPException(413, "Document exceeds 10 MB")
    if not content:
        raise HTTPException(422, "Document is empty")
    original_suffix = Path(file.filename or "").suffix.lower()
    expected_suffix = ALLOWED_DOCUMENT_TYPES[file.content_type]
    if original_suffix != expected_suffix:
        raise HTTPException(415, "Document extension does not match its type")
    storage_name = f"{uuid4().hex}{expected_suffix}"
    storage_path = DOCUMENT_ROOT / storage_name
    storage_path.write_bytes(content)
    reference = f"DOC-{datetime.utcnow().strftime('%Y%m%d')}-{uuid4().hex[:8].upper()}"
    item = Document(
        title=title,
        category=category,
        directorate_id=directorate_id,
        reference=reference,
        storage_name=storage_name,
        original_name=Path(file.filename or "upload").name,
        mime_type=file.content_type,
        size_bytes=len(content),
        uploader_id=user.id,
    )
    db.add(item)
    db.commit()
    db.refresh(item)
    db.add(AuditLog(user_id=user.id, action="upload", resource="document", resource_id=item.id, detail=item.reference))
    db.commit()
    return {"id": item.id, "reference": item.reference, "title": item.title, "status": item.status}


@app.get("/api/v1/documents", response_model=list[DocumentOut])
@app.get("/api/documents", response_model=list[DocumentOut])
def list_documents(db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    return db.scalars(select(Document).order_by(Document.created_at.desc())).all()


@app.get("/api/v1/documents/{document_id}/download")
@app.get("/api/documents/{document_id}/download")
def download_document(
    document_id: int,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    item = db.get(Document, document_id)
    if item is None:
        raise HTTPException(404, "Document not found")
    path = (DOCUMENT_ROOT / item.storage_name).resolve()
    if DOCUMENT_ROOT.resolve() not in path.parents:
        raise HTTPException(403, "Invalid document storage location")
    if not path.is_file():
        raise HTTPException(404, "Stored document is unavailable")
    db.add(AuditLog(user_id=user.id, action="download", resource="document", resource_id=item.id, detail=item.reference))
    db.commit()
    return FileResponse(path, filename=item.original_name, media_type=item.mime_type)


@app.get("/api/dashboard")
@app.get("/api/v1/dashboard")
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
