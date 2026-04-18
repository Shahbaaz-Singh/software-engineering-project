<script setup>
import { 
  Plus, 
  Search, 
  Filter, 
  LayoutGrid, 
  List, 
  ArrowRight,
  TrendingUp,
  Briefcase
} from 'lucide-vue-next';
import { Button, Card, Badge } from '../../components/ui';
import DashboardLayout from '../../components/layout/DashboardLayout.vue';
import ProjectCard from '../../components/client/ProjectCard.vue';
import { ref, computed, onMounted, watch } from 'vue';
import { getMyProjects } from '../../services/clientService';

const projects = ref([]);
const loading = ref(true);
const error = ref(null);
const searchQuery = ref('');
const selectedStatus = ref('All');
const statuses = ['All', 'Todo', 'InProgress', 'Completed', 'Blocked']; // CHANGED: match backend status enum

const filteredProjects = computed(() => {
  return projects.value.filter(project => {
    const matchesSearch = project.title.toLowerCase().includes(searchQuery.value.toLowerCase());
    const matchesStatus = selectedStatus.value === 'All' || project.status === selectedStatus.value;
    return matchesSearch && matchesStatus;
  });
});

const refreshProjects = async () => {
  loading.value = true;
  try {
    const params = {};
    if (selectedStatus.value !== 'All') params.status = selectedStatus.value;
    projects.value = await getMyProjects(params);
  } catch (err) {
    error.value = 'Failed to load projects';
    console.error(err);
  } finally {
    loading.value = false;
  }
};

onMounted(refreshProjects);

// FINAL FIX: Watch selectedStatus to make filtering instant without manual refresh
watch(selectedStatus, refreshProjects);
</script>

<template>
  <DashboardLayout>
    <div class="space-y-12">
      <!-- Header -->
      <div class="flex flex-col md:flex-row items-end justify-between gap-8 border-b-2 border-[var(--border-color)] pb-12">
        <div class="space-y-3">
          <h1 class="text-6xl font-black text-[var(--text-main)] tracking-tighter uppercase italic leading-none flex items-center gap-4">
            All <span class="text-[var(--accent-color)] stroke-text">Projects</span>
          </h1>
          <p class="text-xs font-bold text-[var(--text-muted)] uppercase tracking-[0.2em] bg-[var(--bg-card)] px-4 py-2 rounded-full border border-[var(--border-color)] inline-block opacity-80">
            Tracking {{ filteredProjects.length }} active assignments • High Performance
          </p>
        </div>
        <router-link to="/client/request">
          <Button variant="primary" class="rounded-2xl px-8 py-5 h-auto text-sm font-black uppercase tracking-widest shadow-[0_0_20px_rgba(93,238,146,0.3)] hover:scale-105 transition-all flex items-center gap-3">
            <Plus class="h-5 w-5 stroke-[3]" />
            New Project Request
          </Button>
        </router-link>
      </div>

      <!-- Filters -->
      <div class="flex flex-col md:flex-row gap-6 p-8 bg-[var(--bg-card)]/30 rounded-[3rem] border border-[var(--border-color)]/60 backdrop-blur-md sticky top-4 z-20">
        <div class="flex-1 relative group">
          <Search class="absolute left-6 top-1/2 -translate-y-1/2 h-5 w-5 text-[var(--text-muted)] group-focus-within:text-[var(--accent-color)] transition-colors" />
          <input 
            v-model="searchQuery"
            type="text" 
            placeholder="SEARCH PROJECTS..." 
            class="w-full bg-[var(--bg-main)]/50 border border-[var(--border-color)] rounded-2xl py-4 pl-16 pr-6 text-sm font-bold text-[var(--text-main)] placeholder-[var(--text-muted)] focus:outline-none focus:ring-2 focus:ring-[var(--accent-color)] focus:border-transparent transition-all uppercase tracking-widest"
          />
        </div>
        <div class="flex gap-4">
          <div class="flex p-1.5 bg-[var(--bg-main)]/50 border border-[var(--border-color)] rounded-2.5xl backdrop-blur-xl shrink-0 overflow-x-auto">
            <button 
              v-for="status in statuses" 
              :key="status"
              @click="selectedStatus = status"
              class="px-5 py-2.5 rounded-2xl text-[10px] font-black uppercase tracking-widest transition-all whitespace-nowrap"
              :class="[
                selectedStatus === status 
                  ? 'bg-[var(--accent-color)] text-black shadow-lg shadow-[var(--accent-color)]/20 hover:scale-105' 
                  : 'text-[var(--text-muted)] hover:text-[var(--text-main)] hover:bg-[var(--bg-main)]'
              ]"
            >
              {{ status }}
            </button>
          </div>
        </div>
      </div>

      <div v-if="loading" class="text-center py-20">Loading projects...</div>
      <div v-if="error" class="text-center py-20 text-red-500">{{ error }}</div>

      <!-- Projects Grid -->
      <div v-if="!loading && !error" class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-10 animate-fade-in">
        <div v-if="filteredProjects.length === 0" class="col-span-full py-32 flex flex-col items-center justify-center text-center space-y-6">
          <div class="h-24 w-24 rounded-full bg-[var(--bg-card)] border-4 border-dashed border-[var(--border-color)] flex items-center justify-center text-[var(--text-muted)] grayscale opacity-50">
            <Briefcase class="h-10 w-10" />
          </div>
          <div>
            <h3 class="text-2xl font-black text-[var(--text-main)] uppercase italic">No Matches Found</h3>
            <p class="text-xs font-bold text-[var(--text-muted)] uppercase tracking-widest mt-2">Try adjusting your search filters</p>
          </div>
        </div>
        
        <ProjectCard 
          v-for="(project, idx) in filteredProjects" 
          :key="project.project_id" 
          :project="project"
          class="animate-slide-up"
          :style="{ animationDelay: `${idx * 150}ms` }"
        />
      </div>
    </div>
  </DashboardLayout>
</template>

<style scoped>
.stroke-text {
  -webkit-text-stroke: 1px var(--accent-color);
  color: transparent;
}

@keyframes fade-in {
  from { opacity: 0; }
  to { opacity: 1; }
}

@keyframes slide-up {
  from { opacity: 0; transform: translateY(40px); }
  to { opacity: 1; transform: translateY(0); }
}

.animate-fade-in {
  animation: fade-in 0.8s ease-out;
}

.animate-slide-up {
  animation: slide-up 0.6s cubic-bezier(0.23, 1, 0.32, 1) forwards;
}

::-webkit-scrollbar {
  display: none;
}
</style>
