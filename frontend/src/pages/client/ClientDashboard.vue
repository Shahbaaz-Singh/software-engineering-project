<script setup>
import { 
  Plus, 
  Search, 
  Filter, 
  ArrowUpRight, 
  Clock, 
  TrendingUp,
  Briefcase,
  CheckCircle,
  IndianRupee
} from 'lucide-vue-next';
import { 
  StatCard, 
  Button, 
  Card, 
  Badge 
} from '../../components/ui';
import DashboardLayout from '../../components/layout/DashboardLayout.vue';
import ProjectCard from '../../components/client/ProjectCard.vue';
import { ref, onMounted } from 'vue';
import { getDashboardStats, getMyProjects } from '../../services/clientService';

const stats = ref(null);
const ongoingProjects = ref([]);
const recentActivity = ref([]); // CHANGED: added missing ref used in template
const loading = ref(true);
const error = ref(null);

onMounted(async () => {
  try {
    const [statsData, projectsData] = await Promise.all([
      getDashboardStats(),
      getMyProjects({ status: 'InProgress' }) // CHANGED: backend uses 'InProgress' not 'ongoing'
    ]);
    // CHANGED: transform flat backend JSON {total_projects, ...} into array for StatsGrid v-for
    stats.value = [
      { label: 'Total Projects', value: String(statsData.total_projects || 0), icon: 'Briefcase' },
      { label: 'Pending', value: String(statsData.pending_requests || 0), icon: 'Clock' },
      { label: 'Completed', value: String(statsData.completed_projects || 0), icon: 'CheckCircle' },
      { label: 'Budget Spent', value: `₹${Number(statsData.total_budget_spent || 0).toLocaleString()}`, icon: 'IndianRupee' }
    ];
    ongoingProjects.value = projectsData.slice(0, 2);
    // CHANGED: build recentActivity from real projects data
    recentActivity.value = projectsData.slice(0, 4).map((p, i) => ({
      id: p.project_id, text: `Project "${p.title}" — ${p.status}`,
      time: new Date(p.created_at).toLocaleDateString(), type: i % 2 === 0 ? 'update' : 'progress'
    }));
  } catch (err) {
    error.value = 'Failed to load dashboard data';
    console.error(err);
  } finally {
    loading.value = false;
  }
});

const getIcon = (iconName) => {
  switch (iconName) {
    case 'Briefcase': return Briefcase;
    case 'Clock': return Clock;
    case 'CheckCircle': return CheckCircle;
    case 'IndianRupee': return IndianRupee;
    default: return Briefcase;
  }
};
</script>

<template>
  <DashboardLayout>
    <div class="space-y-12">
      <!-- Header Section -->
      <div class="flex flex-col md:flex-row md:items-end justify-between gap-8 animate-fade-in-up">
        <div class="space-y-2">
          <h1 class="text-6xl font-black text-[var(--text-main)] tracking-tighter leading-none flex items-center gap-4">
            WELCOME <span class="text-[var(--accent-color)] stroke-text">CLIENT</span>
          </h1>
          <p class="text-xs font-bold text-[var(--text-muted)] uppercase tracking-widest bg-[var(--bg-card)] px-4 py-2 rounded-full border border-[var(--border-color)] inline-block">
            Your CreativeCloud Dashboard • Real-time Monitoring
          </p>
        </div>
        <div class="flex items-center gap-4">
          <router-link to="/client/request">
            <Button variant="primary" class="rounded-2xl px-6 py-4 h-auto text-sm font-black uppercase tracking-widest shadow-[0_0_20px_rgba(93,238,146,0.25)] hover:scale-105 transition-all">
              <Plus class="h-5 w-5 mr-3 stroke-[3]" />
              New Project Request
            </Button>
          </router-link>
        </div>
      </div>

      <div v-if="loading" class="text-center py-20">Loading dashboard...</div>
      <div v-if="error" class="text-center py-20 text-red-500">{{ error }}</div>

      <!-- Stats Grid -->
      <div v-if="!loading && !error && stats" class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-8">
        <StatCard 
          v-for="(stat, idx) in stats" 
          :key="stat.label"
          :label="stat.label"
          :value="stat.value"
          :icon="getIcon(stat.icon)"
          class="border border-[var(--border-color)]/60 bg-[var(--bg-card)]/40 hover:bg-[var(--bg-card)] transition-all duration-300 transform hover:-translate-y-2"
          :style="{ transitionDelay: `${idx * 100}ms` }"
        />
      </div>

      <div class="grid grid-cols-1 lg:grid-cols-3 gap-10">
        <!-- Recent Projects -->
        <div class="lg:col-span-2 space-y-8">
          <div class="flex items-center justify-between border-b-2 border-[var(--border-color)] pb-4">
            <h2 class="text-2xl font-black text-[var(--text-main)] tracking-tight uppercase italic flex items-center gap-3">
              <TrendingUp class="h-6 w-6 text-[var(--accent-color)]" />
              Ongoing Projects
            </h2>
            <router-link to="/client/projects" class="text-xs font-black text-[var(--accent-color)] uppercase tracking-widest hover:translate-x-1 transition-transform inline-flex items-center">
              View All <ArrowUpRight class="h-4 w-4 ml-1" />
            </router-link>
          </div>
          
          <div class="grid grid-cols-1 md:grid-cols-2 gap-8">
            <ProjectCard 
              v-for="project in ongoingProjects" 
              :key="project.project_id" 
              :project="project" 
            />
          </div>
        </div>

        <!-- Recent Activity -->
        <div class="space-y-8">
          <div class="border-b-2 border-[var(--border-color)] pb-4">
            <h2 class="text-2xl font-black text-[var(--text-main)] tracking-tight uppercase italic flex items-center gap-3">
              <Clock class="h-6 w-6 text-[var(--accent-color)]" />
              Activity
            </h2>
          </div>

          <Card class="bg-[var(--bg-card)]/30 border-[var(--border-color)] border-solid p-6 rounded-[2.5rem]">
            <div class="space-y-8">
              <div v-for="activity in recentActivity" :key="activity.id" class="flex gap-4 group cursor-pointer">
                <div class="h-10 w-10 flex-shrink-0 rounded-2xl bg-[var(--bg-main)] border border-[var(--border-color)] flex items-center justify-center text-[var(--accent-color)] group-hover:scale-110 transition-all shadow-md">
                  <Clock v-if="activity.type === 'update'" class="h-4 w-4" />
                  <TrendingUp v-else class="h-4 w-4" />
                </div>
                <div class="flex-1 space-y-1">
                  <p class="text-xs font-bold text-[var(--text-main)] leading-tight group-hover:text-[var(--accent-color)] transition-colors line-clamp-2 uppercase tracking-tight">
                    {{ activity.text }}
                  </p>
                  <span class="text-[10px] font-black text-[var(--text-muted)] italic opacity-60 uppercase">{{ activity.time }}</span>
                </div>
              </div>
            </div>
            
          </Card>
        </div>
      </div>
    </div>
  </DashboardLayout>
</template>

<style scoped>
.stroke-text {
  -webkit-text-stroke: 1px var(--accent-color);
  color: transparent;
}

@keyframes fade-in-up {
  from {
    opacity: 0;
    transform: translateY(20px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

.animate-fade-in-up {
  animation: fade-in-up 0.6s ease-out forwards;
}
</style>