<script setup>
import { ref } from 'vue';
import { 
  User, 
  Building2, 
  Bell, 
  ShieldCheck, 
  CreditCard,
  Save,
  Camera,
  Mail,
  Smartphone
} from 'lucide-vue-next';
import DashboardLayout from '../../components/layout/DashboardLayout.vue';
import { Button } from '../../components/ui';

const activeTab = ref('profile');

const tabs = [
  { id: 'profile', label: 'Profile Settings', icon: User },
  { id: 'agency', label: 'Agency Details', icon: Building2 },
  { id: 'notifications', label: 'Notifications', icon: Bell },
  { id: 'security', label: 'Security', icon: ShieldCheck },
];

const userData = ref({
  name: 'Arjun Sharma',
  email: 'arjun@CreativeCloud.ai',
  role: 'Agency Owner',
  bio: 'Building the next generation of digital experiences in India.',
  phone: '+91 98765 43210'
});

const agencyData = ref({
  name: 'CreativeCloud Agency',
  website: 'www.CreativeCloud.ai',
  teamSize: '10-20',
  timezone: 'IST (Indian Standard Time)'
});
</script>

<template>
  <DashboardLayout>
    <div class="max-w-5xl mx-auto space-y-8">
      <!-- Header -->
      <div>
        <h1 class="text-3xl font-bold text-[var(--text-main)] tracking-tight">Settings</h1>
        <p class="text-[var(--text-muted)] mt-1">Manage your account, agency profile, and preferences.</p>
      </div>

      <!-- Main Layout -->
      <div class="flex flex-col lg:flex-row gap-8">
        <!-- Sidebar Navigation -->
        <aside class="lg:w-64 flex-shrink-0">
          <nav class="flex lg:flex-col gap-2 overflow-x-auto lg:overflow-visible pb-4 lg:pb-0 no-scrollbar">
            <button 
              v-for="tab in tabs" 
              :key="tab.id"
              @click="activeTab = tab.id"
              :class="[
                'flex items-center gap-3 px-4 py-3 rounded-2xl transition-all font-medium text-sm whitespace-nowrap',
                activeTab === tab.id 
                  ? 'bg-[var(--accent-color)] text-white shadow-lg shadow-[var(--accent-color)]/20' 
                  : 'text-[var(--text-muted)] hover:bg-[var(--bg-card)] hover:text-[var(--text-main)]'
              ]"
            >
              <component :is="tab.icon" class="h-4 w-4" />
              {{ tab.label }}
            </button>
          </nav>
        </aside>

        <!-- Form Content Area -->
        <div class="flex-1 bg-[var(--bg-card)] rounded-3xl border border-[var(--border-color)] shadow-xl shadow-slate-200/50 overflow-hidden">
          
          <!-- Profile Tab -->
          <div v-if="activeTab === 'profile'" class="p-8 space-y-8">
            <div class="flex items-center gap-6 pb-6 border-b border-[var(--border-color)]">
              <div class="relative group">
                <div class="h-24 w-24 rounded-3xl bg-gradient-to-br from-[var(--accent-color)] to-[var(--accent-color)]/60 flex items-center justify-center text-4xl text-white font-bold shadow-xl">
                  AS
                </div>
                <button class="absolute -bottom-2 -right-2 h-8 w-8 bg-[var(--text-main)] text-white rounded-xl flex items-center justify-center shadow-lg hover:scale-110 transition-transform">
                  <Camera class="h-4 w-4" />
                </button>
              </div>
              <div>
                <h3 class="text-lg font-bold text-[var(--text-main)]">{{ userData.name }}</h3>
                <p class="text-sm text-[var(--text-muted)]">{{ userData.role }}</p>
                <div class="mt-2 flex gap-2">
                  <span class="px-2 py-0.5 rounded-full bg-green-100 text-green-600 text-[10px] font-bold uppercase tracking-wider">Active Account</span>
                </div>
              </div>
            </div>

            <div class="grid grid-cols-1 md:grid-cols-2 gap-6">
              <div class="space-y-2">
                <label class="text-xs font-bold text-[var(--text-muted)] uppercase tracking-wider px-1">Full Name</label>
                <input 
                  v-model="userData.name" 
                  class="w-full bg-[var(--bg-main)]/50 border border-[var(--border-color)] rounded-2xl px-4 py-3 text-sm focus:ring-2 focus:ring-[var(--accent-color)]/20 focus:border-[var(--accent-color)] outline-none transition-all"
                />
              </div>
              <div class="space-y-2">
                <label class="text-xs font-bold text-[var(--text-muted)] uppercase tracking-wider px-1">Email Address</label>
                <div class="relative">
                  <Mail class="absolute left-4 top-1/2 -translate-y-1/2 h-4 w-4 text-[var(--text-muted)]" />
                  <input 
                    v-model="userData.email" 
                    class="w-full bg-[var(--bg-main)]/50 border border-[var(--border-color)] rounded-2xl pl-12 pr-4 py-3 text-sm focus:ring-2 focus:ring-[var(--accent-color)]/20 focus:border-[var(--accent-color)] outline-none transition-all"
                  />
                </div>
              </div>
              <div class="col-span-1 md:col-span-2 space-y-2">
                <label class="text-xs font-bold text-[var(--text-muted)] uppercase tracking-wider px-1">Bio</label>
                <textarea 
                  v-model="userData.bio" 
                  rows="3"
                  class="w-full bg-[var(--bg-main)]/50 border border-[var(--border-color)] rounded-2xl px-4 py-3 text-sm focus:ring-2 focus:ring-[var(--accent-color)]/20 focus:border-[var(--accent-color)] outline-none transition-all resize-none"
                ></textarea>
              </div>
            </div>
          </div>

          <!-- Agency Tab -->
          <div v-if="activeTab === 'agency'" class="p-8 space-y-8">
            <div class="space-y-1 pb-6 border-b border-[var(--border-color)]">
              <h3 class="text-lg font-bold text-[var(--text-main)]">Agency Information</h3>
              <p class="text-sm text-[var(--text-muted)]">This information will be visible to your clients.</p>
            </div>

            <div class="grid grid-cols-1 md:grid-cols-2 gap-6">
              <div class="space-y-2">
                <label class="text-xs font-bold text-[var(--text-muted)] uppercase tracking-wider px-1">Agency Name</label>
                <input 
                  v-model="agencyData.name" 
                  class="w-full bg-[var(--bg-main)]/50 border border-[var(--border-color)] rounded-2xl px-4 py-3 text-sm focus:ring-2 focus:ring-[var(--accent-color)]/20 focus:border-[var(--accent-color)] outline-none transition-all"
                />
              </div>
              <div class="space-y-2">
                <label class="text-xs font-bold text-[var(--text-muted)] uppercase tracking-wider px-1">Website</label>
                <input 
                  v-model="agencyData.website" 
                  class="w-full bg-[var(--bg-main)]/50 border border-[var(--border-color)] rounded-2xl px-4 py-3 text-sm focus:ring-2 focus:ring-[var(--accent-color)]/20 focus:border-[var(--accent-color)] outline-none transition-all"
                />
              </div>
            </div>
          </div>

          <!-- Footer Actions -->
          <div class="p-6 bg-[var(--bg-main)]/30 border-t border-[var(--border-color)] flex items-center justify-between">
            <p class="text-[10px] text-[var(--text-muted)] italic font-medium px-2">Last updated on Oct 24, 2023</p>
            <Button class="flex items-center gap-2 px-6">
              <Save class="h-4 w-4" />
              Save Changes
            </Button>
          </div>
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
