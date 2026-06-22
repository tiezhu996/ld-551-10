from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.api.deps import require_role
from app.constants.enums import UserRole
from app.core.database import get_db
from app.models.user import User
from app.schemas.audit_log import AuditLogResponse
from app.schemas.common import PageResponse
from app.services.audit_service import AuditService

router = APIRouter(prefix="/audit-logs", tags=["audit-logs"])


@router.get("", response_model=PageResponse[AuditLogResponse])
def list_audit_logs(
    action: str | None = None,
    page: int = 1,
    size: int = 20,
    _: User = Depends(require_role(UserRole.ADMIN)),
    db: Session = Depends(get_db),
):
    total, items = AuditService.list_logs(db, action=action, page=page, size=size)
    return PageResponse(total=total, page=page, size=size, items=items)
