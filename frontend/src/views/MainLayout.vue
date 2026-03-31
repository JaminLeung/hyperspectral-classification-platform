<script setup lang="ts">
const menus = [
  { path: "/dashboard", label: "总览" },
  { path: "/datasets", label: "数据集" },
  { path: "/train-tasks", label: "训练任务" },
  { path: "/inference-tasks", label: "推理任务" },
  { path: "/visualization", label: "分类图" }
];
</script>

<template>
  <div class="layout">
    <aside class="sidebar">
      <div class="brand">HSI Platform</div>
      <router-link
        v-for="menu in menus"
        :key="menu.path"
        class="menu-item"
        :to="menu.path"
      >
        {{ menu.label }}
      </router-link>
    </aside>
    <main class="content">
      <router-view />
    </main>
  </div>
</template>

<style scoped>
.layout {
  display: flex;
  min-height: 100vh;
}

.sidebar {
  width: 220px;
  background: linear-gradient(180deg, #0f172a, #1e293b);
  color: #fff;
  padding: 24px 16px;
  box-sizing: border-box;
}

.brand {
  font-size: 20px;
  font-weight: 700;
  margin-bottom: 24px;
}

.menu-item {
  display: block;
  padding: 12px 14px;
  border-radius: 10px;
  color: rgba(255, 255, 255, 0.88);
  margin-bottom: 8px;
}

.menu-item.router-link-active {
  background: rgba(255, 255, 255, 0.12);
}

.content {
  flex: 1;
  padding: 24px;
}
</style>
