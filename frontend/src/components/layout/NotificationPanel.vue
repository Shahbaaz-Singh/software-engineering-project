<script setup>
import { ref, onMounted, onUnmounted } from 'vue';
import { 
  Bell, 
  CheckCircle2, 
  Clock, 
  MessageSquare, 
  AlertCircle,
  X,
  ChevronRight
} from 'lucide-vue-next';

const props = defineProps({
  isOpen: Boolean
});

const emit = defineEmits(['close']);

const notifications = ref([
  {
    id: 1,
    title: 'Milestone Updated',
    message: 'Mobile App wireframes have been completed for Tata.',
    time: '2 mins ago',
    type: 'success',
    icon: CheckCircle2,
    unread: true
  },
  {
    id: 2,
    title: 'New Client Request',
    message: 'Sonal Varma from Reliance Jio sent a new query.',
    time: '1 hour ago',
    type: 'message',
    icon: MessageSquare,
    unread: true
  },
  {
    id: 3,
    title: 'Project Completed',
    message: 'Brand Identity project for Infosys is now live.',
    time: '5 hours ago',
    type: 'success',
    icon: CheckCircle2,
    unread: false
  },
  {
    id: 4,
    title: 'Deadline Approaching',
    message: 'SEO Report for Bharat Petroleum is due in 24 hours.',
    time: 'Yesterday',
    type: 'warning',
    icon: Clock,
    unread: false
  }
]);

const markAllRead = () => {
  notifications.value.forEach(n => n.unread = false);
};

// Close on click outside (handled in parent or here)
</script>

<template>
  <div v-if="isOpen" class="absolute right-0 mt-2 w-80 sm:w-96 bg-[var(--bg-card)] rounded-2xl shadow-2xl border border-[var(--border-color)] overflow-hidden z-50 animate-in fade-in zoom-in duration-200">
    <!-- Header -->
    <div class="p-4 border-b border-[var(--border-color)] flex items-center justify-between bg-[var(--bg-main)]/30">
      <div class="flex items-center gap-2">
        <Bell class="h-4 w-4 text-[var(--accent-color)]" />
        <h3 class="font-bold text-[var(--text-main)]">Notifications</h3>
      </div>
      <div class="flex items-center gap-3">
        <button @click="markAllRead" class="text-xs text-[var(--accent-color)] font-medium hover:underline">
          Mark all as read
        </button>
        <button @click="$emit('close')" class="p-1 rounded-lg hover:bg-[var(--bg-main)] text-[var(--text-muted)] transition-colors">
          <X class="h-4 w-4" />
        </button>
      </div>
    </div>

    <!-- Notifications List -->
    <div class="max-h-[400px] overflow-y-auto custom-scrollbar">
      <div v-for="notif in notifications" :key="notif.id" 
        class="p-4 border-b border-[var(--border-color)] hover:bg-[var(--bg-main)]/50 transition-colors cursor-pointer group flex gap-3 relative"
      >
        <div v-if="notif.unread" class="absolute left-1 top-1/2 -translate-y-1/2 w-1 h-8 bg-[var(--accent-color)] rounded-full"></div>
        
        <div :class="[
          'h-10 w-10 min-w-[40px] rounded-xl flex items-center justify-center transition-transform group-hover:scale-110',
          notif.type === 'success' ? 'bg-green-100 text-green-600' : 
          notif.type === 'warning' ? 'bg-amber-100 text-amber-600' : 'bg-blue-100 text-blue-600'
        ]">
          <component :is="notif.icon" class="h-5 w-5" />
        </div>

        <div class="flex-1 min-w-0">
          <div class="flex items-start justify-between gap-2 mb-0.5">
            <h4 class="text-sm font-bold text-[var(--text-main)] truncate">{{ notif.title }}</h4>
            <span class="text-[10px] text-[var(--text-muted)] whitespace-nowrap">{{ notif.time }}</span>
          </div>
          <p class="text-xs text-[var(--text-muted)] line-clamp-2 leading-relaxed">
            {{ notif.message }}
          </p>
        </div>
      </div>

      <div v-if="notifications.length === 0" class="p-8 text-center">
        <div class="h-12 w-12 mx-auto mb-3 bg-[var(--bg-main)] rounded-full flex items-center justify-center">
          <Bell class="h-6 w-6 text-[var(--text-muted)] opacity-20" />
        </div>
        <p class="text-[var(--text-muted)] text-sm">All caught up!</p>
      </div>
    </div>

    <!-- Footer -->
    <router-link 
      to="/notifications" 
      @click="$emit('close')"
      class="w-full p-3 text-center text-xs font-bold text-[var(--text-muted)] hover:text-[var(--text-main)] bg-[var(--bg-main)]/30 transition-colors flex items-center justify-center gap-1"
    >
      View All Notifications
      <ChevronRight class="h-3 w-3" />
    </router-link>
  </div>
</template>

<style scoped>
.custom-scrollbar::-webkit-scrollbar {
  width: 4px;
}
.custom-scrollbar::-webkit-scrollbar-thumb {
  background: var(--border-color);
  border-radius: 10px;
}
</style>
