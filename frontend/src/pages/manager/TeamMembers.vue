<script setup>
import { ref, computed } from 'vue';
import { Plus, Users, UserCheck, Zap, Coffee, Moon } from 'lucide-vue-next';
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
  { label: 'Total Squad', value: '14', trend: 'Full-time', trendType: 'neutral', icon: Users },
  { label: 'Deployed', value: '9', trend: '64%', trendType: 'up', icon: UserCheck },
  { label: 'Bench Energy', value: '3', trend: 'Ready', trendType: 'neutral', icon: Coffee },
  { label: 'Squad XP', value: 'S+', trend: 'Top Tier', trendType: 'up', icon: Zap },
];

const filters = [
  { label: 'All Unit', value: 'all' },
  { label: 'Working', value: 'working' },
  { label: 'Free', value: 'free' },
  { label: 'Offline', value: 'offline' },
];

const teamMembers = ref([
  { id: 1, name: 'Alice Smith', role: 'Lead UI/UX', status: 'Working', projectsCount: 3, xp: 'Elite' },
  { id: 2, name: 'Bob Jones', role: 'Fullstack Dev', status: 'Free', projectsCount: 0, xp: 'Pro' },
  { id: 3, name: 'Charlie Brown', role: 'Brand Strategist', status: 'Working', projectsCount: 1, xp: 'Veteran' },
  { id: 4, name: 'Diana Prince', role: 'Project Manager', status: 'Working', projectsCount: 4, xp: 'Elite' },
  { id: 5, name: 'Edward Norton', role: 'Backend Architect', status: 'Offline', projectsCount: 2, xp: 'Elite' },
  { id: 6, name: 'Fiona Gallagher', role: 'QA Engine', status: 'Free', projectsCount: 0, xp: 'Master' },
  { id: 7, name: 'George Miller', role: 'Product Designer', status: 'Working', projectsCount: 2, xp: 'Pro' },
  { id: 8, name: 'Hannah Abbott', role: 'Frontend Dev', status: 'Working', projectsCount: 2, xp: 'Pro' },
]);

const filteredMembers = computed(() => {
  let filtered = teamMembers.value;
  if (activeFilter.value !== 'all') {
    filtered = filtered.filter(m => m.status.toLowerCase() === activeFilter.value);
  }
  if (searchQuery.value) {
    const query = searchQuery.value.toLowerCase();
    filtered = filtered.filter(m => m.name.toLowerCase().includes(query) || m.role.toLowerCase().includes(query));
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
            <div class="h-2 w-8 bg-[var(--accent-color)] rounded-full"></div>
            <span class="text-[10px] font-black uppercase tracking-widest text-[var(--text-muted)]">Human Resources</span>
          </div>
          <h1 class="text-4xl font-black text-[var(--text-main)] tracking-tighter">
            Internal <span class="text-[var(--accent-color)]">Squad</span>
          </h1>
          <p class="text-[var(--text-muted)] mt-2 font-medium">Managing your elite core team and their deployments.</p>
        </div>

        <Button class="bg-[var(--accent-color)] h-14 px-8 rounded-3xl font-black uppercase tracking-widest text-[10px] shadow-2xl shadow-[var(--accent-color)]/30 group overflow-hidden relative">
          <span class="relative z-10 flex items-center gap-2">
            <Plus class="h-5 w-5" />
            Recruit Member
          </span>
          <div class="absolute inset-0 bg-white/20 translate-y-full group-hover:translate-y-0 transition-transform duration-500"></div>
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
        title="Member"
      />

      <!-- Members Grid -->
      <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4 gap-8">
        <transition-group name="member-list">
          <MemberCard 
            v-for="member in filteredMembers" 
            :key="member.id" 
            :member="member" 
            @view-details="openDetails"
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
      <div v-if="filteredMembers.length === 0" class="flex flex-col items-center justify-center py-32 px-4">
        <div class="relative mb-8">
          <div class="absolute inset-0 bg-[var(--accent-color)]/20 blur-3xl rounded-full"></div>
          <div class="relative h-24 w-24 bg-[var(--bg-card)] border-2 border-[var(--border-color)] rounded-[2.5rem] flex items-center justify-center shadow-2xl">
            <Users class="h-10 w-10 text-[var(--text-muted)]" />
          </div>
        </div>
        <h3 class="text-2xl font-black text-[var(--text-main)] mb-2 tracking-tight">Ghost Town</h3>
        <p class="text-[var(--text-muted)] font-medium max-w-sm text-center">No unit found with those parameters. Try a different frequency.</p>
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
