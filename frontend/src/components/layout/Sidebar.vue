<script setup>
import { 
  LayoutDashboard, 
  ClipboardList, 
  Briefcase, 
  Users, 
  UserCircle, 
  MessageSquare, 
  Settings,
  History,
  User,
  UserPlus,
  X,
  TrendingUp 
} from 'lucide-vue-next';
import { useRoute } from 'vue-router';
import { authState } from '../../store/auth';
import { computed } from 'vue';

const route = useRoute();

const navItems = computed(() => {
  const role = authState.user.role;
  
  if (role === 'manager') {
    return [
      { label: 'Dashboard', icon: LayoutDashboard, to: '/dashboard' },
      { label: 'Client Requests', icon: ClipboardList, to: '/requests' },
      { label: 'Projects', icon: Briefcase, to: '/projects' },
      { label: 'Team Members', icon: Users, to: '/team' },
      { label: 'Freelancers', icon: UserCircle, to: '/freelancers' },
      { label: 'Messages', icon: MessageSquare, to: '/messages' },
      { label: 'Create User', icon: UserPlus, to: '/create-user' },
    ];
  } else if (role === 'ceo') {
    return [
      { label: 'Dashboard', icon: LayoutDashboard, to: '/ceo/dashboard' },
      { label: 'Projects', icon: Briefcase, to: '/projects' },
      { label: 'Team', icon: Users, to: '/team' },
      { label: 'Freelancers', icon: UserCircle, to: '/freelancers' },
      { label: 'Create User', icon: UserPlus, to: '/create-user' },
    ];
  } else if (role === 'client') {
    return [
      { label: 'Dashboard', icon: LayoutDashboard, to: '/client/dashboard' },
      { label: 'My Projects', icon: Briefcase, to: '/client/projects' },
      { label: 'Messages', icon: MessageSquare, to: '/client/messages' },
      { label: 'New Request', icon: ClipboardList, to: '/client/request' },
      { label: 'Profile', icon: User, to: '/client/profile' },
    ];
  } else {
    // Both Employee and Freelancer
    return [
      { label: 'Dashboard', icon: LayoutDashboard, to: '/employee/dashboard' },
      { label: 'My Projects', icon: Briefcase, to: '/employee/projects' },
      { label: 'Messages', icon: MessageSquare, to: '/employee/messages' },
      { label: 'History', icon: History, to: '/employee/history' },
      { label: 'Profile', icon: User, to: '/employee/profile' },
    ];
  }
});

const settingsItems = computed(() => {
  if (['manager', 'ceo'].includes(authState.user.role)) {
    return [{ label: 'Settings', icon: Settings, to: '/settings' }];
  }
  return [];
});

defineProps({
  isOpen: Boolean
});

defineEmits(['close']);
</script>

<template>
  <aside 
    :class="[
      'fixed inset-y-0 left-0 z-50 w-64 bg-[var(--bg-card)] text-[var(--text-muted)] border-r border-[var(--border-color)] transition-all duration-300 ease-in-out lg:translate-x-0 lg:static lg:inset-0',
      isOpen ? 'translate-x-0' : '-translate-x-full'
    ]"
  >
    <div class="flex h-full flex-col">
      <!-- Logo Header -->
      <div class="flex h-16 items-center justify-between px-6 bg-[var(--bg-card)] border-b border-[var(--border-color)]">
        <div class="flex items-center gap-2">
          <img src="/logo.jpg" alt="Logo" class="h-10 w-10 object-contain logo-light" />
          <img src="/logo-dark.png" alt="Logo" class="h-10 w-10 object-contain logo-dark" />
          <span class="text-xl font-bold text-[var(--text-main)] tracking-tight">CreativeCloud</span>
        </div>
        <button @click="$emit('close')" class="lg:hidden p-1 rounded-md hover:bg-[var(--bg-main)] text-[var(--text-muted)]">
          <X class="h-5 w-5" />
        </button>
      </div>

      <!-- Navigation -->
      <nav class="flex-1 overflow-y-auto py-6 px-3 space-y-8">
        <div>
          <h3 class="px-3 text-xs font-semibold text-slate-500 uppercase tracking-wider mb-4">Main Menu</h3>
          <div class="space-y-1">
            <router-link 
              v-for="item in navItems" 
              :key="item.label"
              :to="item.to"
              class="flex items-center gap-3 px-3 py-2 rounded-lg transition-colors group"
              :class="[
                route.path === item.to 
                  ? 'bg-[var(--accent-color)] text-white shadow-lg shadow-[var(--accent-color)]/20' 
                  : 'hover:bg-[var(--bg-main)] hover:text-[var(--text-main)]'
              ]"
            >
              <component :is="item.icon" class="h-5 w-5" />
              <span class="font-medium text-sm">{{ item.label }}</span>
            </router-link>
          </div>
        </div>

        <div v-if="settingsItems.length > 0">
          <h3 class="px-3 text-xs font-semibold text-slate-500 uppercase tracking-wider mb-4">Preferences</h3>
          <div class="space-y-1">
            <router-link 
              v-for="item in settingsItems" 
              :key="item.label"
              :to="item.to"
              class="flex items-center gap-3 px-3 py-2 rounded-lg transition-colors group"
              :class="[
                route.path === item.to 
                  ? 'bg-indigo-600 text-white' 
                  : 'hover:bg-slate-800 hover:text-white'
              ]"
            >
              <component :is="item.icon" class="h-5 w-5" />
              <span class="font-medium text-sm">{{ item.label }}</span>
            </router-link>
          </div>
        </div>
      </nav>

      <div class="p-4 border-t border-[var(--border-color)] bg-[var(--bg-card)]/50">
        <div class="flex items-center gap-3 p-2 rounded-lg bg-[var(--bg-main)]/40">
          <div class="h-9 w-9 rounded-full bg-[var(--bg-card)] flex items-center justify-center text-[var(--accent-color)] font-bold border border-[var(--border-color)]">
            {{ authState.user.avatar }}
          </div>
          <div class="flex-1 min-w-0">
          <div class="flex items-center gap-2">
            <span 
              :class="[
                'h-2.5 w-2.5 rounded-full',
                authState.user.status === 'Active' ? 'bg-green-500' :
                authState.user.status === 'On Leave' ? 'bg-yellow-500' :
                'bg-gray-400'
              ]"
            ></span>

            <p class="text-sm font-semibold text-[var(--text-main)] truncate">
              {{ authState.user.name }}
            </p>
          </div>
            <p class="text-xs text-[var(--text-muted)] truncate capitalize">{{ authState.user.role }}</p>
          </div>
        </div>
      </div>
    </div>
  </aside>
</template>
