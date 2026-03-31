<script setup lang="ts">
import { onMounted, ref } from "vue";

import { http } from "../api/http";

type TrainTaskItem = {
  id: number;
  task_name: string;
  model_name: string;
  status: string;
  oa?: number;
};

const tasks = ref<TrainTaskItem[]>([]);

onMounted(async () => {
  const response = await http.get("/train-tasks");
  tasks.value = response.data.data;
});
</script>

<template>
  <div class="page-card">
    <div class="toolbar">
      <h2>训练任务</h2>
      <el-button type="primary">创建任务</el-button>
    </div>
    <el-table :data="tasks">
      <el-table-column prop="id" label="ID" width="80" />
      <el-table-column prop="task_name" label="任务名称" />
      <el-table-column prop="model_name" label="模型" />
      <el-table-column prop="status" label="状态" width="140" />
      <el-table-column label="OA" width="120">
        <template #default="{ row }">
          {{ row.oa ? `${(row.oa * 100).toFixed(2)}%` : "-" }}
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
