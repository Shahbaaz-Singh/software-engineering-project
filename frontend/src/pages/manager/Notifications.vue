<script setup>
import { ref, computed } from 'vue';
import { 
  Bell, 
  CheckCircle2, 
  Clock, 
  MessageSquare, 
  Filter,
  Trash2,
  CheckCheck,
  MoreVertical,
  Search,
  ChevronRight
} from 'lucide-vue-next';
import DashboardLayout from '../../components/layout/DashboardLayout.vue';
import { Button } from '../../components/ui';

const activeFilter = ref('all');
const searchQuery = ref('');

const filters = [
  { id: 'all', label: 'All' },
  { id: 'unread', label: 'Unread' },
  { id: 'milestones', label: 'Milestones' },
  { id: 'messages', label: 'Messages' },
];

const notifications = ref([
  {
    id: 1,
    title: 'Milestone Updated',
    message: 'Mobile App wireframes for "Tata Redesign" have been completed and are ready for review.',
    time: '2 mins ago',
    type: 'milestone',
    icon: CheckCircle2,
    unread: true,
    project: 'E-commerce Redesign'
  },
  {
    id: 2,
    title: 'New Client Thread',
    message: 'Sonal Varma from Reliance Jio started a new discussion in "Mobile App API".',
    time: '1 hour ago',
    type: 'message',
    icon: MessageSquare,
    unread: true,
    project: 'Mobile App API'
  },
  {
    id: 3,
    title: 'Project Finalized',
    message: 'Brand Identity project for Infosys is now live. All documents have been archived.',
    time: '5 hours ago',
    type: 'milestone',
    icon: CheckCircle2,
    unread: false,
    project: 'Brand Identity'
  },
  {
    id: 4,
    title: 'Urgent: Deadline Alert',
    message: 'SEO Report for Bharat Petroleum is due in less than 24 hours. Please update the status.',
    time: 'Yesterday',
    type: 'warning',
    icon: Clock,
    unread: false,
    project: 'SEO Optimization'
  },
  {
    id: 5,
    title: 'Team Update',
    message: 'Deepak added 2 new members to the "Dash Design" project team.',
    time: '2 days ago',
    type: 'team',
    icon: MessageSquare,
    unread: false,
    project: 'Dashboard Design'
  }
]);

const filteredNotifications = computed(() => {
  let filtered = notifications.value;
  
  if (activeFilter.value === 'unread') {
    filtered = filtered.filter(n => n.unread);
  } else if (activeFilter.value === 'milestones') {
    filtered = filtered.filter(n => n.type === 'milestone');
  } else if (activeFilter.value === 'messages') {
    filtered = filtered.filter(n => n.type === 'message');
  }

  if (searchQuery.value) {
    const q = searchQuery.value.toLowerCase();
    filtered = filtered.filter(n => 
      n.title.toLowerCase().includes(q) || 
      n.message.toLowerCase().includes(q) ||
      n.project.toLowerCase().includes(q)
    );
  }

  return filtered;
});

const markAllRead = () => {
  notifications.value.forEach(n => n.unread = false);
};

const deleteNotification = (id) => {
  notifications.value = notifications.value.filter(n => n.id !== id);
};
</script>

<template>
  <DashboardLayout>
    <div class="max-w-5xl mx-auto space-y-6">
      
      <!-- Header Section -->
      <div class="flex flex-col md:flex-row md:items-center justify-between gap-4">
        <div>
          <h1 class="text-3xl font-bold text-[var(--text-main)] tracking-tight">Notifications</h1>
          <p class="text-[var(--text-muted)] mt-1">Stay updated with your projects, team, and clients.</p>
        </div>
        <div class="flex items-center gap-3">
          <Button @click="markAllRead" variant="outline" class="flex items-center gap-2 bg-white">
            <CheckCheck class="h-4 w-4" />
            Mark all read
          </Button>
          <Button variant="outline" class="p-2.5 rounded-xl bg-white text-red-500 border-red-100 hover:bg-red-50 transition-colors">
            <Trash2 class="h-4 w-4" />
          </Button>
        </div>
      </div>

      <!-- Controls & Filters -->
      <div class="flex flex-col md:flex-row items-center justify-between gap-4 bg-[var(--bg-card)] p-4 rounded-2xl border border-[var(--border-color)] shadow-sm">
        <div class="flex items-center gap-2 overflow-x-auto w-full md:w-auto no-scrollbar pb-2 md:pb-0">
          <button 
            v-for="filter in filters" 
            :key="filter.id"
            @click="activeFilter = filter.id"
            :class="[
              'px-4 py-2 rounded-xl text-sm font-bold transition-all whitespace-nowrap',
              activeFilter === filter.id 
                ? 'bg-[var(--accent-color)] text-white shadow-lg shadow-[var(--accent-color)]/20' 
                : 'text-[var(--text-muted)] hover:bg-[var(--bg-main)] hover:text-[var(--text-main)]'
            ]"
          >
            {{ filter.label }}
          </button>
        </div>

        <div class="relative w-full md:w-80">
          <Search class="absolute left-3 top-1/2 -translate-y-1/2 h-4 w-4 text-[var(--text-muted)]" />
          <input 
            v-model="searchQuery"
            type="text" 
            placeholder="Search notifications..."
            class="w-full bg-[var(--bg-main)]/50 border border-[var(--border-color)] rounded-xl pl-10 pr-4 py-2 text-sm focus:ring-2 focus:ring-[var(--accent-color)]/20 focus:border-[var(--accent-color)] outline-none transition-all"
          />
        </div>
      </div>

      <!-- Notifications List -->
      <div class="space-y-4">
        <div 
          v-for="notif in filteredNotifications" 
          :key="notif.id"
          :class="[
            'group bg-[var(--bg-card)] rounded-3xl p-6 border transition-all hover:shadow-xl hover:shadow-slate-200/50 flex flex-col sm:flex-row gap-6 items-start relative',
            notif.unread ? 'border-[var(--accent-color)]/30 border-l-[6px]' : 'border-[var(--border-color)]'
          ]"
        >
          <!-- Type Icon -->
          <div :class="[
            'h-14 w-14 rounded-2xl flex items-center justify-center flex-shrink-0 shadow-lg',
            notif.type === 'milestone' ? 'bg-green-100 text-green-600 shadow-green-100/50' : 
            notif.type === 'warning' ? 'bg-amber-100 text-amber-600 shadow-amber-100/50' : 
            'bg-blue-100 text-blue-600 shadow-blue-100/50'
          ]">
            <component :is="notif.icon" class="h-7 w-7" />
          </div>

          <!-- Content -->
          <div class="flex-1 space-y-2">
            <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-2">
              <div class="flex items-center gap-2">
                <h3 class="text-lg font-bold text-[var(--text-main)] group-hover:text-[var(--accent-color)] transition-colors">
                  {{ notif.title }}
                </h3>
                <span v-if="notif.unread" class="h-2 w-2 rounded-full bg-[var(--accent-color)] animate-ping"></span>
              </div>
              <span class="text-xs font-bold text-[var(--text-muted)] uppercase tracking-wider flex items-center gap-2 bg-[var(--bg-main)] px-3 py-1 rounded-full">
                <Clock class="h-3 w-3" />
                {{ notif.time }}
              </span>
            </div>
            
            <p class="text-[var(--text-muted)] leading-relaxed max-w-3xl">
              {{ notif.message }}
            </p>

            <div class="flex items-center gap-4 pt-2">
              <div class="flex items-center gap-2 text-[10px] font-bold text-[var(--accent-color)] uppercase tracking-widest bg-[var(--accent-color)]/5 px-2 py-1 rounded-md">
                Project: {{ notif.project }}
              </div>
              <router-link :to="'/notifications/' + notif.id" class="text-[10px] font-bold text-[var(--text-muted)] hover:text-[var(--text-main)] transition-colors flex items-center gap-1 uppercase tracking-widest">
                View Details
                <ChevronRight class="h-3 w-3" />
              </router-link>
            </div>
          </div>

          <!-- Actions -->
          <div class="absolute right-6 bottom-6 sm:relative sm:right-0 sm:bottom-0 opacity-0 group-hover:opacity-100 transition-opacity flex items-center gap-2">
            <Button variant="ghost" size="icon" class="h-10 w-10 bg-slate-50 rounded-xl hover:text-red-500" @click="deleteNotification(notif.id)">
              <Trash2 class="h-5 w-5" />
            </Button>
            <Button variant="ghost" size="icon" class="h-10 w-10 bg-slate-50 rounded-xl">
              <MoreVertical class="h-5 w-5" />
            </Button>
          </div>
        </div>

        <!-- Empty State -->
        <div v-if="filteredNotifications.length === 0" class="py-20 flex flex-col items-center justify-center text-center bg-[var(--bg-card)] rounded-3xl border-2 border-dashed border-[var(--border-color)]">
          <div class="h-24 w-24 bg-slate-50 rounded-full flex items-center justify-center mb-6">
            <Bell class="h-12 w-12 text-[var(--text-muted)] opacity-20" />
          </div>
          <h3 class="text-xl font-bold text-[var(--text-main)] mb-2">No notifications found</h3>
          <p class="text-[var(--text-muted)] max-w-xs">
            We'll notify you when something important happens in your projects.
          </p>
          <Button variant="outline" class="mt-8" @click="activeFilter = 'all'; searchQuery = ''">
            Clear all filters
          </Button>
        </div>
      </div>

    </div>
  </DashboardLayout>
</template>

<style scoped>
.no-scrollbar::-webkit-scrollbar {
  display: none;
}
.no-scrollbar {
  -ms-overflow-style: none;
  scrollbar-width: none;
}
</style>
