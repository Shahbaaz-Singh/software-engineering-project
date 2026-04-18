<script setup>
import { ref, computed, onMounted } from 'vue';
import { Plus, Globe, Star, Zap, DollarSign, Search } from 'lucide-vue-next';
import DashboardLayout from '../../components/layout/DashboardLayout.vue';
import { Button, StatCard } from '../../components/ui';
import MemberCard from '../../components/team/MemberCard.vue';
import MemberFilters from '../../components/team/MemberFilters.vue';
import MemberDetailsModal from '../../components/team/MemberDetailsModal.vue';

import { managerService } from '../../services/managerService';

const searchQuery = ref('');
const activeFilter = ref('all');
const selectedMember = ref(null);
const isModalOpen = ref(false);

const stats = ref([
  { label: 'Network Size', value: '0', trend: 'Global', trendType: 'neutral', icon: Globe },
  { label: 'Avg Rating', value: '4.9', trend: '+0.2', trendType: 'up', icon: Star },
  { label: 'Active Now', value: '0', trend: 'Working', trendType: 'up', icon: Zap },
]);

const filters = [
  { label: 'All Talent', value: 'all' },
  { label: 'Occupied', value: 'working' },
  { label: 'Free', value: 'free' },
  { label: 'Offline', value: 'offline' },
];

const freelancers = ref([]);
const isLoading = ref(true);

const fetchFreelancers = async () => {
  try {
    const data = await managerService.getFreelancers();
    freelancers.value = data.map(u => ({
      id: u.user_id,
      name: u.name,
      email: u.email,
      role: u.skills || 'Freelancer',
      status: (u.active_task_count > 0 || u.project_count > 0) ? 'Working' : 'Free',
      projectsCount: u.project_count || 0,
      xp: u.project_count > 5 ? 'Senior' : (u.project_count > 2 ? 'Mid' : 'Entry'),
      rate: u.company || 'N/A', 
      skills: u.skills ? u.skills.split(',') : [],
      bio: u.bio,
      rating: u.rating || 5.0
    }));
    
    const total = freelancers.value.length;
    const active = freelancers.value.filter(f => f.status === 'Working').length;
    const avgRating = total > 0 ? (freelancers.value.reduce((acc, f) => acc + f.rating, 0) / total).toFixed(1) : '0';
    
    stats.value[0].value = total.toString();
    stats.value[1].value = avgRating;
    stats.value[2].value = active.toString();
  } catch (error) {
    console.error('Failed to fetch freelancers', error);
  } finally {
    isLoading.value = false;
  }
};

onMounted(fetchFreelancers);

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

        <Button @click="$router.push('/create-user')" class="bg-violet-600 hover:bg-violet-700 h-14 px-8 rounded-3xl font-black uppercase tracking-widest text-[10px] shadow-2xl shadow-violet-500/30 group overflow-hidden relative">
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

      <!-- Loading State -->
      <div v-if="isLoading" class="flex justify-center items-center py-20">
        <div class="animate-spin rounded-full h-12 w-12 border-b-2 border-violet-500"></div>
      </div>

      <!-- Freelancers Grid -->
      <div v-else class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4 gap-8">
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
