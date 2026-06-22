export interface AuditLogUser {
  id: number
  name: string
}

export interface AuditLog {
  id: number
  user: AuditLogUser | null
  action: string
  entity: string
  entity_id: string | null
  before_data: Record<string, unknown> | null
  after_data: Record<string, unknown> | null
  ip_address: string | null
  created_at: string
}

export interface PageResponse<T> {
  total: number
  page: number
  size: number
  items: T[]
}
