<script setup>
import { ref, onMounted } from 'vue';
import { Search, Bell, Menu, ChevronDown, Sun, Moon, User, LogOut, Settings, Shield, Briefcase, UserCheck } from 'lucide-vue-next';
import { useRouter } from 'vue-router';
import { authState, setRole } from '../../store/auth';
import Button from '../ui/Button.vue';
import Avatar from '../ui/Avatar.vue';
import NotificationPanel from './NotificationPanel.vue';

const router = useRouter();
const isDark = ref(false);
const isNotificationOpen = ref(false);
const isProfileOpen = ref(false);
const isRoleSwitcherOpen = ref(false);

const changeRole = (newRole) => {
  setRole(newRole);
  isRoleSwitcherOpen.value = false;
  
  if (newRole === 'manager') {
    router.push('/dashboard');
  } else if (newRole === 'client') {
    router.push('/client/dashboard');
  } else {
    router.push('/employee/dashboard');
  }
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
          type="text" 
          placeholder="Search for projects, clients..." 
          class="pl-10 pr-4 py-2 bg-[var(--bg-main)] border border-[var(--border-color)] rounded-lg text-sm w-64 lg:w-96 focus:outline-none focus:ring-2 focus:ring-[var(--accent-color)]/20 focus:border-[var(--accent-color)] transition-all text-[var(--text-main)]"
        />
      </div>
    </div>

    <!-- Actions -->
    <div class="flex items-center gap-2 lg:gap-4">
      <!-- Role Switcher -->
      <div class="relative hidden sm:block">
        <button 
          @click="isRoleSwitcherOpen = !isRoleSwitcherOpen"
          class="flex items-center gap-2 px-3 py-1.5 rounded-full bg-[var(--bg-main)] border border-[var(--border-color)] hover:border-[var(--accent-color)] transition-all group"
        >
          <div :class="['h-2 w-2 rounded-full', authState.user.role === 'manager' ? 'bg-indigo-500' : 'bg-[#5DEE92] shadow-[0_0_8px_#5DEE92]']"></div>
          <span class="text-xs font-bold capitalize text-[var(--text-main)]">{{ authState.user.role }}</span>
          <ChevronDown class="h-3 w-3 text-[var(--text-muted)]" />
        </button>

        <div v-if="isRoleSwitcherOpen" 
          class="absolute left-0 mt-2 w-48 bg-[var(--bg-card)] rounded-2xl shadow-2xl border border-[var(--border-color)] p-2 z-50 animate-in fade-in zoom-in duration-200"
        >
          <button 
            @click="changeRole('manager')"
            class="w-full flex items-center gap-3 px-3 py-2 rounded-xl hover:bg-[var(--bg-main)] text-sm font-medium transition-all"
            :class="authState.user.role === 'manager' ? 'text-indigo-600 bg-indigo-50/50' : 'text-[var(--text-main)]'"
          >
            <Shield class="h-4 w-4" /> Manager
          </button>
          <button 
            @click="changeRole('employee')"
            class="w-full flex items-center gap-3 px-3 py-2 rounded-xl hover:bg-[var(--bg-main)] text-sm font-medium transition-all"
            :class="authState.user.role === 'employee' ? 'text-[#5DEE92]' : 'text-[var(--text-main)]'"
          >
            <Briefcase class="h-4 w-4" /> Employee
          </button>
          <button 
            @click="changeRole('freelancer')"
            class="w-full flex items-center gap-3 px-3 py-2 rounded-xl hover:bg-[var(--bg-main)] text-sm font-medium transition-all"
            :class="authState.user.role === 'freelancer' ? 'text-[#5DEE92]' : 'text-[var(--text-main)]'"
          >
            <UserCheck class="h-4 w-4" /> Freelancer
          </button>
          <button 
            @click="changeRole('client')"
            class="w-full flex items-center gap-3 px-3 py-2 rounded-xl hover:bg-[var(--bg-main)] text-sm font-medium transition-all"
            :class="authState.user.role === 'client' ? 'text-[#5DEE92]' : 'text-[var(--text-main)]'"
          >
            <Smartphone class="h-4 w-4" /> Client
          </button>
        </div>
      </div>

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
          <Avatar :name="authState.user.name || 'Arjun Sharma'" size="sm" class="group-hover:ring-2 ring-[var(--accent-color)] ring-offset-1 transition-all" />
          <div class="hidden sm:block">
            <p class="text-[11px] font-black text-[var(--text-main)] leading-tight uppercase tracking-tight">{{ authState.user.name || 'Arjun Sharma' }}</p>
            <p class="text-[10px] text-[var(--text-muted)] font-bold">Agency Owner</p>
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
          
          <div class="p-2">
            <router-link 
              :to="authState.user.role === 'client' ? '/client/profile' : '/settings'" 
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
              to="/settings" 
              @click="isProfileOpen = false" 
              class="flex items-center gap-3 px-4 py-3 rounded-2xl hover:bg-[var(--bg-main)] text-[var(--text-main)] transition-all group"
            >
              <div class="h-10 w-10 rounded-xl bg-slate-50 text-slate-600 flex items-center justify-center group-hover:scale-110 transition-transform">
                <Settings class="h-5 w-5" />
              </div>
              <div>
                <p class="text-sm font-bold">Preferences</p>
                <p class="text-[10px] text-[var(--text-muted)]">System Settings</p>
              </div>
            </router-link>
          </div>

          <div class="p-2 border-t border-[var(--border-color)] bg-[var(--bg-main)]/10">
            <router-link 
              to="/login" 
              class="flex items-center gap-3 px-4 py-3 rounded-2xl hover:bg-red-50 text-red-600 transition-all group"
            >
              <div class="h-10 w-10 rounded-xl bg-red-50 text-red-600 flex items-center justify-center group-hover:scale-110 transition-transform">
                <LogOut class="h-5 w-5" />
              </div>
              <div>
                <p class="text-sm font-bold">Sign Out</p>
                <p class="text-[10px] text-red-400 font-medium">Clear session</p>
              </div>
            </router-link>
          </div>
        </div>
      </div>
    </div>
  </header>
</template>
