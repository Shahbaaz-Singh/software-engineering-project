<script setup>
import { 
  LayoutDashboard, 
  ClipboardList, 
  Briefcase, 
  Users, 
  UserCircle, 
  MessageSquare, 
  Settings,
  X 
} from 'lucide-vue-next';
import { useRoute } from 'vue-router';

const route = useRoute();

const navItems = [
  { label: 'Dashboard', icon: LayoutDashboard, to: '/dashboard' },
  { label: 'Client Requests', icon: ClipboardList, to: '/requests' },
  { label: 'Projects', icon: Briefcase, to: '/projects' },
  { label: 'Team Members', icon: Users, to: '/team' },
  { label: 'Freelancers', icon: UserCircle, to: '/freelancers' },
  { label: 'Messages', icon: MessageSquare, to: '/messages' },
];

const settingsItems = [
  { label: 'Settings', icon: Settings, to: '/settings' },
];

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
          <div class="h-8 w-8 rounded-lg bg-[var(--accent-color)] flex items-center justify-center text-white font-bold">D</div>
          <span class="text-xl font-bold text-[var(--text-main)] tracking-tight">DigiMark</span>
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

        <div>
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

      <!-- User Profile (Bottom) -->
      <div class="p-4 border-t border-[var(--border-color)] bg-[var(--bg-card)]/50">
        <div class="flex items-center gap-3 p-2 rounded-lg bg-[var(--bg-main)]/40">
          <div class="h-9 w-9 rounded-full bg-[var(--bg-card)] flex items-center justify-center text-[var(--text-muted)] font-bold border border-[var(--border-color)]">
            JD
          </div>
          <div class="flex-1 min-w-0">
            <p class="text-sm font-semibold text-[var(--text-main)] truncate">John Doe</p>
            <p class="text-xs text-[var(--text-muted)] truncate">Manager</p>
          </div>
        </div>
      </div>
    </div>
  </aside>
</template>
