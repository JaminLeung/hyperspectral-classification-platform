<script setup lang="ts">
import { onMounted, ref } from "vue";

import { http } from "../api/http";

type DatasetItem = {
  id: number;
  dataset_name: string;
  scene_name: string;
  sensor_type: string;
  status: string;
};

const datasets = ref<DatasetItem[]>([]);

onMounted(async () => {
  const response = await http.get("/datasets");
  datasets.value = response.data.data;
});
</script>

<template>
  <div class="page-card">
    <div class="toolbar">
      <h2>数据集管理</h2>
      <el-button type="primary">新建数据集</el-button>
    </div>
    <el-table :data="datasets">
      <el-table-column prop="id" label="ID" width="80" />
      <el-table-column prop="dataset_name" label="数据集名称" />
      <el-table-column prop="scene_name" label="场景名称" />
      <el-table-column prop="sensor_type" label="传感器" />
      <el-table-column prop="status" label="状态" width="120" />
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
