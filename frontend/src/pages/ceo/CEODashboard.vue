<script setup>
import { ref, onMounted } from 'vue';
import { 
  DollarSign, 
  TrendingUp, 
  Layers, 
  CheckCircle, 
  Users 
} from 'lucide-vue-next';
import DashboardLayout from '@/components/layout/DashboardLayout.vue';
import MetricCard from '@/components/ceo/MetricCard.vue';
import RevenueChart from '@/components/ceo/RevenueChart.vue';
import ProjectStatusChart from '@/components/ceo/ProjectStatusChart.vue';
import TeamPerformanceChart from '@/components/ceo/TeamPerformanceChart.vue';
import ActivityFeed from '@/components/ceo/ActivityFeed.vue';

const iconMap = {
  DollarSign,
  TrendingUp,
  Layers,
  CheckCircle,
  Users
};

const dashboardData = ref(null);
const isLoading = ref(true);

onMounted(async () => {
  try {
    const token = localStorage.getItem('auth-token');
    const response = await fetch('http://localhost:5000/api/ceo/dashboard', {
      headers: {
        'Authorization': `Bearer ${token}`
      }
    });
    
    if (response.ok) {
      const data = await response.json();
      // Map icon strings to components for metrics
      data.metrics = data.metrics.map(m => ({
        ...m,
        icon: iconMap[m.iconName] || DollarSign
      }));
      dashboardData.value = data;
    } else {
      console.error('Failed to fetch dashboard data');
    }
  } catch (error) {
    console.error('Error fetching dashboard data:', error);
  } finally {
    isLoading.value = false;
  }
});
</script>

<template>
  <DashboardLayout>
    <div class="space-y-10 animate-fade-in">
      <!-- Header -->
      <header class="flex flex-col md:flex-row md:items-end justify-between gap-6">
        <div class="space-y-2">
          <h1 class="text-4xl font-black text-[var(--text-main)] tracking-tighter transition-colors">Executive Dashboard</h1>
          <p class="text-[var(--text-muted)] font-medium transition-colors">Strategic overview of agency performance and growth.</p>
        </div>
      </header>

      <!-- Loading View -->
      <div v-if="isLoading" class="flex justify-center items-center h-64">
        <div class="animate-spin rounded-full h-12 w-12 border-b-2 border-[#5DEE92]"></div>
      </div>

      <!-- Dashboard Content -->
      <template v-else-if="dashboardData">
        <!-- Top Metrics -->
        <section class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-6">
          <MetricCard 
            v-for="(metric, index) in dashboardData.metrics" 
            :key="index"
            v-bind="metric"
          />
        </section>

        <!-- Main Content Grid -->
        <div class="grid grid-cols-1 lg:grid-cols-3 gap-8">
          <!-- Revenue Analytics -->
          <div class="lg:col-span-2">
            <RevenueChart 
              :series="dashboardData.revenue_chart.series"
              :categories="dashboardData.revenue_chart.categories"
            />
          </div>

          <!-- Project Health -->
          <div>
            <ProjectStatusChart 
              :series="dashboardData.project_health.series"
              :labels="dashboardData.project_health.labels"
            />
          </div>

          <!-- Team Workload -->
          <div class="lg:col-span-2">
            <TeamPerformanceChart 
              :series="dashboardData.team_workload.series"
              :categories="dashboardData.team_workload.categories"
            />
          </div>

          <!-- Recent Activity -->
          <div class="h-full">
            <ActivityFeed 
              :activities="dashboardData.recent_activity"
            />
          </div>
        </div>

        <!-- Client Insights Section -->
        <section class="grid grid-cols-1 md:grid-cols-2 gap-8">
        <div class="p-8 bg-[#5DEE92]/10 border border-[#5DEE92]/20 rounded-3xl relative overflow-hidden group">
          <div class="relative z-10 flex items-center justify-between">
            <div>
              <h3 class="text-2xl font-black text-[var(--text-main)] mb-2 transition-colors">New Clients This Month</h3>
              <p class="text-[var(--text-muted)] font-medium transition-colors">+{{ dashboardData.client_insights?.new_clients || 0 }} new clients this month</p>
            </div>
            <div class="text-5xl font-black text-[#5DEE92] group-hover:scale-110 transition-transform">{{ dashboardData.client_insights?.new_clients || 0 }}</div>
          </div>
          <div class="absolute -right-10 -bottom-10 w-40 h-40 bg-[#5DEE92]/10 rounded-full blur-3xl group-hover:bg-[#5DEE92]/20 transition-all"></div>
        </div>

        <div class="p-8 bg-blue-500/10 border border-blue-500/20 rounded-3xl relative overflow-hidden group">
          <div class="relative z-10 flex items-center justify-between">
            <div>
              <h3 class="text-2xl font-black text-[var(--text-main)] mb-2 transition-colors">Active vs Inactive</h3>
              <p class="text-[var(--text-muted)] font-medium transition-colors">Clients with running vs stopped projects</p>
            </div>
            <div class="text-4xl font-black text-blue-500 group-hover:scale-110 transition-transform flex gap-2">
              <span>{{ dashboardData.client_insights?.active_clients || 0 }}</span>
              <span class="text-[var(--text-muted)] text-3xl">/</span>
              <span class="text-rose-500/80">{{ dashboardData.client_insights?.inactive_clients || 0 }}</span>
            </div>
          </div>
          <div class="absolute -right-10 -bottom-10 w-40 h-40 bg-blue-500/10 rounded-full blur-3xl group-hover:bg-blue-500/20 transition-all"></div>
        </div>
      </section>
      </template>
    </div>
  </DashboardLayout>
</template>

<style scoped>
.animate-fade-in {
  animation: fadeIn 0.8s ease-out forwards;
}

@keyframes fadeIn {
  from {
    opacity: 0;
    transform: translateY(20px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

/* Custom scrollbar for some containers */
::-webkit-scrollbar {
  width: 6px;
}
::-webkit-scrollbar-track {
  background: transparent;
}
::-webkit-scrollbar-thumb {
  background: #e2e8f0;
  border-radius: 10px;
}
</style>
