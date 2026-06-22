from sqlalchemy.orm import Session, joinedload

from app.models.audit_log import AuditLog


class AuditService:
    @staticmethod
    def record(
        db: Session,
        *,
        user_id: int | None,
        action: str,
        entity: str,
        entity_id: str | None = None,
        before_data: dict | None = None,
        after_data: dict | None = None,
        ip_address: str | None = None,
    ) -> None:
        db.add(
            AuditLog(
                user_id=user_id,
                action=action,
                entity=entity,
                entity_id=entity_id,
                before_data=before_data,
                after_data=after_data,
                ip_address=ip_address,
            )
        )

    @staticmethod
    def list_logs(
        db: Session,
        *,
        action: str | None = None,
        page: int = 1,
        size: int = 20,
    ) -> tuple[int, list[AuditLog]]:
        query = db.query(AuditLog).options(joinedload(AuditLog.user))
        if action:
            query = query.filter(AuditLog.action == action)
        query = query.order_by(AuditLog.created_at.desc())
        total = query.count()
        return total, query.offset((page - 1) * size).limit(size).all()
