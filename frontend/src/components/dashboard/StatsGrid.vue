<script setup>
import { Briefcase, CheckCircle, Clock, Star } from 'lucide-vue-next';
import StatCard from '../ui/StatCard.vue';
import { computed } from 'vue';

const props = defineProps({
  stats: {
    type: Array,
    required: true
  }
});
</script>

<template>
  <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
    <StatCard
      v-for="stat in stats"
      :key="stat.label"
      :label="stat.label"
      :value="stat.value"
      :trend="stat.trend"
      :trend-type="stat.trendType"
      :icon="stat.icon"
    />
  </div>
</template>
