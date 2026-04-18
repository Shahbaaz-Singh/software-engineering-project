<script setup>
import { ref, onMounted, computed } from 'vue';
import { getEmployeeDashboardData } from "../../services/employeeService";
import DashboardLayout from '../../components/layout/DashboardLayout.vue';
import StatsGrid from '../../components/dashboard/StatsGrid.vue';
import ActivityFeed from '../../components/dashboard/ActivityFeed.vue';
import ProjectCard from '../../components/project/ProjectCard.vue';
import { Briefcase, CheckCircle, Clock, Star, ArrowRight } from 'lucide-vue-next';
import { authState } from '../../store/auth';

const data = ref(null);
const isLoading = ref(true);

onMounted(async () => {
  try {
    isLoading.value = true;
    data.value = await getEmployeeDashboardData();
  } catch (err) {
    console.error(err);
  } finally {
    isLoading.value = false;
  }
});

const stats = computed(() => {
  if (!data.value || !data.value.stats) return [
    { label: 'Total Projects', value: 0, icon: Briefcase },
    { label: 'In Progress', value: 0, icon: Clock },
    { label: 'Completed', value: 0, icon: CheckCircle },
    { label: 'Blocked', value: 0, icon: Star }
  ];

  return [
    {
      label: 'Total Projects',
      value: data.value.stats.total || 0,
      icon: Briefcase
    },
    {
      label: 'In Progress',
      value: data.value.stats.in_progress || 0,
      icon: Clock
    },
    {
      label: 'Completed',
      value: data.value.stats.completed || 0,
      icon: CheckCircle
    },
    {
      label: 'Blocked',
      value: data.value.stats.blocked || 0,
      icon: Star
    }
  ];
});

const recentProjects = computed(() => {
  return data.value?.activeProjects || [];
});

const mockActivities = [
  { id: 1, type: 'project', title: 'New Project Assigned', description: 'You were added to the project team.', timestamp: '2 hours ago' },
  { id: 2, type: 'comment', title: 'New Comment', description: 'Manager mentioned you in a task.', timestamp: '5 hours ago' },
  { id: 3, type: 'member', title: 'Team Update', description: 'A new freelancer joined your workspace.', timestamp: 'Yesterday' }
];

</script>

<template>
  <DashboardLayout>
    <div v-if="isLoading" class="flex items-center justify-center min-h-[60vh]">
      <div class="h-12 w-12 border-4 border-[var(--accent-color)]/20 border-t-[var(--accent-color)] rounded-full animate-spin"></div>
    </div>
    <div v-else class="space-y-8 animate-in fade-in slide-in-from-bottom-4 duration-700">
      <!-- Welcome Header -->
      <div class="flex flex-col md:flex-row md:items-center justify-between gap-4">
        <div>
          <h1 class="text-3xl font-black text-[var(--text-main)] tracking-tight">
            Welcome back, <span class="text-[var(--accent-color)]">{{ authState.user.name }}</span> 👋
          </h1>
          <p class="text-[var(--text-muted)] font-medium">Here's what's happening with your projects today.</p>
        </div>
      </div>

      <!-- Stats -->
      <StatsGrid :stats="stats" />

      <div class="grid grid-cols-1 lg:grid-cols-3 gap-8">
        <!-- Main Content: Projects -->
        <div class="lg:col-span-3 space-y-6">
          <div class="flex items-center justify-between">
            <h2 class="text-xl font-bold text-[var(--text-main)] flex items-center gap-2">
              <Briefcase class="h-5 w-5 text-[var(--accent-color)]" />
              Active Assignments
            </h2>
            <router-link to="/employee/projects" class="text-sm font-bold text-[var(--accent-color)] flex items-center gap-1 hover:underline">
              View all <ArrowRight class="h-4 w-4" />
            </router-link>
          </div>
          
          <div v-if="recentProjects.length > 0" class="grid grid-cols-1 md:grid-cols-2 gap-6">
            <ProjectCard v-for="project in recentProjects" :key="project.project_id" :project="project" />
          </div>
          <div v-else class="bg-[var(--bg-card)] border border-dashed border-[var(--border-color)] rounded-[2.5rem] p-12 text-center">
            <Briefcase class="h-12 w-12 text-[var(--text-muted)] opacity-20 mx-auto mb-4" />
            <h3 class="text-lg font-bold text-[var(--text-main)]">No Active Projects</h3>
            <p class="text-sm text-[var(--text-muted)]">You don't have any in-progress projects currently.</p>
          </div>
        </div>

        <!-- Sidebar: Recent Activity -->

      </div>
    </div>
  </DashboardLayout>
</template>
