import { createRouter, createWebHistory, type RouteRecordRaw } from "vue-router";

import MainLayout from "../views/MainLayout.vue";
import DashboardView from "../views/DashboardView.vue";
import DatasetView from "../views/DatasetView.vue";
import TrainTaskView from "../views/TrainTaskView.vue";
import InferenceView from "../views/InferenceView.vue";
import VisualizationView from "../views/VisualizationView.vue";

const routes: RouteRecordRaw[] = [
  {
    path: "/",
    component: MainLayout,
    children: [
      { path: "", redirect: "/dashboard" },
      { path: "/dashboard", component: DashboardView },
      { path: "/datasets", component: DatasetView },
      { path: "/train-tasks", component: TrainTaskView },
      { path: "/inference-tasks", component: InferenceView },
      { path: "/visualization", component: VisualizationView }
    ]
  }
];

export default createRouter({
  history: createWebHistory(),
  routes
});
