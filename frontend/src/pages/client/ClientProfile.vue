<script setup>
import { 
  User, 
  Settings, 
  Briefcase, 
  MapPin, 
  Mail, 
  Phone, 
  Globe, 
  Edit3,
  LogOut,
  Shield,
  Smartphone,
  CheckCircle,
  TrendingUp,
  CreditCard,
  Github,
  Linkedin,
  Twitter,
  MessageSquare
} from 'lucide-vue-next';
import { Button, Card, Avatar, Badge } from '../../components/ui';
import DashboardLayout from '../../components/layout/DashboardLayout.vue';
import { authState, logout } from '../../store/auth';
import { ref, onMounted } from 'vue';
import { getUserProfile, updateUserProfile } from '../../services/clientService';
import { getMyProjects } from '../../services/clientService'; // CHANGED: import to load completed projects

const profile = ref(null);
const loading = ref(true);
const error = ref(null);
const isEditing = ref(false);
const editableProfile = ref({});
const completedProjects = ref([]); // CHANGED: added missing ref used in template

onMounted(async () => {
  try {
    const userProfile = await getUserProfile(authState.user.user_id); // CHANGED: was .id, backend returns user_id
    profile.value = userProfile;
    editableProfile.value = { 
      name: userProfile.name || '',
      email: userProfile.email || '',
      company: userProfile.company || '',
      industry: userProfile.industry || '',
      location: userProfile.location || '',
      bio: userProfile.bio || '',
      website: userProfile.website || '',
      phone: userProfile.phone || '',
      github: userProfile.github || '',
      linkedin: userProfile.linkedin || '',
      twitter: userProfile.twitter || ''
    };
  } catch (err) {
    error.value = 'Failed to load profile';
    console.error(err);
  } finally {
    loading.value = false;
  }
  // CHANGED: load completed projects for the "Project Performance" section
  try {
    const allProjects = await getMyProjects({ status: 'Completed' });
    completedProjects.value = allProjects;
  } catch (e) { /* ignore, non-critical */ }
});

const saveProfile = async () => {
  try {
    await updateUserProfile(authState.user.user_id, editableProfile.value); // CHANGED: was .id, backend returns user_id
    profile.value = { ...editableProfile.value };
    isEditing.value = false;
  } catch (err) {
    console.error('Failed to update profile:', err);
    alert('Failed to update profile. Please try again.');
  }
};

const cancelEdit = () => {
  editableProfile.value = { ...profile.value };
  isEditing.value = false;
};

const toggleEdit = () => {
  if (isEditing.value) {
    saveProfile();
  } else {
    editableProfile.value = { ...profile.value };
  }
  isEditing.value = !isEditing.value;
};

const handleLogout = () => {
  logout();
  window.location.href = '/login';
};
</script>

<template>
  <DashboardLayout>
    <div class="p-6 md:p-12 space-y-12 h-screen overflow-y-auto custom-scrollbar">
      <div v-if="loading" class="text-center py-20 text-[var(--text-muted)] uppercase tracking-widest text-sm">Loading profile data...</div>
      <div v-else-if="error" class="text-center py-20 text-red-500 font-black uppercase tracking-widest">{{ error }}</div>
      <div v-else-if="profile" class="space-y-12">
        <!-- Header -->
        <div class="flex flex-col md:flex-row items-start md:items-end justify-between border-b-2 border-[var(--border-color)] pb-12 gap-8">
          <div class="flex flex-col md:flex-row items-center gap-10">
            <div class="relative group">
               <div class="h-32 w-32 rounded-[3.5rem] bg-gradient-to-br from-[var(--accent-color)] to-[#4ade80] border-4 border-black/20 flex items-center justify-center text-black font-black text-5xl transition-all shadow-[0_0_30px_rgba(93,238,146,0.25)] group-hover:rotate-6 group-hover:scale-105">
                 {{ authState.user.avatar }}
               </div>
               <div class="absolute -bottom-2 -right-2 h-10 w-10 bg-black border-4 border-[var(--bg-main)] rounded-2xl flex items-center justify-center text-[var(--accent-color)] shadow-xl">
                 <Shield class="h-5 w-5" />
               </div>
            </div>
            <div class="space-y-3 text-center md:text-left">
              <h1 class="text-6xl font-black text-[var(--text-main)] tracking-tighter uppercase italic leading-none">
                {{ authState.user.name }}
              </h1>
              <div class="flex items-center justify-center md:justify-start gap-4">
                 <p class="text-[10px] font-black text-[var(--accent-color)] uppercase tracking-[0.3em] bg-[var(--bg-card)] px-5 py-2 rounded-full border border-[var(--border-color)] inline-block opacity-80">
                   PRIMARY ACCOUNT OWNER
                 </p>
                 <span class="text-[10px] font-bold text-[var(--text-muted)] uppercase tracking-widest italic">Live Member</span>
              </div>
            </div>
          </div>
          <Button 
            variant="outline" 
            @click="toggleEdit"
            :class="[
              'rounded-3xl px-8 py-5 h-auto text-xs font-black uppercase tracking-widest border-2 transition-all flex items-center gap-3',
              isEditing ? 'bg-[var(--accent-color)] text-black border-[var(--accent-color)]' : 'hover:bg-[var(--accent-color)] hover:text-black hover:border-[var(--accent-color)]'
            ]"
          >
            <CheckCircle v-if="isEditing" class="h-5 w-5" />
            <Edit3 v-else class="h-5 w-5" />
            {{ isEditing ? 'Save Profile' : 'Edit Profile' }}
          </Button>
        </div>

        <div class="grid grid-cols-1 lg:grid-cols-12 gap-12">
           <!-- Side Panel: Identity & Contact -->
           <div class="lg:col-span-4 space-y-8 animate-fade-in-left">
              <Card class="p-8 bg-[var(--bg-card)]/40 border-[var(--border-color)] border-solid rounded-[3.5rem] relative overflow-hidden group">
                 <div class="absolute -right-16 -top-16 h-48 w-48 bg-[var(--accent-color)] opacity-5 blur-[80px] group-hover:opacity-10 transition-all"></div>
                 <div class="space-y-10 relative">
                    <div class="space-y-6">
                       <h3 class="text-xs font-black text-[var(--accent-color)] uppercase tracking-widest flex items-center gap-3 border-b border-[var(--border-color)]/40 pb-4">
                         <Smartphone class="h-4 w-4" />
                         IDENTITY & CONTACT
                       </h3>
                       <div class="space-y-5">
                          <div class="flex items-center gap-4 group/info">
                             <div class="h-10 w-10 rounded-2xl bg-[var(--bg-main)] border border-[var(--border-color)] flex items-center justify-center text-[var(--text-muted)] group-hover/info:text-[var(--accent-color)] transition-all">
                               <Mail class="h-4 w-4" />
                             </div>
                             <div>
                                <p class="text-[11px] font-black text-[var(--text-main)] uppercase tracking-tight">{{ authState.user.email }}</p>
                                <p class="text-[8px] font-bold text-[var(--text-muted)] uppercase tracking-widest">EMAIL ADDRESS</p>
                             </div>
                          </div>
                          <div class="flex items-center gap-4 group/info">
                            <div class="h-10 w-10 rounded-2xl bg-[var(--bg-main)] border border-[var(--border-color)] flex items-center justify-center text-[var(--text-muted)] group-hover/info:text-[var(--accent-color)] transition-all">
                              <Phone class="h-4 w-4" />
                            </div>
                            <div class="flex-1">
                               <input v-if="isEditing" v-model="editableProfile.phone" class="w-full bg-[var(--bg-main)] border border-[var(--border-color)] rounded-lg px-2 py-1 text-[11px] font-black uppercase text-[var(--text-main)] focus:outline-none focus:ring-1 focus:ring-[var(--accent-color)]" />
                               <p v-else class="text-[11px] font-black text-[var(--text-main)] uppercase tracking-tight">{{ editableProfile.phone || 'Not provided' }}</p>
                               <p class="text-[8px] font-bold text-[var(--text-muted)] uppercase tracking-widest">PHONE NUMBER</p>
                            </div>
                          </div>
                       </div>
                    </div>
                    <div class="space-y-6">
                       <h3 class="text-xs font-black text-[var(--accent-color)] uppercase tracking-widest flex items-center gap-3 border-b border-[var(--border-color)]/40 pb-4">
                         <CreditCard class="h-4 w-4" />
                         BILLING STATUS
                       </h3>
                       <div class="p-6 bg-[var(--bg-main)]/50 rounded-2.5xl border-2 border-dashed border-[var(--border-color)] flex justify-between items-center group/card transition-all hover:bg-[var(--bg-main)]">
                          <div>
                             <p class="text-[10px] font-black text-[var(--text-main)] uppercase tracking-widest">Wallet Active</p>
                             <p class="text-[8px] font-bold text-[var(--text-muted)] uppercase">AUTO-RENEWAL ON</p>
                          </div>
                          <div class="h-3 w-3 rounded-full bg-[#5DEE92] shadow-[0_0_8px_#5DEE92]"></div>
                       </div>
                       <div class="pt-6 border-t border-[var(--border-color)]/40">
                          <Button 
                            variant="outline" 
                            @click="handleLogout"
                            class="w-full rounded-2xl py-4 h-auto text-[10px] font-black uppercase tracking-widest border-2 border-red-500/20 text-red-500 hover:bg-red-500 hover:text-white hover:border-red-500 transition-all flex items-center justify-center gap-3"
                          >
                            <LogOut class="h-4 w-4" />
                            Secure Sign Out
                          </Button>
                       </div>
                    </div>
                 </div>
              </Card>
           </div>

           <!-- Main Section: Profile & History -->
           <div class="lg:col-span-8 space-y-12 animate-fade-in-right">
              <div class="space-y-6">
                 <div class="flex items-center justify-between border-b-2 border-[var(--border-color)] pb-4">
                    <h2 class="text-2xl font-black text-[var(--text-main)] uppercase italic flex items-center gap-3">
                      <Briefcase class="h-6 w-6 text-[var(--accent-color)]" />
                      <input v-if="isEditing" v-model="editableProfile.company" class="bg-transparent border-b border-[var(--accent-color)] focus:outline-none w-full" />
                      <span v-else>COMPANY PROFILE</span>
                    </h2>
                    <div v-if="isEditing" class="flex gap-2">
                      <input v-model="editableProfile.industry" class="bg-[var(--bg-main)] border border-[var(--border-color)] rounded-xl px-4 py-1.5 font-black uppercase text-[10px] tracking-widest text-[var(--accent-color)] focus:outline-none" />
                    </div>
                    <Badge v-else class="bg-blue-500/10 text-blue-400 border-blue-500/20 px-4 py-1.5 font-black uppercase text-[10px] tracking-widest border border-solid rounded-xl">
                      {{ editableProfile.industry || 'Industry TBD' }}
                    </Badge>
                 </div>
                 <div class="p-8 bg-[var(--bg-card)]/30 rounded-[3rem] border border-[var(--border-color)]/60">
                    <div class="space-y-6">
                       <div class="flex items-center gap-3">
                          <MapPin class="h-4 w-4 text-[var(--accent-color)]" />
                          <input v-if="isEditing" v-model="editableProfile.location" class="bg-transparent border-b border-[var(--border-color)] focus:outline-none text-xs font-black uppercase tracking-widest w-full" />
                          <span v-else class="text-xs font-black text-[var(--text-main)] uppercase tracking-widest">{{ editableProfile.location || 'Location TBD' }}</span>
                       </div>
                       <textarea v-if="isEditing" v-model="editableProfile.bio" rows="4" class="w-full bg-[var(--bg-main)]/50 border border-[var(--border-color)] rounded-2xl p-4 text-sm font-medium text-[var(--text-main)] focus:outline-none focus:ring-2 focus:ring-[var(--accent-color)] uppercase tracking-tight outline-none"></textarea>
                       <p v-else class="text-sm font-medium text-[var(--text-muted)] leading-relaxed uppercase tracking-tight opacity-90 first-letter:text-4xl first-letter:font-black first-letter:text-[var(--accent-color)] first-letter:mr-2 first-letter:float-left">
                         {{ editableProfile.bio || 'Tell us about your company and creative vision...' }}
                       </p>
                    </div>

                    <!-- SOCIAL PRESENCE SECTION -->
                    <div class="pt-8 border-t border-[var(--border-color)]/40 space-y-6">
                       <h3 class="text-xs font-black text-[var(--text-main)] uppercase tracking-[0.2em] flex items-center gap-3">
                          <MessageSquare class="h-4 w-4 text-[var(--accent-color)]" />
                          Social Presence
                       </h3>
                       <div class="grid grid-cols-1 md:grid-cols-3 gap-6">
                          <!-- GitHub -->
                          <div class="p-4 bg-[var(--bg-main)]/50 rounded-2xl border border-[var(--border-color)] group/social hover:border-slate-700 transition-all">
                             <div class="flex items-center gap-3 mb-3">
                                <Github class="h-4 w-4 text-slate-400 group-hover/social:text-white transition-colors" />
                                <span class="text-[9px] font-black text-[var(--text-muted)] uppercase tracking-widest">GitHub</span>
                             </div>
                             <input v-if="isEditing" v-model="editableProfile.github" class="w-full bg-transparent border-none p-0 text-xs font-bold text-[var(--text-main)] focus:ring-0" placeholder="username" />
                             <p v-else class="text-xs font-bold text-[var(--text-main)] truncate">{{ profile.github || 'Not linked' }}</p>
                          </div>
                          <!-- LinkedIn -->
                          <div class="p-4 bg-[var(--bg-main)]/50 rounded-2xl border border-[var(--border-color)] group/social hover:border-blue-900 transition-all">
                             <div class="flex items-center gap-3 mb-3">
                                <Linkedin class="h-4 w-4 text-blue-400 group-hover/social:text-blue-300 transition-colors" />
                                <span class="text-[9px] font-black text-[var(--text-muted)] uppercase tracking-widest">LinkedIn</span>
                             </div>
                             <input v-if="isEditing" v-model="editableProfile.linkedin" class="w-full bg-transparent border-none p-0 text-xs font-bold text-[var(--text-main)] focus:ring-0" placeholder="profile URL" />
                             <p v-else class="text-xs font-bold text-[var(--text-main)] truncate">{{ profile.linkedin || 'Not linked' }}</p>
                          </div>
                          <!-- Twitter -->
                          <div class="p-4 bg-[var(--bg-main)]/50 rounded-2xl border border-[var(--border-color)] group/social hover:border-sky-900 transition-all">
                             <div class="flex items-center gap-3 mb-3">
                                <Twitter class="h-4 w-4 text-sky-400 group-hover/social:text-sky-300 transition-colors" />
                                <span class="text-[9px] font-black text-[var(--text-muted)] uppercase tracking-widest">Twitter / X</span>
                             </div>
                             <input v-if="isEditing" v-model="editableProfile.twitter" class="w-full bg-transparent border-none p-0 text-xs font-bold text-[var(--text-main)] focus:ring-0" placeholder="@handle" />
                             <p v-else class="text-xs font-bold text-[var(--text-main)] truncate">{{ profile.twitter || 'Not linked' }}</p>
                          </div>
                       </div>
                    </div>
                 </div>
              </div>

              <div class="space-y-8">
                 <div class="flex items-center justify-between border-b-2 border-[var(--border-color)] pb-4">
                    <h2 class="text-2xl font-black text-[var(--text-main)] uppercase italic flex items-center gap-3">
                      <CheckCircle class="h-6 w-6 text-[var(--accent-color)]" />
                      PROJECT PERFORMANCE
                    </h2>
                    <span class="text-[10px] font-black text-[var(--text-muted)] uppercase tracking-widest">HISTORICIAL ARCHIVE</span>
                 </div>
                 <div v-if="completedProjects.length > 0" class="grid grid-cols-1 md:grid-cols-2 gap-8">
                    <Card v-for="project in completedProjects" :key="project.project_id" class="p-8 bg-[var(--bg-main)]/50 border-[var(--border-color)]/60 border-solid rounded-[2.5rem] hover:border-[var(--accent-color)]/30 transition-all group">
                       <div class="space-y-4">
                          <div class="flex justify-between items-start">
                             <div class="h-12 w-12 rounded-2xl bg-[var(--bg-card)] border border-[var(--border-color)] flex items-center justify-center text-[var(--accent-color)] group-hover:scale-110 transition-transform">
                                <TrendingUp class="h-5 w-5" />
                             </div>
                             <Badge class="bg-[#5DEE92]/10 text-[#5DEE92] border-[#5DEE92]/20 px-3 py-1 font-black uppercase text-[8px] tracking-widest border border-solid rounded-lg">COMPLETED</Badge>
                          </div>
                          <h3 class="text-lg font-black text-[var(--text-main)] uppercase tracking-tight group-hover:text-[var(--accent-color)] transition-colors line-clamp-1">{{ project.title }}</h3>
                          <div class="pt-4 border-t border-[var(--border-color)]/40 flex justify-between items-center">
                             <span class="text-[9px] font-bold text-[var(--text-muted)] uppercase tracking-widest">Delivered on Final Review</span>
                             <span class="text-[9px] font-black text-[var(--text-main)] uppercase tracking-widest">Archived</span>
                          </div>
                       </div>
                    </Card>
                 </div>
                 <div v-else class="text-center py-10 bg-[var(--bg-card)]/20 rounded-[2rem] border-2 border-dashed border-[var(--border-color)]">
                    <p class="text-xs font-black text-[var(--text-muted)] uppercase tracking-widest italic">No finished projects in the archive yet.</p>
                 </div>
              </div>
           </div>
        </div>
      </div>
    </div>
  </DashboardLayout>
</template>

<style scoped>
.custom-scrollbar::-webkit-scrollbar { width: 5px; }
.custom-scrollbar::-webkit-scrollbar-track { background: transparent; }
.custom-scrollbar::-webkit-scrollbar-thumb { background: var(--border-color); border-radius: 10px; }
.custom-scrollbar::-webkit-scrollbar-thumb:hover { background: var(--accent-color); }

@keyframes fade-in-left { from { opacity: 0; transform: translateX(-40px); } to { opacity: 1; transform: translateX(0); } }
@keyframes fade-in-right { from { opacity: 0; transform: translateX(40px); } to { opacity: 1; transform: translateX(0); } }
.animate-fade-in-left { animation: fade-in-left 0.8s cubic-bezier(0.23, 1, 0.32, 1) forwards; }
.animate-fade-in-right { animation: fade-in-right 0.8s cubic-bezier(0.23, 1, 0.32, 1) forwards; }
</style>
