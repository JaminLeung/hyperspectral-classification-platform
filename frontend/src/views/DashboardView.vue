<template>
  <div class="page-card">
    <h2>项目总览</h2>
    <el-row :gutter="16">
      <el-col :span="6"><el-statistic title="数据集" :value="3" /></el-col>
      <el-col :span="6"><el-statistic title="样本集" :value="4" /></el-col>
      <el-col :span="6"><el-statistic title="最优 OA" :value="95.21" suffix="%" /></el-col>
      <el-col :span="6"><el-statistic title="在线模型" :value="1" /></el-col>
    </el-row>
  </div>
</template>
