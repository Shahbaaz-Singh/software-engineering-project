<script setup>
import { ref, computed } from 'vue';
import { Search } from 'lucide-vue-next';
import DashboardLayout from '../../components/layout/DashboardLayout.vue';
import { Button } from '../../components/ui';
import RequestCard from '../../components/requests/RequestCard.vue';
import RequestFilters from '../../components/requests/RequestFilters.vue';
import CreateRequestModal from '../../components/requests/CreateRequestModal.vue';

const isCreateModalOpen = ref(false);
const searchQuery = ref('');
const activeFilter = ref('all');

const filters = [
  { label: 'All Requests', value: 'all' },
  { label: 'Pending', value: 'pending' },
  { label: 'Reviewing', value: 'reviewing' },
  { label: 'Completed', value: 'completed' },
  { label: 'Urgent', value: 'urgent' },
];

const requests = ref([
  { 
    id: 1, 
    client: 'Tata Group', 
    project: 'Logo Redesign & Branding', 
    status: 'pending', 
    date: '2 hours ago',
    requester: 'Aditi Sharma',
    priority: 'medium',
    budget: '₹95,000',
    description: 'Looking for a fresh, modern logo for our tech startup rebranding.'
  },
  { 
    id: 2, 
    client: 'Reliance Industries', 
    project: 'SEO Strategy & Optimization', 
    status: 'reviewing', 
    date: '5 hours ago',
    requester: 'Rohan Mehra',
    priority: 'high',
    budget: '₹2,10,000',
    description: 'Need to improve organic traffic for our e-commerce platform.'
  },
  { 
    id: 3, 
    client: 'Infosys', 
    project: 'Social Media Kit', 
    status: 'urgent', 
    date: '1 day ago',
    requester: 'Chaitanya Reddy',
    priority: 'urgent',
    budget: '₹65,000',
    description: 'High-priority request for an upcoming marketing campaign launch.'
  },
  { 
    id: 4, 
    client: 'Wipro', 
    project: 'Mobile App UI Design', 
    status: 'pending', 
    date: '2 days ago',
    requester: 'Divya Nair',
    priority: 'medium',
    budget: '₹3,20,000',
    description: 'Complete UI overhaul for our fitness tracking application.'
  },
  { 
    id: 5, 
    client: 'HCL Tech', 
    project: 'Newsletter Template', 
    status: 'completed', 
    date: '3 days ago',
    requester: 'Eshan Gupta',
    priority: 'low',
    budget: '₹35,000',
    description: 'Custom HTML email template for monthly developer updates.'
  },
  { 
    id: 6, 
    client: 'Mahindra & Mahindra', 
    project: 'Website Audit', 
    status: 'reviewing', 
    date: '4 days ago',
    requester: 'Farah Khan',
    priority: 'medium',
    budget: '₹1,25,000',
    description: 'Performance and accessibility audit for our corporate portal.'
  }
]);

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

      <!-- Requests List -->
      <div v-if="filteredRequests.length > 0" class="grid grid-cols-1 md:grid-cols-2 2xl:grid-cols-3 gap-6">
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
