<script setup>
import { onMounted, ref, computed } from 'vue';
import { Search } from 'lucide-vue-next';
import DashboardLayout from '../../components/layout/DashboardLayout.vue';
import { Button } from '../../components/ui';
import RequestCard from '../../components/requests/RequestCard.vue';
import RequestFilters from '../../components/requests/RequestFilters.vue';
import CreateRequestModal from '../../components/requests/CreateRequestModal.vue';
import { managerService } from '../../services/managerService';

const isCreateModalOpen = ref(false);
const searchQuery = ref('');
const activeFilter = ref('all');
const isLoading = ref(true);

const filters = [
  { label: 'All Requests', value: 'all' },
  { label: 'Pending', value: 'Todo' },
  { label: 'In Progress', value: 'InProgress' },
  { label: 'Completed', value: 'Completed' },
  { label: 'Blocked', value: 'Blocked' },
];

const requests = ref([]);

const fetchRequests = async () => {
  try {
    const data = await managerService.getPendingRequests();
    requests.value = data.map(r => ({
      id: r.project_id,
      client: r.client?.name || 'Unknown',
      project: r.title,
      status: r.status,
      date: new Date(r.created_at).toLocaleDateString(),
      requester: r.client?.name || 'Unknown',
      priority: r.priority,
      budget: r.budget ? new Intl.NumberFormat('en-IN', { style: 'currency', currency: 'INR', maximumFractionDigits: 0 }).format(r.budget) : 'N/A',
      budgetRaw: r.budget,
      description: r.description || r.ai_summary
    }));
  } catch (err) {
    console.error('Failed to fetch requests', err);
  } finally {
    isLoading.value = false;
  }
};

onMounted(fetchRequests);

const filteredRequests = computed(() => {
  let filtered = requests.value;
  
  if (activeFilter.value !== 'all') {
    filtered = filtered.filter(req => req.status === activeFilter.value);
  }
  
  if (searchQuery.value) {
    const query = searchQuery.value.toLowerCase();
    filtered = filtered.filter(req => 
      req.project.toLowerCase().includes(query) || 
      req.client.toLowerCase().includes(query) ||
      req.requester.toLowerCase().includes(query)
    );
  }
  
  return filtered;
});
</script>

<template>
  <DashboardLayout>
    <!-- Header Section -->
    <div class="flex flex-col gap-8">
      <div class="flex flex-col md:flex-row md:items-center justify-between gap-4">
        <div>
          <h1 class="text-3xl font-extrabold text-[var(--text-main)] tracking-tight">
            Client <span class="text-[var(--accent-color)]">Requests</span>
          </h1>
          <p class="text-[var(--text-muted)] mt-1">Manage and track all incoming project proposals from your clients.</p>
        </div>
        <div class="flex items-center gap-3">
          <Button @click="isCreateModalOpen = true" class="relative group overflow-hidden bg-[var(--accent-color)] hover:shadow-lg hover:shadow-[var(--accent-color)]/30 transition-all duration-300">
            <span class="relative z-10 flex items-center gap-2">
               Manual Entry
            </span>
            <div class="absolute inset-0 bg-white/20 translate-y-[100%] group-hover:translate-y-0 transition-transform duration-300"></div>
          </Button>
        </div>
      </div>

      <CreateRequestModal :isOpen="isCreateModalOpen" @close="isCreateModalOpen = false" />

      <!-- Filters & Search Bar -->
      <RequestFilters 
        v-model:searchQuery="searchQuery"
        v-model:activeFilter="activeFilter"
        :filters="filters"
      />

      <!-- Loading State -->
      <div v-if="isLoading" class="flex justify-center items-center py-20">
        <div class="animate-spin rounded-full h-12 w-12 border-b-2 border-[var(--accent-color)]"></div>
      </div>

      <!-- Requests List -->
      <div v-else-if="filteredRequests.length > 0" class="grid grid-cols-1 md:grid-cols-2 2xl:grid-cols-3 gap-6">
        <RequestCard 
          v-for="req in filteredRequests" 
          :key="req.id" 
          :request="req"
        />
      </div>

      <!-- Empty State -->
      <div v-else class="flex flex-col items-center justify-center py-20 px-4 text-center">
        <div class="h-20 w-20 bg-[var(--bg-card)] border border-[var(--border-color)] rounded-3xl flex items-center justify-center mb-4 shadow-xl">
          <Search class="h-8 w-8 text-[var(--text-muted)]" />
        </div>
        <h3 class="text-xl font-bold text-[var(--text-main)] mb-2">No requests found</h3>
        <p class="text-[var(--text-muted)] max-w-xs">We couldn't find any requests matching your current search or filter criteria.</p>
        <Button @click="searchQuery = ''; activeFilter = 'all'" variant="outline" class="mt-6">Clear All Filters</Button>
      </div>
    </div>
  </DashboardLayout>
</template>
