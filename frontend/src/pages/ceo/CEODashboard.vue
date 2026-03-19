<script setup>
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

const metrics = [
  {
    label: 'Total Revenue',
    value: '$1.24M',
    trend: '+12.4%',
    trendType: 'up',
    icon: DollarSign
  },
  {
    label: 'Monthly Growth',
    value: '14.2%',
    trend: '+2.1%',
    trendType: 'up',
    icon: TrendingUp
  },
  {
    label: 'Active Projects',
    value: '45',
    trend: '+4',
    trendType: 'up',
    icon: Layers
  },
  {
    label: 'Completed Projects',
    value: '128',
    trend: '+15%',
    trendType: 'up',
    icon: CheckCircle
  },
  {
    label: 'Total Clients',
    value: '320',
    trend: '+5',
    trendType: 'up',
    icon: Users
  }
];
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

      <!-- Top Metrics -->
      <section class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-5 gap-6">
        <MetricCard 
          v-for="(metric, index) in metrics" 
          :key="index"
          v-bind="metric"
        />
      </section>

      <!-- Main Content Grid -->
      <div class="grid grid-cols-1 lg:grid-cols-3 gap-8">
        <!-- Revenue Analytics -->
        <div class="lg:col-span-2">
          <RevenueChart />
        </div>

        <!-- Project Health -->
        <div>
          <ProjectStatusChart />
        </div>

        <!-- Team Workload -->
        <div class="lg:col-span-2">
          <TeamPerformanceChart />
        </div>

        <!-- Recent Activity -->
        <div class="h-full">
          <ActivityFeed />
        </div>
      </div>

      <!-- Client Insights Section -->
      <section class="grid grid-cols-1 md:grid-cols-2 gap-8">
        <div class="p-8 bg-[#5DEE92]/10 border border-[#5DEE92]/20 rounded-3xl relative overflow-hidden group">
          <div class="relative z-10 flex items-center justify-between">
            <div>
              <h3 class="text-2xl font-black text-[var(--text-main)] mb-2 transition-colors">New Clients This Month</h3>
              <p class="text-[var(--text-muted)] font-medium transition-colors">+15 new clients since Mar 1st</p>
            </div>
            <div class="text-5xl font-black text-[#5DEE92] group-hover:scale-110 transition-transform">15</div>
          </div>
          <div class="absolute -right-10 -bottom-10 w-40 h-40 bg-[#5DEE92]/10 rounded-full blur-3xl group-hover:bg-[#5DEE92]/20 transition-all"></div>
        </div>

        <div class="p-8 bg-blue-500/10 border border-blue-500/20 rounded-3xl relative overflow-hidden group">
          <div class="relative z-10 flex items-center justify-between">
            <div>
              <h3 class="text-2xl font-black text-[var(--text-main)] mb-2 transition-colors">Active vs Inactive</h3>
              <p class="text-[var(--text-muted)] font-medium transition-colors">92% retention rate this quarter</p>
            </div>
            <div class="text-5xl font-black text-blue-500 group-hover:scale-110 transition-transform">92%</div>
          </div>
          <div class="absolute -right-10 -bottom-10 w-40 h-40 bg-blue-500/10 rounded-full blur-3xl group-hover:bg-blue-500/20 transition-all"></div>
        </div>
      </section>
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
