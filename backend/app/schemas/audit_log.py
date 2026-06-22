from datetime import datetime

from pydantic import BaseModel, ConfigDict


class AuditLogUserResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str


class AuditLogResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    user: AuditLogUserResponse | None
    action: str
    entity: str
    entity_id: str | None
    before_data: dict | None
    after_data: dict | None
    ip_address: str | None
    created_at: datetime
