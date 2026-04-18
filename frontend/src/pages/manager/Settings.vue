<script setup>
import { onMounted, ref } from 'vue';
import { 
  User, 
  Building2, 
  Save,
  Camera,
  Smartphone,
  Globe,
  MapPin,
  Mail,
  Type
} from 'lucide-vue-next';
import DashboardLayout from '../../components/layout/DashboardLayout.vue';
import { Button } from '../../components/ui';
import { managerService } from '../../services/managerService';
import { authState } from '../../store/auth';

// State
const activeTab = ref('profile');
const isLoading = ref(false);
const isSaving = ref(false);

const tabs = [
  { id: 'profile', label: 'Profile Settings', icon: User },
  { id: 'agency', label: 'Agency Details', icon: Building2 },
];

const userData = ref({
  name: authState.user?.name || '',
  email: authState.user?.email || '',
  bio: authState.user?.bio || '',
  phone: authState.user?.phone || ''
});

const agencyData = ref({
  name: 'CreativeCloud Agency',
  tagline: 'The Future of Work',
  address: 'Bengaluru, India',
  website: 'creativecloud.ai',
  email: 'contact@creativecloud.ai',
  phone: '+91 80 4455 6677'
});

const fetchSettings = async () => {
  const userId = authState.user?.user_id || authState.user?.id;
  if (!userId) return;

  try {
    isLoading.value = true;
    const [profile, agency] = await Promise.all([
      managerService.getProfile(userId),
      managerService.getAgency()
    ]);
    
    if (profile) {
      userData.value = {
        name: profile.name || userData.value.name,
        email: profile.email || userData.value.email,
        bio: profile.bio || userData.value.bio,
        phone: profile.phone || userData.value.phone
      };
    }
    
    if (agency) {
      agencyData.value = {
        ...agencyData.value,
        ...agency
      };
    }
  } catch (error) {
    console.error('Failed to load real-time settings:', error);
  } finally {
    isLoading.value = false;
  }
};

onMounted(() => {
  fetchSettings();
});

const saveChanges = async () => {
  const userId = authState.user?.user_id || authState.user?.id;
  if (!userId) return;

  isSaving.value = true;
  try {
    if (activeTab.value === 'profile') {
      await managerService.updateProfile(userId, userData.value);
      // Update local auth state for UI consistency
      authState.user.name = userData.value.name;
    } else {
      await managerService.updateAgency(agencyData.value);
    }
    alert('Settings updated successfully!');
  } catch (error) {
    console.error('Failed to save settings:', error);
    alert('Error saving settings');
  } finally {
    isSaving.value = false;
  }
};
</script>

<template>
  <DashboardLayout>
    <div class="max-w-5xl mx-auto space-y-8">
      <!-- Header -->
      <div>
        <h1 class="text-3xl font-bold text-[var(--text-main)] tracking-tight transition-colors">Settings</h1>
        <p class="text-[var(--text-muted)] mt-1 transition-colors">Manage your account and agency profile.</p>
      </div>

      <!-- Loading State -->
      <div v-if="isLoading" class="flex justify-center py-20">
        <div class="animate-spin rounded-full h-12 w-12 border-b-2 border-[var(--accent-color)]"></div>
      </div>

      <!-- Main Layout -->
      <div v-else class="flex flex-col lg:flex-row gap-8">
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
        <div class="flex-1 bg-[var(--bg-card)] rounded-3xl border border-[var(--border-color)] shadow-xl shadow-slate-200/50 overflow-hidden transition-colors">
          
          <!-- Profile Tab -->
          <div v-if="activeTab === 'profile'" class="p-8 space-y-8 animate-in fade-in slide-in-from-bottom-2 duration-300">
            <div class="flex items-center gap-6 pb-6 border-b border-[var(--border-color)]">
              <div class="relative group">
                <div class="h-24 w-24 rounded-3xl bg-gradient-to-br from-[var(--accent-color)] to-[var(--accent-color)]/60 flex items-center justify-center text-4xl text-white font-bold shadow-xl transition-all">
                  {{ userData.name?.charAt(0) || 'U' }}
                </div>
                <button class="absolute -bottom-2 -right-2 h-8 w-8 bg-[var(--text-main)] text-white rounded-xl flex items-center justify-center shadow-lg hover:scale-110 transition-transform">
                  <Camera class="h-4 w-4" />
                </button>
              </div>
              <div>
                <h3 class="text-lg font-bold text-[var(--text-main)] transition-colors">{{ userData.name }}</h3>
                <p class="text-sm text-[var(--text-muted)] transition-colors uppercase font-black text-[10px] tracking-widest">{{ authState.user.role }} Account</p>
                <div class="mt-2 flex gap-2">
                  <span class="px-2 py-0.5 rounded-full bg-green-100 text-green-600 text-[10px] font-bold uppercase tracking-wider">Active</span>
                </div>
              </div>
            </div>

            <div class="grid grid-cols-1 md:grid-cols-2 gap-6">
              <div class="space-y-2">
                <label class="text-xs font-bold text-[var(--text-muted)] uppercase tracking-wider px-1">Full Name</label>
                <div class="relative">
                  <Type class="absolute left-4 top-1/2 -translate-y-1/2 h-4 w-4 text-[var(--text-muted)]" />
                  <input 
                    v-model="userData.name" 
                    placeholder="Enter your full name"
                    class="w-full bg-[var(--bg-main)]/50 border border-[var(--border-color)] rounded-2xl pl-12 pr-4 py-3 text-sm focus:ring-2 focus:ring-[var(--accent-color)]/20 focus:border-[var(--accent-color)] outline-none transition-all text-[var(--text-main)]"
                  />
                </div>
              </div>
              <div class="space-y-2">
                <label class="text-xs font-bold text-[var(--text-muted)] uppercase tracking-wider px-1">Email Address</label>
                <div class="relative">
                  <Mail class="absolute left-4 top-1/2 -translate-y-1/2 h-4 w-4 text-[var(--text-muted)]" />
                  <input 
                    :value="userData.email" 
                    disabled
                    placeholder="email@agency.com"
                    class="w-full bg-[var(--bg-main)]/50 border border-[var(--border-color)] rounded-2xl pl-12 pr-4 py-3 text-sm opacity-60 cursor-not-allowed transition-all text-[var(--text-main)]"
                  />
                </div>
              </div>
              <div class="space-y-2">
                <label class="text-xs font-bold text-[var(--text-muted)] uppercase tracking-wider px-1">Phone Number</label>
                <div class="relative">
                  <Smartphone class="absolute left-4 top-1/2 -translate-y-1/2 h-4 w-4 text-[var(--text-muted)]" />
                  <input 
                    v-model="userData.phone" 
                    placeholder="+91 00000 00000"
                    class="w-full bg-[var(--bg-main)]/50 border border-[var(--border-color)] rounded-2xl pl-12 pr-4 py-3 text-sm focus:ring-2 focus:ring-[var(--accent-color)]/20 focus:border-[var(--accent-color)] outline-none transition-all text-[var(--text-main)]"
                  />
                </div>
              </div>
              <div class="col-span-1 md:col-span-2 space-y-2">
                <label class="text-xs font-bold text-[var(--text-muted)] uppercase tracking-wider px-1">Personal Bio</label>
                <textarea 
                  v-model="userData.bio" 
                  rows="4"
                  placeholder="Tell us about yourself..."
                  class="w-full bg-[var(--bg-main)]/50 border border-[var(--border-color)] rounded-2xl px-4 py-3 text-sm focus:ring-2 focus:ring-[var(--accent-color)]/20 focus:border-[var(--accent-color)] outline-none transition-all resize-none text-[var(--text-main)]"
                ></textarea>
              </div>
            </div>
          </div>

          <!-- Agency Tab -->
          <div v-if="activeTab === 'agency'" class="p-8 space-y-8 animate-in fade-in slide-in-from-bottom-2 duration-300">
            <div class="space-y-1 pb-6 border-b border-[var(--border-color)]">
              <h3 class="text-lg font-bold text-[var(--text-main)] transition-colors">Agency Information</h3>
              <p class="text-sm text-[var(--text-muted)] transition-colors">Corporate details for your organization.</p>
            </div>

            <div class="grid grid-cols-1 md:grid-cols-2 gap-6">
              <div class="space-y-2">
                <label class="text-xs font-bold text-[var(--text-muted)] uppercase tracking-wider px-1">Agency Name</label>
                <input 
                  v-model="agencyData.name" 
                  class="w-full bg-[var(--bg-main)]/50 border border-[var(--border-color)] rounded-2xl px-4 py-3 text-sm focus:ring-2 focus:ring-[var(--accent-color)]/20 focus:border-[var(--accent-color)] outline-none transition-all text-[var(--text-main)]"
                />
              </div>
              <div class="space-y-2">
                <label class="text-xs font-bold text-[var(--text-muted)] uppercase tracking-wider px-1">Tagline</label>
                <input 
                  v-model="agencyData.tagline" 
                  placeholder="The Future of Work"
                  class="w-full bg-[var(--bg-main)]/50 border border-[var(--border-color)] rounded-2xl px-4 py-3 text-sm focus:ring-2 focus:ring-[var(--accent-color)]/20 focus:border-[var(--accent-color)] outline-none transition-all text-[var(--text-main)]"
                />
              </div>
              <div class="space-y-2">
                <label class="text-xs font-bold text-[var(--text-muted)] uppercase tracking-wider px-1">Official Website</label>
                <div class="relative">
                  <Globe class="absolute left-4 top-1/2 -translate-y-1/2 h-4 w-4 text-[var(--text-muted)]" />
                  <input 
                    v-model="agencyData.website" 
                    placeholder="https://agency.com"
                    class="w-full bg-[var(--bg-main)]/50 border border-[var(--border-color)] rounded-2xl pl-12 pr-4 py-3 text-sm focus:ring-2 focus:ring-[var(--accent-color)]/20 focus:border-[var(--accent-color)] outline-none transition-all text-[var(--text-main)]"
                  />
                </div>
              </div>
              <div class="space-y-2">
                <label class="text-xs font-bold text-[var(--text-muted)] uppercase tracking-wider px-1">Public Email</label>
                <div class="relative">
                  <Mail class="absolute left-4 top-1/2 -translate-y-1/2 h-4 w-4 text-[var(--text-muted)]" />
                  <input 
                    v-model="agencyData.email" 
                    class="w-full bg-[var(--bg-main)]/50 border border-[var(--border-color)] rounded-2xl pl-12 pr-4 py-3 text-sm focus:ring-2 focus:ring-[var(--accent-color)]/20 focus:border-[var(--accent-color)] outline-none transition-all text-[var(--text-main)]"
                  />
                </div>
              </div>
              <div class="col-span-1 md:col-span-2 space-y-2">
                <label class="text-xs font-bold text-[var(--text-muted)] uppercase tracking-wider px-1">Business Address</label>
                <div class="relative">
                  <MapPin class="absolute left-4 top-4 h-4 w-4 text-[var(--text-muted)]" />
                  <textarea 
                    v-model="agencyData.address" 
                    rows="3"
                    class="w-full bg-[var(--bg-main)]/50 border border-[var(--border-color)] rounded-2xl pl-12 pr-4 py-3 text-sm focus:ring-2 focus:ring-[var(--accent-color)]/20 focus:border-[var(--accent-color)] outline-none transition-all resize-none text-[var(--text-main)]"
                  ></textarea>
                </div>
              </div>
            </div>
          </div>

          <!-- Footer Actions -->
          <div class="p-6 bg-[var(--bg-main)]/30 border-t border-[var(--border-color)] flex items-center justify-between">
            <p v-if="activeTab === 'profile'" class="text-[10px] text-[var(--text-muted)] italic font-medium px-2">Update your personal information</p>
            <p v-else class="text-[10px] text-[var(--text-muted)] italic font-medium px-2">Update agency corporate details</p>
            <Button 
              @click="saveChanges" 
              :disabled="isSaving"
              class="flex items-center gap-2 px-8 relative overflow-hidden group/save"
            >
              <Save v-if="!isSaving" class="h-4 w-4" />
              <div v-else class="h-4 w-4 border-2 border-white/30 border-t-white rounded-full animate-spin"></div>
              {{ isSaving ? 'Saving...' : 'Save Changes' }}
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
