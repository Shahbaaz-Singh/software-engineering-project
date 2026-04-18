<script setup>
import { ref, onMounted, watch } from 'vue';
import { Search, Bell, Menu, ChevronDown, Sun, Moon, User, LogOut, Settings, Briefcase, Users, UserCheck } from 'lucide-vue-next';
import { useRouter } from 'vue-router';
import { authState, logout } from '../../store/auth';
import { managerService } from '../../services/managerService';
import Button from '../ui/Button.vue';
import Avatar from '../ui/Avatar.vue';
import NotificationPanel from './NotificationPanel.vue';

const router = useRouter();
const isDark = ref(false);
const isNotificationOpen = ref(false);
const isProfileOpen = ref(false);

// Search State
const searchInput = ref('');
const searchInputRef = ref(null);
const searchResults = ref({ projects: [], clients: [], team: [] });
const showSearchResults = ref(false);
const isSearching = ref(false);

// Shortcut Handler
const handleShortcut = (e) => {
  if ((e.metaKey || e.ctrlKey) && e.code === 'KeyK') {
    e.preventDefault();
    searchInputRef.value?.focus();
  }
};

let debounceTimer = null;
const handleSearch = () => {
  clearTimeout(debounceTimer);
  if (!searchInput.value.trim()) {
    searchResults.value = { projects: [], clients: [], team: [] };
    showSearchResults.value = false;
    return;
  }
  
  isSearching.value = true;
  debounceTimer = setTimeout(async () => {
    try {
      searchResults.value = await managerService.search(searchInput.value);
      showSearchResults.value = true;
    } catch (error) {
      console.error('Search failed:', error);
    } finally {
      isSearching.value = false;
    }
  }, 300);
};

const navigateToResult = (link) => {
  router.push(link);
  showSearchResults.value = false;
  searchInput.value = '';
};

const handleLogout = () => {
  logout();
  router.push('/login');
};

const toggleTheme = () => {
  isDark.value = !isDark.value;
  if (isDark.value) {
    document.documentElement.classList.add('dark');
    localStorage.setItem('theme', 'dark');
  } else {
    document.documentElement.classList.remove('dark');
    localStorage.setItem('theme', 'light');
  }
};

onMounted(() => {
  const savedTheme = localStorage.getItem('theme');
  if (savedTheme === 'dark' || (!savedTheme && window.matchMedia('(prefers-color-scheme: dark)').matches)) {
    isDark.value = true;
    document.documentElement.classList.add('dark');
  }
  
  window.addEventListener('keydown', handleShortcut);
});

import { onUnmounted } from 'vue';
onUnmounted(() => {
  window.removeEventListener('keydown', handleShortcut);
});

defineEmits(['open-sidebar']);
</script>

<template>
  <header class="h-16 border-b border-[var(--border-color)] bg-[var(--bg-card)]/80 backdrop-blur-md sticky top-0 z-40 w-full px-4 lg:px-8 flex items-center justify-between transition-colors duration-300">
    <!-- Mobile Menu Toggle -->
    <div class="flex items-center gap-4">
      <button @click="$emit('open-sidebar')" class="lg:hidden p-2 text-slate-500 hover:bg-slate-100 rounded-lg">
        <Menu class="h-5 w-5" />
      </button>
      
      <!-- Search Bar -->
      <div class="hidden md:flex items-center relative group">
        <Search class="absolute left-3 top-1/2 -translate-y-1/2 h-4 w-4 text-[var(--text-muted)] group-focus-within:text-[var(--accent-color)] transition-colors" />
        <input 
          ref="searchInputRef"
          v-model="searchInput"
          @input="handleSearch"
          @focus="searchInput.length > 0 && (showSearchResults = true)"
          type="text" 
          placeholder="Search for projects, clients..." 
          class="pl-10 pr-12 py-2 bg-[var(--bg-main)] border border-[var(--border-color)] rounded-lg text-sm w-64 lg:w-96 focus:outline-none focus:ring-2 focus:ring-[var(--accent-color)]/20 focus:border-[var(--accent-color)] transition-all text-[var(--text-main)]"
        />
        
        <!-- Shortcut Indicator -->
        <div class="absolute right-3 top-1/2 -translate-y-1/2 hidden lg:flex items-center gap-1 px-1.5 py-0.5 border border-[var(--border-color)] rounded bg-[var(--bg-card)] text-[10px] text-[var(--text-muted)] font-black uppercase tracking-tighter">
          <span class="text-[8px]">⌘</span>K
        </div>

        <!-- Search Results Dropdown -->
        <div v-if="showSearchResults && (searchResults.projects.length || searchResults.clients.length || searchResults.team.length)" 
          class="absolute top-full left-0 mt-2 w-full bg-[var(--bg-card)] rounded-2xl shadow-2xl border border-[var(--border-color)] overflow-hidden z-50 animate-in fade-in slide-in-from-top-2 duration-200"
        >
          <div class="max-h-[400px] overflow-y-auto p-2 space-y-4">
            <!-- Projects Section -->
            <div v-if="searchResults.projects.length">
              <p class="px-3 py-1 text-[10px] font-black text-[var(--text-muted)] uppercase tracking-widest border-b border-[var(--border-color)] mb-1">Projects</p>
              <div v-for="p in searchResults.projects" :key="p.id" 
                @click="navigateToResult(p.link)"
                class="flex items-center gap-3 px-3 py-2 rounded-xl hover:bg-[var(--bg-main)] cursor-pointer transition-colors group"
              >
                <div class="h-8 w-8 rounded-lg bg-indigo-50 text-indigo-600 flex items-center justify-center group-hover:scale-110 transition-transform">
                  <Briefcase class="h-4 w-4" />
                </div>
                <div class="flex-1 min-w-0">
                  <p class="text-sm font-bold text-[var(--text-main)] truncate">{{ p.name }}</p>
                  <p class="text-[10px] text-[var(--text-muted)] uppercase font-black">{{ p.status }}</p>
                </div>
              </div>
            </div>

            <!-- Clients Section -->
            <div v-if="searchResults.clients.length">
              <p class="px-3 py-1 text-[10px] font-black text-[var(--text-muted)] uppercase tracking-widest border-b border-[var(--border-color)] mb-1">Clients</p>
              <div v-for="c in searchResults.clients" :key="c.id" 
                @click="navigateToResult(c.link)"
                class="flex items-center gap-3 px-3 py-2 rounded-xl hover:bg-[var(--bg-main)] cursor-pointer transition-colors group"
              >
                <div class="h-8 w-8 rounded-lg bg-emerald-50 text-emerald-600 flex items-center justify-center group-hover:scale-110 transition-transform">
                  <UserCheck class="h-4 w-4" />
                </div>
                <div class="flex-1 min-w-0">
                  <p class="text-sm font-bold text-[var(--text-main)] truncate">{{ c.name }}</p>
                  <p class="text-[10px] text-[var(--text-muted)] truncate">{{ c.email }}</p>
                </div>
              </div>
            </div>

            <!-- Team Section -->
            <div v-if="searchResults.team.length">
              <p class="px-3 py-1 text-[10px] font-black text-[var(--text-muted)] uppercase tracking-widest border-b border-[var(--border-color)] mb-1">Team Members</p>
              <div v-for="t in searchResults.team" :key="t.id" 
                @click="navigateToResult(t.link)"
                class="flex items-center gap-3 px-3 py-2 rounded-xl hover:bg-[var(--bg-main)] cursor-pointer transition-colors group"
              >
                <div class="h-8 w-8 rounded-lg bg-blue-50 text-blue-600 flex items-center justify-center group-hover:scale-110 transition-transform">
                  <Users class="h-4 w-4" />
                </div>
                <div class="flex-1 min-w-0">
                  <p class="text-sm font-bold text-[var(--text-main)] truncate">{{ t.name }}</p>
                  <p class="text-[10px] text-[var(--text-muted)] uppercase font-black">{{ t.role }}</p>
                </div>
              </div>
            </div>
          </div>

          <div v-if="isSearching" class="p-4 flex justify-center border-t border-[var(--border-color)] bg-[var(--bg-main)]/30">
            <div class="h-5 w-5 border-2 border-[var(--accent-color)] border-t-transparent rounded-full animate-spin"></div>
          </div>
        </div>

        <!-- Backdrop to close search -->
        <div v-if="showSearchResults" @click="showSearchResults = false" class="fixed inset-0 z-[-1]"></div>
      </div>
    </div>

    <!-- Actions -->
    <div class="flex items-center gap-2 lg:gap-4">
      <Button variant="ghost" size="icon" @click="toggleTheme" class="text-[var(--text-muted)]">
        <Sun v-if="isDark" class="h-5 w-5" />
        <Moon v-else class="h-5 w-5" />
      </Button>

      <div class="relative">
        <Button 
          variant="ghost" 
          size="icon" 
          class="relative"
          @click="isNotificationOpen = !isNotificationOpen"
        >
          <Bell class="h-5 w-5 text-[var(--text-muted)]" />
          <span class="absolute top-1 right-1 h-2 w-2 bg-red-500 rounded-full border-2 border-[var(--bg-card)]"></span>
        </Button>
        <NotificationPanel :isOpen="isNotificationOpen" @close="isNotificationOpen = false" />
      </div>
      
      <div class="h-6 w-px bg-[var(--border-color)] mx-1"></div>
      
      <!-- User Profile Dropdown -->
      <div class="relative">
        <button 
          @click="isProfileOpen = !isProfileOpen"
          class="flex items-center gap-2 p-1.5 rounded-xl hover:bg-[var(--bg-main)] transition-all text-left group border border-transparent hover:border-[var(--border-color)]"
        >
          <Avatar :name="authState.user.name" size="sm" class="group-hover:ring-2 ring-[var(--accent-color)] ring-offset-1 transition-all" />
          <div class="hidden sm:block">
            <p class="text-[11px] font-black text-[var(--text-main)] leading-tight uppercase tracking-tight">{{ authState.user.name }}</p>
            <p class="text-[10px] text-[var(--text-muted)] font-bold capitalize">{{ authState.user.role }}</p>
          </div>
          <ChevronDown :class="['h-4 w-4 text-[var(--text-muted)] transition-transform duration-300', isProfileOpen ? 'rotate-180' : '']" />
        </button>

        <!-- Profile Menu Dropdown -->
        <div v-if="isProfileOpen" 
          class="absolute right-0 mt-3 w-64 bg-[var(--bg-card)] rounded-[2rem] shadow-2xl border border-[var(--border-color)] overflow-hidden z-50 animate-in fade-in zoom-in duration-200"
        >
          <div class="p-5 border-b border-[var(--border-color)] bg-[var(--bg-main)]/30">
            <p class="text-[10px] font-black text-[var(--text-muted)] uppercase tracking-[0.2em]">Profile Account</p>
          </div>
          <div class="px-5 py-3 border-b border-[var(--border-color)]">
            <p class="text-[10px] font-black text-[var(--text-muted)] uppercase tracking-[0.2em] mb-2">
              Status
            </p>

            <select 
              v-model="authState.user.status"
              class="w-full px-3 py-2 rounded-xl bg-[var(--bg-card)] border border-[var(--border-color)] text-sm text-[var(--text-main)] focus:outline-none focus:ring-2 focus:ring-[var(--accent-color)]/20"
            >
              <option>Active</option>
              <option>On Leave</option>
              <option>Offline</option>
            </select>
          </div>
          
          <div class="p-2">
            <router-link 
              :to="['employee', 'freelancer'].includes(authState.user.role) ? '/employee/profile' : (authState.user.role === 'client' ? '/client/profile' : '/settings')" 
              @click="isProfileOpen = false" 
              class="flex items-center gap-3 px-4 py-3 rounded-2xl hover:bg-[var(--bg-main)] text-[var(--text-main)] transition-all group"
            >
              <div class="h-10 w-10 rounded-xl bg-blue-50 text-blue-600 flex items-center justify-center group-hover:scale-110 transition-transform">
                <User class="h-5 w-5" />
              </div>
              <div>
                <p class="text-sm font-bold">View Profile</p>
                <p class="text-[10px] text-[var(--text-muted)]">Personal Info</p>
              </div>
            </router-link>

            <router-link 
              v-if="['ceo', 'manager'].includes(authState.user.role)"
              to="/settings" 
              @click="isProfileOpen = false" 
              class="flex items-center gap-3 px-4 py-3 rounded-2xl hover:bg-[var(--bg-main)] text-[var(--text-main)] transition-all group"
            >
              <div class="h-10 w-10 rounded-xl bg-slate-50 text-slate-600 flex items-center justify-center group-hover:scale-110 transition-transform">
                <Settings class="h-5 w-5" />
              </div>
              <div>
                <p class="text-sm font-bold">Preferences</p>
                <p class="text-[10px] text-[var(--text-muted)]">Agency Settings</p>
              </div>
            </router-link>
          </div>

          <div class="p-2 border-t border-[var(--border-color)] bg-[var(--bg-main)]/10">
            <button 
              @click="handleLogout" 
              class="w-full flex items-center gap-3 px-4 py-3 rounded-2xl hover:bg-red-50 text-red-600 transition-all group hover:cursor-pointer"
            >
              <div class="h-10 w-10 rounded-xl bg-red-50 text-red-600 flex items-center justify-center group-hover:scale-110 transition-transform">
                <LogOut class="h-5 w-5" />
              </div>
              <div class="text-left">
                <p class="text-sm font-bold">Sign Out</p>
                <p class="text-[10px] text-red-400 font-medium">Clear session</p>
              </div>
            </button>
          </div>
        </div>
      </div>
    </div>
  </header>
</template>
