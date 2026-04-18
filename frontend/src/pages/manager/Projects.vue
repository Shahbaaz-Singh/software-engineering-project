<script setup>
import { ref, computed, onMounted } from 'vue';
import { 
  Plus, 
  Briefcase, 
  Layers, 
  Clock, 
  CheckCircle2,
  Rocket
} from 'lucide-vue-next';
import DashboardLayout from '../../components/layout/DashboardLayout.vue';
import { StatCard, Button } from '../../components/ui';
import ProjectCard from '../../components/projects/ProjectCard.vue';
import ProjectFilters from '../../components/projects/ProjectFilters.vue';
import CreateProjectModal from '../../components/projects/CreateProjectModal.vue';

import { managerService } from '../../services/managerService';

const isCreateModalOpen = ref(false);
const searchQuery = ref('');
const activeFilter = ref('all');

const stats = ref([
  { label: 'Active Projects', value: '0', trend: '+0', trendType: 'neutral', icon: Rocket },
  { label: 'Completion Rate', value: '0%', trend: '+0%', trendType: 'neutral', icon: CheckCircle2 },
  { label: 'Total Tasks', value: '0', trend: 'In all projects', trendType: 'neutral', icon: Layers },
]);

const categories = [
  { label: 'All Operations', value: 'all' },
  { label: 'In Progress', value: 'InProgress' },
  { label: 'Completed', value: 'Completed' },
  { label: 'Blocked', value: 'Blocked' },
];

const projects = ref([]);
const isLoading = ref(true);

const fetchProjects = async () => {
  try {
    const data = await managerService.getAllProjects();
    // Only show InProgress, Completed, or Blocked on the Projects page
    const projectData = data.filter(p => p.status !== 'Todo');
    
    projects.value = projectData.map(p => {
      // Calculate real milestone-based progress
      let progress = 0;
      if (p.milestones && p.milestones.length > 0) {
        const completed = p.milestones.filter(m => m.status.toLowerCase() === 'completed' || m.status.toLowerCase() === 'done').length;
        progress = Math.round((completed / p.milestones.length) * 100);
      } else {
        // Fallback for projects with no milestones
        progress = p.status === 'Completed' ? 100 : 0;
      }

      return {
        id: p.project_id,
        name: p.title,
        client: p.client?.name || 'Unknown',
        status: p.status,
        progress: progress,
        deadline: p.deadline ? new Date(p.deadline).toLocaleDateString() : 'No Deadline',
        team: p.team && p.team.length > 0 ? p.team.map(m => m.name) : (p.manager ? [p.manager.name] : ['Unassigned'])
      };
    });

    // Update stats based on fetched projects
    const total = projects.value.length;
    const completed = projectData.filter(p => p.status === 'Completed').length;
    const active = projectData.filter(p => p.status === 'InProgress').length;
    const completionRate = total ? Math.round((completed / total) * 100) : 0;
    
    stats.value[0].value = active.toString();
    stats.value[1].value = `${completionRate}%`;
    stats.value[2].value = projectData.reduce((acc, p) => acc + (p.task_count || 0), 0).toString();
  } catch (error) {
    console.error('Failed to fetch projects', error);
  } finally {
    isLoading.value = false;
  }
};

onMounted(fetchProjects);

const filteredProjects = computed(() => {
  let filtered = projects.value;
  
  if (activeFilter.value !== 'all') {
    // Exact match for the status value from categories
    filtered = filtered.filter(p => p.status === activeFilter.value);
  }
  
  if (searchQuery.value) {
    const query = searchQuery.value.toLowerCase();
    filtered = filtered.filter(p => 
      p.name.toLowerCase().includes(query) || 
      p.client.toLowerCase().includes(query)
    );
  }
  
  return filtered;
});
</script>

<template>
  <DashboardLayout>
    <!-- Header Section -->
    <div class="flex flex-col gap-10">
      <div class="flex flex-col md:flex-row md:items-center justify-between gap-6">
        <div>
          <div class="flex items-center gap-2 mb-2">
            <div class="h-2 w-8 bg-[var(--accent-color)] rounded-full"></div>
            <span class="text-[10px] font-black uppercase tracking-widest text-[var(--text-muted)]">Operations</span>
          </div>
          <h1 class="text-4xl font-black text-[var(--text-main)] tracking-tighter">
            Team <span class="text-[var(--accent-color)]">Projects</span>
          </h1>
          <p class="text-[var(--text-muted)] mt-2 font-medium">Tracking {{ projects.length }} active initiatives across all departments.</p>
        </div>
        
        <div class="flex items-center gap-4">
          <Button variant="outline" class="hidden sm:flex border-2 border-[var(--border-color)] hover:border-[var(--accent-color)] hover:text-[var(--accent-color)] transition-all font-black uppercase text-[10px] tracking-widest px-6 h-12">
            Export Report
          </Button>
          <Button @click="isCreateModalOpen = true" class="bg-[var(--accent-color)] hover:shadow-2xl hover:shadow-[var(--accent-color)]/40 transition-all font-black uppercase text-[10px] tracking-widest px-8 h-12 relative group overflow-hidden">
            <span class="relative z-10 flex items-center gap-2">
              <Plus class="h-4 w-4" />
              New Project
            </span>
            <div class="absolute inset-0 bg-white/20 translate-y-full group-hover:translate-y-0 transition-transform duration-300"></div>
          </Button>
        </div>
      </div>

      <CreateProjectModal :isOpen="isCreateModalOpen" @close="isCreateModalOpen = false" />

      <!-- Stats Grid -->
      <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-6">
        <StatCard 
          v-for="stat in stats" 
          :key="stat.label"
          v-bind="stat"
        />
      </div>

      <!-- Filters Section -->
      <div class="mt-4">
        <ProjectFilters 
          v-model:searchQuery="searchQuery"
          v-model:activeFilter="activeFilter"
          :categories="categories"
        />
      </div>

      <!-- Loading State -->
      <div v-if="isLoading" class="flex justify-center items-center py-20">
        <div class="animate-spin rounded-full h-12 w-12 border-b-2 border-[var(--accent-color)]"></div>
      </div>

      <!-- Projects Grid -->
      <transition-group 
        v-else
        name="project-list" 
        tag="div" 
        class="grid grid-cols-1 md:grid-cols-2 2xl:grid-cols-3 gap-8"
      >
        <ProjectCard 
          v-for="project in filteredProjects" 
          :key="project.id"
          :project="project"
        />
      </transition-group>

      <!-- Empty State -->
      <div v-if="filteredProjects.length === 0" class="flex flex-col items-center justify-center py-32 px-4">
        <div class="relative mb-8">
          <div class="absolute inset-0 bg-[var(--accent-color)]/20 blur-3xl rounded-full"></div>
          <div class="relative h-24 w-24 bg-[var(--bg-card)] border-2 border-[var(--border-color)] rounded-[2.5rem] flex items-center justify-center shadow-2xl">
            <Rocket class="h-10 w-10 text-[var(--accent-color)]" />
          </div>
        </div>
        <h3 class="text-2xl font-black text-[var(--text-main)] mb-2 tracking-tight">No projects landed here</h3>
        <p class="text-[var(--text-muted)] font-medium max-w-sm text-center">We couldn't find any projects matching your filters. Try shaking up your search query.</p>
        <Button 
          @click="searchQuery = ''; activeFilter = 'all'" 
          variant="outline" 
          class="mt-8 border-2 border-[var(--border-color)] font-black uppercase text-[10px] tracking-widest"
        >
          Reset All Filters
        </Button>
      </div>
    </div>
  </DashboardLayout>
</template>

<style scoped>
.project-list-move,
.project-list-enter-active,
.project-list-leave-active {
  transition: all 0.5s cubic-bezier(0.4, 0, 0.2, 1);
}

.project-list-enter-from,
.project-list-leave-to {
  opacity: 0;
  transform: translateY(30px) scale(0.95);
}

.project-list-leave-active {
  position: absolute;
}
</style>
