<script setup lang="ts">
import { onMounted, ref } from "vue";

import { http } from "../api/http";

type InferenceTaskItem = {
  id: number;
  task_name: string;
  model_version_id: number;
  status: string;
  progress: number;
};

const tasks = ref<InferenceTaskItem[]>([]);

onMounted(async () => {
  const response = await http.get("/inference-tasks");
  tasks.value = response.data.data;
});
</script>

<template>
  <div class="page-card">
    <div class="toolbar">
      <h2>推理任务</h2>
      <el-button type="primary">发起推理</el-button>
    </div>
    <el-table :data="tasks">
      <el-table-column prop="id" label="ID" width="80" />
      <el-table-column prop="task_name" label="任务名称" />
      <el-table-column prop="model_version_id" label="模型版本" />
      <el-table-column prop="status" label="状态" width="140" />
      <el-table-column label="进度" width="120">
        <template #default="{ row }">
          {{ row.progress }}%
        </template>
      </el-table-column>
    </el-table>
  </div>
</template>

<style scoped>
.toolbar {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 16px;
}
</style>
