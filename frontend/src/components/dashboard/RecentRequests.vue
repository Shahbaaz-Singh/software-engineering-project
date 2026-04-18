<script setup>
import { Card, Badge, Button, Avatar } from '../ui';
import { MoreHorizontal, ArrowUpRight, Check, X, Eye } from 'lucide-vue-next';
import { ref, onMounted, onUnmounted } from 'vue';
import { useRouter } from 'vue-router';
import { managerService } from '../../services/managerService';
import { authState } from '../../store/auth';

const props = defineProps({
  requests: {
    type: Array,
    required: true
  }
});

const emit = defineEmits(['refresh']);
const router = useRouter();
const openMenuId = ref(null);

const toggleMenu = (id) => {
  if (openMenuId.value === id) {
    openMenuId.value = null;
  } else {
    openMenuId.value = id;
  }
};

const closeMenu = () => {
  openMenuId.value = null;
};

// Close menu on click outside
const handleClickOutside = (event) => {
  if (openMenuId.value && !event.target.closest('.menu-container')) {
    closeMenu();
  }
};

onMounted(() => {
  document.addEventListener('click', handleClickOutside);
});

onUnmounted(() => {
  document.removeEventListener('click', handleClickOutside);
});

const getStatusVariant = (status) => {
  const s = status.toLowerCase();
  if (s === 'urgent' || s === 'blocked') return 'danger';
  if (s === 'reviewing' || s === 'todo') return 'warning';
  if (s === 'pending' || s === 'inprogress') return 'info';
  return 'default';
};

const handleAccept = async (id) => {
  try {
    await managerService.updateProject(id, {
      manager_id: authState.user.id,
      status: 'InProgress'
    });
    emit('refresh');
    closeMenu();
  } catch (error) {
    console.error('Failed to accept project:', error);
  }
};

const handleReject = async (id) => {
  if (!confirm('Are you sure you want to reject and delete this project request?')) return;
  try {
    await managerService.deleteProject(id);
    emit('refresh');
    closeMenu();
  } catch (error) {
    console.error('Failed to reject project:', error);
  }
};

const goToProject = (id) => {
  router.push(`/requests/${id}`);
  closeMenu();
};
</script>

<template>
  <Card noPadding class="overflow-visible">
    <template #header>
      <div class="flex items-center justify-between">
        <h3 class="font-bold text-[var(--text-main)] transition-colors">Recent Requests</h3>
        <router-link to="/requests" class="text-xs font-semibold text-[var(--accent-color)] hover:opacity-80 flex items-center gap-1 group transition-colors">
          View all
          <ArrowUpRight class="h-3 w-3 group-hover:translate-x-0.5 group-hover:-translate-y-0.5 transition-transform" />
        </router-link>
      </div>
    </template>

    <div class="divide-y divide-[var(--border-color)] transition-colors">
      <div 
        v-for="req in requests" 
        :key="req.id" 
        class="p-4 flex items-center gap-4 hover:bg-[var(--bg-main)]/50 transition-colors group relative"
      >
        <Avatar :name="req.client" size="sm" />
        <div class="flex-1 min-w-0 pointer-events-none">
          <div class="flex items-center justify-between mb-1">
            <p class="text-sm font-semibold text-[var(--text-main)] truncate transition-colors">{{ req.title }}</p>
            <Badge :variant="getStatusVariant(req.status)" class="capitalize">{{ req.status }}</Badge>
          </div>
          <div class="flex items-center gap-2 text-xs text-[var(--text-muted)] transition-colors">
            <span class="font-medium text-[var(--text-main)] transition-colors">{{ req.client }}</span>
            <span>•</span>
            <span>{{ req.created_at }}</span>
          </div>
        </div>

        <div class="menu-container relative">
          <button 
            @click.stop="toggleMenu(req.id)"
            class="p-1 rounded-md text-[var(--text-muted)] group-hover:opacity-100 hover:bg-[var(--bg-main)] hover:text-[var(--text-main)] transition-all border border-transparent hover:border-[var(--border-color)]"
            :class="openMenuId === req.id ? 'opacity-100 bg-[var(--bg-main)]' : 'opacity-0'"
          >
            <MoreHorizontal class="h-4 w-4" />
          </button>

          <!-- Dropdown Menu -->
          <Transition
            enter-active-class="transition duration-100 ease-out"
            enter-from-class="transform scale-95 opacity-0"
            enter-to-class="transform scale-100 opacity-100"
            leave-active-class="transition duration-75 ease-in"
            leave-from-class="transform scale-100 opacity-100"
            leave-to-class="transform scale-95 opacity-0"
          >
            <div 
              v-if="openMenuId === req.id"
              class="absolute right-0 mt-2 w-48 rounded-xl bg-[var(--bg-card)] border border-[var(--border-color)] shadow-xl z-50 py-1 overflow-hidden"
            >
              <button 
                @click="handleAccept(req.id)"
                class="w-full text-left px-4 py-2 text-sm text-[var(--text-main)] hover:bg-[var(--accent-color)] hover:text-white transition-colors flex items-center gap-2"
              >
                <Check class="h-4 w-4" />
                Accept project
              </button>
              <button 
                @click="goToProject(req.id)"
                class="w-full text-left px-4 py-2 text-sm text-[var(--text-main)] hover:bg-[var(--accent-color)] hover:text-white transition-colors flex items-center gap-2"
              >
                <Eye class="h-4 w-4" />
                Go to project
              </button>
              <div class="h-px bg-[var(--border-color)] my-1"></div>
              <button 
                @click="handleReject(req.id)"
                class="w-full text-left px-4 py-2 text-sm text-rose-500 hover:bg-rose-500 hover:text-white transition-colors flex items-center gap-2"
              >
                <X class="h-4 w-4" />
                Reject it
              </button>
            </div>
          </Transition>
        </div>
      </div>
    </div>
  </Card>
</template>
