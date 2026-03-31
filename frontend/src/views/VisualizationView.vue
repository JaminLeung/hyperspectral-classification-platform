<template>
  <div class="page-card">
    <h2>分类图可视化</h2>
    <div class="canvas">
      <div class="legend">
        <div><span class="dot water"></span> 水体</div>
        <div><span class="dot vegetation"></span> 植被</div>
        <div><span class="dot bare"></span> 裸地</div>
      </div>
      <div class="map-placeholder">分类图预览区域</div>
    </div>
  </div>
</template>

<style scoped>
.canvas {
  display: grid;
  grid-template-columns: 220px 1fr;
  gap: 16px;
  align-items: start;
}

.legend {
  padding: 16px;
  background: #f8fafc;
  border-radius: 10px;
  line-height: 2;
}

.map-placeholder {
  height: 420px;
  border-radius: 12px;
  background: linear-gradient(135deg, #dbeafe, #dcfce7);
  display: flex;
  align-items: center;
  justify-content: center;
  color: #334155;
  font-weight: 600;
}

.dot {
  display: inline-block;
  width: 10px;
  height: 10px;
  border-radius: 999px;
  margin-right: 8px;
}

.water {
  background: #1d4ed8;
}

.vegetation {
  background: #16a34a;
}

.bare {
  background: #ca8a04;
}
</style>
