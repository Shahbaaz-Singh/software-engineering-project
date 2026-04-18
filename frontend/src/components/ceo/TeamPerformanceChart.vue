<script setup>
import { ref, computed } from 'vue';
import VueApexCharts from 'vue3-apexcharts';

const props = defineProps({
  categories: {
    type: Array,
    default: () => ['Team A', 'Team B', 'Team C', 'Team D', 'Team E', 'Team F']
  },
  series: {
    type: Array,
    default: () => [
      { name: 'Completed Tasks', data: [44, 55, 41, 67, 22, 43] },
      { name: 'Ongoing Tasks', data: [13, 23, 20, 8, 13, 27] }
    ]
  }
});

const chartOptions = computed(() => ({
  chart: {
    type: 'bar',
    height: 350,
    stacked: true,
    toolbar: {
      show: false,
    },
  },
  colors: ['#5DEE92', '#3b82f6'],
  plotOptions: {
    bar: {
      horizontal: false,
      borderRadius: 10,
      columnWidth: '45%',
    },
  },
  xaxis: {
    categories: props.categories,
    axisBorder: {
      show: false,
    },
    axisTicks: {
      show: false,
    },
    labels: {
      style: {
        colors: '#94a3b8',
      },
    },
  },
  yaxis: {
    labels: {
      style: {
        colors: '#94a3b8',
      },
    },
  },
  legend: {
    position: 'top',
    horizontalAlign: 'left',
    markers: {
      radius: 4,
    },
    labels: {
      colors: '#94a3b8',
    },
  },
  fill: {
    opacity: 1,
  },
  grid: {
    borderColor: '#e2e8f0',
    strokeDashArray: 4,
  },
  tooltip: {
    theme: 'dark',
  },
}));
</script>

<template>
  <div class="p-6 bg-[var(--bg-card)] rounded-3xl shadow-lg border border-[var(--border-color)] transition-colors duration-300">
    <div class="mb-6">
      <h3 class="text-lg font-bold text-[var(--text-main)] transition-colors">Team Workload</h3>
      <p class="text-sm text-[var(--text-muted)] transition-colors">Completed vs Ongoing tasks per team</p>
    </div>
    <div class="h-[350px]">
      <VueApexCharts
        type="bar"
        height="100%"
        :options="chartOptions"
        :series="props.series"
      />
    </div>
  </div>
</template>
