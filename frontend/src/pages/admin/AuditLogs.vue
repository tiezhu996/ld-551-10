<template>
  <section class="page">
    <div class="page-title">
      <h1>审计日志</h1>
    </div>

    <div class="filter-bar">
      <el-select
        v-model="selectedAction"
        placeholder="按操作类型筛选"
        clearable
        style="width: 200px"
        @change="handleFilterChange"
      >
        <el-option
          v-for="(label, key) in auditActionLabel"
          :key="key"
          :label="label"
          :value="key"
        />
      </el-select>
    </div>

    <el-table :data="logs" v-loading="loading" style="width: 100%">
      <el-table-column prop="id" label="ID" width="80" />
      <el-table-column prop="created_at" label="操作时间" width="180">
        <template #default="{ row }">
          {{ formatDateTime(row.created_at) }}
        </template>
      </el-table-column>
      <el-table-column prop="user" label="操作人" width="150">
        <template #default="{ row }">
          {{ row.user?.name || '系统' }}
        </template>
      </el-table-column>
      <el-table-column prop="action" label="操作类型" width="100">
        <template #default="{ row }">
          <el-tag :type="getActionTagType(row.action)">
            {{ auditActionLabel[row.action as AuditAction] || row.action }}
          </el-tag>
        </template>
      </el-table-column>
      <el-table-column prop="entity" label="对象类型" width="120" />
      <el-table-column prop="entity_id" label="对象ID" width="100" />
      <el-table-column label="变更明细">
        <template #default="{ row }">
          <div class="change-detail">
            <div v-if="row.before_data" class="before-data">
              <span class="label">变更前：</span>
              <code>{{ formatData(row.before_data) }}</code>
            </div>
            <div v-if="row.after_data" class="after-data">
              <span class="label">变更后：</span>
              <code>{{ formatData(row.after_data) }}</code>
            </div>
            <div v-if="!row.before_data && !row.after_data" class="no-data">
              无明细
            </div>
          </div>
        </template>
      </el-table-column>
      <el-table-column prop="ip_address" label="IP地址" width="140" />
    </el-table>

    <div class="pagination">
      <el-pagination
        v-model:current-page="page"
        v-model:page-size="size"
        :page-sizes="[10, 20, 50]"
        :total="total"
        layout="total, sizes, prev, pager, next, jumper"
        @size-change="fetchLogs"
        @current-change="fetchLogs"
      />
    </div>
  </section>
</template>

<script setup lang="ts">
import { onMounted, ref } from 'vue'
import { AuditAction, auditActionLabel } from '@/constants/enums'
import { formatDateTime } from '@/utils/format'
import request from '@/utils/request'
import type { AuditLog, PageResponse } from '@/types/auditLog'

const logs = ref<AuditLog[]>([])
const total = ref(0)
const page = ref(1)
const size = ref(20)
const loading = ref(false)
const selectedAction = ref<string | null>(null)

async function fetchLogs() {
  loading.value = true
  try {
    const params: Record<string, unknown> = {
      page: page.value,
      size: size.value
    }
    if (selectedAction.value) {
      params.action = selectedAction.value
    }
    const data = await request.get<unknown, PageResponse<AuditLog>>('/audit-logs', { params })
    total.value = data.total
    logs.value = data.items
  } finally {
    loading.value = false
  }
}

function handleFilterChange() {
  page.value = 1
  fetchLogs()
}

function formatData(data: Record<string, unknown>): string {
  return JSON.stringify(data, null, 2)
}

function getActionTagType(action: string): 'success' | 'warning' | 'danger' | 'info' {
  switch (action) {
    case AuditAction.CREATE:
      return 'success'
    case AuditAction.UPDATE:
      return 'warning'
    case AuditAction.DELETE:
      return 'danger'
    default:
      return 'info'
  }
}

onMounted(fetchLogs)
</script>

<style scoped>
.filter-bar {
  margin-bottom: 16px;
}

.change-detail {
  font-size: 13px;
  line-height: 1.6;
}

.change-detail .label {
  color: #606266;
  font-weight: 500;
}

.change-detail code {
  display: block;
  background: #f5f7fa;
  padding: 8px 12px;
  border-radius: 4px;
  margin: 4px 0 8px 0;
  white-space: pre-wrap;
  word-break: break-all;
  color: #303133;
}

.before-data code {
  border-left: 3px solid #e6a23c;
}

.after-data code {
  border-left: 3px solid #67c23a;
}

.no-data {
  color: #c0c4cc;
}

.pagination {
  margin-top: 20px;
  display: flex;
  justify-content: flex-end;
}
</style>
