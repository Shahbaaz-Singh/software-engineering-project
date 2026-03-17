<script setup>
import { ref, computed } from 'vue';
import { Plus, Globe, Star, Zap, DollarSign, Search } from 'lucide-vue-next';
import DashboardLayout from '../../components/layout/DashboardLayout.vue';
import { Button, StatCard } from '../../components/ui';
import MemberCard from '../../components/team/MemberCard.vue';
import MemberFilters from '../../components/team/MemberFilters.vue';
import MemberDetailsModal from '../../components/team/MemberDetailsModal.vue';

const searchQuery = ref('');
const activeFilter = ref('all');
const selectedMember = ref(null);
const isModalOpen = ref(false);

const stats = [
  { label: 'Network Size', value: '124', trend: 'Global', trendType: 'neutral', icon: Globe },
  { label: 'Avg Rating', value: '4.9', trend: '+0.2', trendType: 'up', icon: Star },
  { label: 'Active Now', value: '18', trend: 'Working', trendType: 'up', icon: Zap },
  { label: 'Avg Rate', value: '$45', trend: '/ hour', trendType: 'neutral', icon: DollarSign },
];

const filters = [
  { label: 'All Talent', value: 'all' },
  { label: 'Occupied', value: 'working' },
  { label: 'Free', value: 'free' },
  { label: 'Offline', value: 'offline' },
];

const freelancers = ref([
  { id: 101, name: 'Satoshi Nakamoto', role: 'Blockchain Dev', status: 'Working', projectsCount: 1, xp: 'Elite', rate: '$150/hr' },
  { id: 102, name: 'Vitalik Buterin', role: 'Smart Contract Auditor', status: 'Free', projectsCount: 0, xp: 'Master', rate: '$120/hr' },
  { id: 103, name: 'Jack Dorsey', role: 'Product Lead', status: 'Working', projectsCount: 2, xp: 'Veteran', rate: '$200/hr' },
  { id: 104, name: 'Naval Ravikant', role: 'Growth Strategist', status: 'Free', projectsCount: 0, xp: 'Elite', rate: '$500/hr' },
  { id: 105, name: 'Lex Fridman', role: 'AI Researcher', status: 'Offline', projectsCount: 0, xp: 'Expert', rate: '$300/hr' },
  { id: 106, name: 'Amjad Masad', role: 'Cloud Architect', status: 'Working', projectsCount: 3, xp: 'Elite', rate: '$180/hr' },
]);

const filteredFreelancers = computed(() => {
  let filtered = freelancers.value;
  if (activeFilter.value !== 'all') {
    filtered = filtered.filter(f => f.status.toLowerCase() === activeFilter.value);
  }
  if (searchQuery.value) {
    const query = searchQuery.value.toLowerCase();
    filtered = filtered.filter(f => f.name.toLowerCase().includes(query) || f.role.toLowerCase().includes(query));
  }
  return filtered;
});

const openDetails = (member) => {
  selectedMember.value = member;
  isModalOpen.value = true;
};
</script>

<template>
  <DashboardLayout>
    <div class="flex flex-col gap-10">
      <!-- Header -->
      <div class="flex flex-col md:flex-row md:items-center justify-between gap-6">
        <div>
          <div class="flex items-center gap-2 mb-3">
            <div class="h-2 w-8 bg-violet-500 rounded-full"></div>
            <span class="text-[10px] font-black uppercase tracking-widest text-[var(--text-muted)]">External Talent</span>
          </div>
          <h1 class="text-4xl font-black text-[var(--text-main)] tracking-tighter">
            Global <span class="text-violet-500">Freelancers</span>
          </h1>
          <p class="text-[var(--text-muted)] mt-2 font-medium">Access our verified pool of specialized talent on-demand.</p>
        </div>

        <Button class="bg-violet-600 hover:bg-violet-700 h-14 px-8 rounded-3xl font-black uppercase tracking-widest text-[10px] shadow-2xl shadow-violet-500/30 group overflow-hidden relative">
          <span class="relative z-10 flex items-center gap-2">
            <Plus class="h-5 w-5" />
            Hire Talent
          </span>
          <div class="absolute inset-0 bg-white/10 translate-y-full group-hover:translate-y-0 transition-transform duration-500"></div>
        </Button>
      </div>

      <!-- Stats -->
      <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-6">
        <StatCard v-for="s in stats" :key="s.label" v-bind="s" />
      </div>

      <!-- Filters -->
      <MemberFilters 
        v-model:searchQuery="searchQuery"
        v-model:activeFilter="activeFilter"
        :filters="filters"
        title="Freelancer"
      />

      <!-- Freelancers Grid -->
      <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4 gap-8">
        <transition-group name="member-list">
          <MemberCard 
            v-for="freelancer in filteredFreelancers" 
            :key="freelancer.id" 
            :member="freelancer" 
            @view-details="openDetails"
            type="freelancer"
          />
        </transition-group>
      </div>

      <!-- Details Modal -->
      <MemberDetailsModal 
        :isOpen="isModalOpen" 
        :member="selectedMember" 
        @close="isModalOpen = false" 
      />

      <!-- Empty State -->
      <div v-if="filteredFreelancers.length === 0" class="flex flex-col items-center justify-center py-32 px-4">
        <div class="relative mb-8">
          <div class="absolute inset-0 bg-violet-500/20 blur-3xl rounded-full"></div>
          <div class="relative h-24 w-24 bg-[var(--bg-card)] border-2 border-[var(--border-color)] rounded-[2.5rem] flex items-center justify-center shadow-2xl">
            <Search class="h-10 w-10 text-[var(--text-muted)]" />
          </div>
        </div>
        <h3 class="text-2xl font-black text-[var(--text-main)] mb-2 tracking-tight">Talent Not Found</h3>
        <p class="text-[var(--text-muted)] font-medium max-w-sm text-center">We couldn't find any freelancers matching your criteria. Try adjusting your search.</p>
        <Button 
          @click="searchQuery = ''; activeFilter = 'all'" 
          variant="outline" 
          class="mt-8 border-2 border-[var(--border-color)] font-black uppercase text-[10px] tracking-widest px-8"
        >
          Reset Filters
        </Button>
      </div>
    </div>
  </DashboardLayout>
</template>

<style scoped>
.member-list-enter-active,
.member-list-leave-active {
  transition: all 0.5s ease;
}
.member-list-enter-from,
.member-list-leave-to {
  opacity: 0;
  transform: translateY(30px) scale(0.9);
}
</style>
