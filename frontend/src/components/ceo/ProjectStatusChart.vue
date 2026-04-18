<script setup>
import { ref, computed } from 'vue';
import VueApexCharts from 'vue3-apexcharts';

const props = defineProps({
  series: {
    type: Array,
    default: () => [0, 0, 0]
  },
  labels: {
    type: Array,
    default: () => ['Active', 'Completed', 'Delayed']
  }
});

const totalProjects = computed(() => {
  return props.series.reduce((a, b) => a + b, 0).toString();
});

const chartOptions = computed(() => ({
  chart: {
    type: 'donut',
    height: 300,
  },
  labels: props.labels,
  colors: ['#5DEE92', '#3b82f6', '#f43f5e'],
  plotOptions: {
    pie: {
      donut: {
        size: '70%',
        labels: {
          show: true,
          total: {
            show: true,
            label: 'Total Projects',
            color: '#64748b',
            formatter: () => totalProjects.value,
          },
        },
      },
    },
  },
  dataLabels: {
    enabled: false,
  },
  legend: {
    position: 'bottom',
    horizontalAlign: 'center',
    markers: {
      radius: 4,
    },
    labels: {
      colors: '#94a3b8',
    },
  },
  stroke: {
    show: false,
  },
  tooltip: {
    theme: 'dark',
  },
}));
</script>

<template>
  <div class="p-6 bg-[var(--bg-card)] rounded-3xl shadow-lg border border-[var(--border-color)] transition-colors duration-300">
    <div class="mb-6">
      <h3 class="text-lg font-bold text-[var(--text-main)] transition-colors">Project Health</h3>
      <p class="text-sm text-[var(--text-muted)] transition-colors">Overview of project statuses</p>
    </div>
    <div class="h-[300px]">
      <VueApexCharts
        type="donut"
        height="100%"
        :options="chartOptions"
        :series="props.series"
      />
    </div>
  </div>
</template>
