<script setup>
import { ref } from 'vue';
import VueApexCharts from 'vue3-apexcharts';

const series = ref([
  {
    name: 'Revenue',
    data: [35000, 42000, 38000, 48000, 55000, 62000, 75000, 81000, 92000, 95000, 110000, 125000],
  },
]);

const chartOptions = ref({
  chart: {
    type: 'area',
    height: 350,
    toolbar: {
      show: false,
    },
    zoom: {
      enabled: false,
    },
  },
  colors: ['#5DEE92'],
  dataLabels: {
    enabled: false,
  },
  stroke: {
    curve: 'smooth',
    width: 3,
  },
  fill: {
    type: 'gradient',
    gradient: {
      shadeIntensity: 1,
      opacityFrom: 0.45,
      opacityTo: 0.05,
      stops: [20, 100, 100, 100],
    },
  },
  xaxis: {
    categories: ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'],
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
      formatter: (val) => `$${val / 1000}k`,
      style: {
        colors: '#94a3b8',
      },
    },
  },
  grid: {
    borderColor: '#e2e8f0',
    strokeDashArray: 4,
    padding: {
      left: 20,
      right: 20,
    },
  },
  tooltip: {
    theme: 'dark',
    y: {
      formatter: (val) => `$${val.toLocaleString()}`,
    },
  },
});
</script>

<template>
  <div class="p-6 bg-[var(--bg-card)] rounded-3xl shadow-lg border border-[var(--border-color)] transition-colors duration-300">
    <div class="flex items-center justify-between mb-6">
      <div>
        <h3 class="text-lg font-bold text-[var(--text-main)] transition-colors">Revenue Analytics</h3>
        <p class="text-sm text-[var(--text-muted)] transition-colors">Monthly revenue growth over the past year</p>
      </div>
      <div class="flex items-center gap-2">
        <span class="flex items-center gap-1 text-xs font-bold text-emerald-500 bg-emerald-500/10 px-2 py-1 rounded-full">
          +14.2% Growth
        </span>
      </div>
    </div>
    <div class="h-[350px]">
      <VueApexCharts
        type="area"
        height="100%"
        :options="chartOptions"
        :series="series"
      />
    </div>
  </div>
</template>
