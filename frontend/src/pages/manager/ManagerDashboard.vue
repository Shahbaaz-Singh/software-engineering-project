<script setup>
import { ref } from 'vue';
import { 
  Briefcase, 
  Layers, 
  Users, 
  MessageSquare, 
  Plus,
  ArrowRight
} from 'lucide-vue-next';
import DashboardLayout from '../../components/layout/DashboardLayout.vue';
import { StatCard, Button } from '../../components/ui';
import RecentRequests from '../../components/dashboard/RecentRequests.vue';
import ProjectProgress from '../../components/dashboard/ProjectProgress.vue';
import ActivityFeed from '../../components/dashboard/ActivityFeed.vue';
import CreateProjectModal from '../../components/projects/CreateProjectModal.vue';

const isCreateModalOpen = ref(false);

const stats = [
  { label: 'Total Projects', value: '42', trend: '+12%', trendType: 'up', icon: Briefcase },
  { label: 'Active Projects', value: '18', trend: '+3', trendType: 'up', icon: Layers },
  { label: 'Pending Requests', value: '7', trend: '-2', trendType: 'down', icon: MessageSquare },
  { label: 'Team Members', value: '14', trend: '0%', trendType: 'neutral', icon: Users },
];
</script>

<template>
  <DashboardLayout>
    <!-- Header Section -->
    <div class="flex flex-col md:flex-row md:items-center justify-between gap-4">
      <div>
        <h1 class="text-2xl lg:text-3xl font-bold text-[var(--text-main)] tracking-tight transition-colors">Manager Dashboard</h1>
        <p class="text-[var(--text-muted)] mt-1 transition-colors">Welcome back, Arjun. Here's what's happening with your agency today.</p>
      </div>
      <div class="flex items-center gap-3">
        <Button variant="outline" class="hidden sm:flex items-center gap-2">
          Generate Report
        </Button>
        <Button @click="isCreateModalOpen = true" class="flex items-center gap-2">
          <Plus class="h-4 w-4" />
          Create New Project
        </Button>
      </div>
    </div>

    <CreateProjectModal :isOpen="isCreateModalOpen" @close="isCreateModalOpen = false" />

    <!-- Stats Grid -->
    <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4 lg:gap-6">
      <StatCard 
        v-for="stat in stats" 
        :key="stat.label"
        v-bind="stat"
      />
    </div>

    <!-- Main Content Grid -->
    <div class="grid grid-cols-1 lg:grid-cols-3 gap-6 lg:gap-8">
      <!-- Left & Center Column (spans 2) -->
      <div class="lg:col-span-2 space-y-6 lg:space-y-8">
        <!-- Recent Requests Section -->
        <RecentRequests />
        
        <!-- Project Progress Section -->
        <ProjectProgress class="transition-colors" />
      </div>

      <!-- Right Column -->
      <div class="space-y-6 lg:space-y-8">
        <!-- Quick Actions Card (Extra UI piece) -->
        <div class="bg-[var(--accent-color)] rounded-xl p-6 text-white shadow-lg shadow-[var(--accent-color)]/20 overflow-hidden relative group">
          <div class="relative z-10">
            <h4 class="font-bold text-lg mb-2">Invite your team</h4>
            <p class="text-white/80 text-sm mb-4">Collaborate with your employees and freelancers in one place.</p>
            <Button variant="outline" class="w-full justify-between group/btn bg-white/10 border-white/20 text-white hover:bg-white/20">
              Send Invitations
              <ArrowRight class="h-4 w-4 group-hover/btn:translate-x-1 transition-transform" />
            </Button>
          </div>
          <!-- Decorative element -->
          <div class="absolute -right-8 -top-8 h-32 w-32 bg-white/10 rounded-full blur-2xl group-hover:scale-150 transition-transform duration-700"></div>
          <div class="absolute -left-8 -bottom-8 h-24 w-24 bg-black/10 rounded-full blur-xl"></div>
        </div>

        <!-- Activity Feed Section -->
        <ActivityFeed />
      </div>
    </div>
  </DashboardLayout>
</template>
