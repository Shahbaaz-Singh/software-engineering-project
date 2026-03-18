<script setup>
import { ref } from 'vue';
import DashboardLayout from '../../components/layout/DashboardLayout.vue';
import StatsGrid from '../../components/dashboard/StatsGrid.vue';
import ActivityFeed from '../../components/dashboard/ActivityFeed.vue';
import ProjectCard from '../../components/project/ProjectCard.vue';
import { Briefcase, CheckCircle, Clock, Star, ArrowRight } from 'lucide-vue-next';
import { authState } from '../../store/auth';

const stats = [
  { label: 'Active Projects', value: '12', trend: '+2', trendType: 'up', icon: Briefcase },
  { label: 'Tasks Completed', value: '48', trend: '+12', trendType: 'up', icon: CheckCircle },
  { label: 'Hours Logged', value: '164h', trend: '+20h', trendType: 'up', icon: Clock },
  { label: 'Performance', value: '4.9', trend: '+0.2', trendType: 'up', icon: Star },
];

const recentProjects = [
  { id: 1, name: 'SaaS Platform Redesign', description: 'Modernizing the user interface for our primary client platform.', status: 'In Progress', deadline: 'Mar 25' },
  { id: 2, name: 'E-commerce SEO', description: 'Optimizing organic search performance for the Nike Global store.', status: 'Review', deadline: 'Mar 28' },
  { id: 3, name: 'Web 3 Branding', description: 'Developing a new brand identity for a decentralized finance protocol.', status: 'In Progress', deadline: 'Apr 02' },
];
</script>

<template>
  <DashboardLayout>
    <div class="space-y-8">
      <!-- Welcome Header -->
      <div class="flex flex-col md:flex-row md:items-center justify-between gap-4">
        <div>
          <h1 class="text-3xl font-black text-[var(--text-main)] tracking-tight">
            Welcome back, <span class="text-[var(--accent-color)]">{{ authState.user.name }}</span> 👋
          </h1>
          <p class="text-[var(--text-muted)] font-medium">Here's what's happening with your projects today.</p>
        </div>
        <div class="flex items-center gap-3">
          <div class="px-4 py-2 bg-[var(--bg-card)] border border-[var(--border-color)] rounded-2xl text-xs font-bold text-[var(--text-muted)]">
            Last login: 2 hours ago
          </div>
        </div>
      </div>

      <!-- Stats -->
      <StatsGrid :stats="stats" />

      <div class="grid grid-cols-1 lg:grid-cols-3 gap-8">
        <!-- Main Content: Projects -->
        <div class="lg:col-span-2 space-y-6">
          <div class="flex items-center justify-between">
            <h2 class="text-xl font-bold text-[var(--text-main)] flex items-center gap-2">
              <Briefcase class="h-5 w-5 text-[var(--accent-color)]" />
              Active Assignments
            </h2>
            <router-link to="/employee/projects" class="text-sm font-bold text-[var(--accent-color)] flex items-center gap-1 hover:underline">
              View all <ArrowRight class="h-4 w-4" />
            </router-link>
          </div>
          
          <div class="grid grid-cols-1 md:grid-cols-2 gap-6">
            <ProjectCard v-for="project in recentProjects" :key="project.id" :project="project" />
          </div>
        </div>

        <!-- Sidebar: Recent Activity -->
        <div class="space-y-6">
          <h2 class="text-xl font-bold text-[var(--text-main)] flex items-center gap-2">
            <Clock class="h-5 w-5 text-[var(--accent-color)]" />
            Recent Activity
          </h2>
          <ActivityFeed />
        </div>
      </div>
    </div>
  </DashboardLayout>
</template>
