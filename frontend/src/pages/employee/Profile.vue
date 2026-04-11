<script setup>
import { ref, onMounted } from 'vue';
import { getProfile, updateProfile } from '../../services/employeeService';
import DashboardLayout from '../../components/layout/DashboardLayout.vue';
import Badge from '../../components/ui/Badge.vue';
import Card from '../../components/ui/Card.vue';
import Avatar from '../../components/ui/Avatar.vue';
import Button from '../../components/ui/Button.vue';
import { 
  User, Mail, Shield, Award, Edit3, Github, Twitter, Linkedin, Save, 
  Camera, Plus, Trash2, Globe, Link, ExternalLink, Upload, FileText
} from 'lucide-vue-next';
import { authState } from '../../store/auth';

const isEditing = ref(false);
const profilePhotoInput = ref(null);
const certFileInput = ref(null);

const profile = ref(null);

const newSkill = ref('');
const newCert = ref({ name: '', issuer: '', year: '', file: null });

const triggerPhotoUpload = () => profilePhotoInput.value.click();

const handlePhotoUpload = (event) => {
  const file = event.target.files[0];
  if (file) {
    const reader = new FileReader();
    reader.onload = (e) => {
      profile.value.avatar = e.target.result;
    };
    reader.readAsDataURL(file);
  }
};
onMounted(async () => {
  try {
    const data = await getProfile();

    profile.value = {
      user_id: data.user_id,
      name: data.name,
      email: data.email,
      role: data.role,
      bio: data.bio || '',
      phone: data.phone || '',
      avatar: null,
      skills: data.skills ? data.skills.split(',') : [],

      socials: {
        github: data.github || '',
        linkedin: data.linkedin || '',
        twitter: data.twitter || '',
        website: data.website || ''
      },

      certifications: []
    };

    console.log("PROFILE:", profile.value);

  } catch (err) {
    console.error(err);
  }
});
const addSkill = () => {
  if (newSkill.value.trim() && !profile.value.skills.includes(newSkill.value)) {
    profile.value.skills.push(newSkill.value.trim());
    newSkill.value = '';
  }
};

const removeSkill = (skill) => {
  profile.value.skills = profile.value.skills.filter(s => s !== skill);
};

const triggerCertUpload = () => certFileInput.value.click();

const handleCertFile = (event) => {
  const file = event.target.files[0];
  if (file) {
    newCert.value.file = file;
  }
};

const addCert = () => {
  if (newCert.value.name && newCert.value.issuer) {
    profile.value.certifications.push({
      id: Date.now(),
      name: newCert.value.name,
      issuer: newCert.value.issuer,
      year: newCert.value.year || new Date().getFullYear().toString(),
      fileName: newCert.value.file ? newCert.value.file.name : 'No file attached'
    });
    newCert.value = { name: '', issuer: '', year: '', file: null };
  }
};

const removeCert = (id) => {
  profile.value.certifications = profile.value.certifications.filter(c => c.id !== id);
};

const toggleEdit = async () => {
  if (isEditing.value) {
    try {
      await updateProfile(profile.value.user_id, {
        name: profile.value.name,
        skills: profile.value.skills.join(','),
        bio: profile.value.bio,
        phone: profile.value.phone,

        // ✅ socials
        github: profile.value.socials.github,
        linkedin: profile.value.socials.linkedin,
        twitter: profile.value.socials.twitter,
        website: profile.value.socials.website,
      });

      console.log("Profile updated");

    } catch (err) {
      console.error(err);
    }
  }

  isEditing.value = !isEditing.value;
};
</script>

<template>
  <DashboardLayout>
    <div v-if="profile">
      <div class="max-w-5xl mx-auto space-y-12 pb-20">
        <!-- Profile Header Area -->
        <div class="relative">
          <!-- Banner -->
          <div class="h-64 w-full rounded-[3.5rem] bg-gradient-to-br from-[var(--accent-color)] via-emerald-800 to-[var(--bg-main)] border border-[var(--border-color)] overflow-hidden relative group">
            <div class="absolute inset-0 bg-[url('https://www.transparenttextures.com/patterns/cubes.png')] opacity-10"></div>
            <div class="absolute inset-0 bg-gradient-to-t from-black/20 to-transparent"></div>
          </div>

          <!-- Profile Info Overlay -->
          <div class="absolute -bottom-24 left-0 right-0 px-12 flex flex-col md:flex-row items-center md:items-end gap-8">
            <!-- Big Avatar -->
            <div class="relative group">
              <div 
                class="h-44 w-44 rounded-[3.5rem] p-2 bg-[var(--bg-main)] border border-[var(--border-color)] shadow-2xl transition-all duration-500 hover:rotate-2 relative z-10"
                :class="isEditing ? 'cursor-pointer hover:scale-105' : ''"
                @click="isEditing && triggerPhotoUpload()"
              >
                <Avatar 
                  :name="profile.name" 
                  :src="profile.avatar"
                  class="h-full w-full rounded-[2.8rem] text-4xl font-black bg-gradient-to-br from-[var(--accent-color)]/20 to-white/10" 
                />
                
                <!-- Edit Overlay for Photo -->
                <div v-if="isEditing" class="absolute inset-2 rounded-[2.8rem] bg-black/40 flex items-center justify-center opacity-0 group-hover:opacity-100 transition-opacity z-20">
                  <Camera class="h-10 w-10 text-white" />
                </div>
              </div>
              <input type="file" ref="profilePhotoInput" class="hidden" @change="handlePhotoUpload" accept="image/*" />
            </div>

            <!-- Name & Role -->
            <div class="flex-1 text-center md:text-left mt-4 pb-4 space-y-2">
              <div class="flex flex-col md:flex-row md:items-center gap-4">
                <h1 class="text-4xl font-black text-[var(--text-main)] tracking-tighter">{{ profile.name }}</h1>
                <Badge variant="emerald" class="w-fit mx-auto md:mx-0 font-black uppercase tracking-[0.2em] text-[10px] py-1 px-4">
                  {{ profile.role }}
                </Badge>
              </div>
              <p class="text-[var(--text-muted)] font-black flex items-center justify-center md:justify-start gap-2 uppercase tracking-widest text-[11px]">
                <Globe class="h-3.5 w-3.5 text-[var(--accent-color)]" />
                Professional Creator
                <span class="text-[var(--border-color)] mx-1">•</span>
                <span class="text-[var(--accent-color)]">Verified Squad</span>
              </p>
            </div>

            <!-- Action Buttons -->
            <div class="pb-4 flex items-center gap-3">
              <Button @click="toggleEdit" :variant="isEditing ? 'emerald' : 'primary'" class="rounded-[1.5rem] px-8 py-6 h-14 shadow-xl shadow-[var(--accent-color)]/20 flex items-center gap-3 transform hover:scale-105 active:scale-95 transition-all">
                  <component :is="isEditing ? Save : Edit3" class="h-5 w-5" />
                  <span class="font-black uppercase tracking-widest text-xs">{{ isEditing ? 'Save Profile' : 'Edit Profile' }}</span>
              </Button>
            </div>
          </div>
        </div>

        <!-- Main Profile Grid -->
        <div class="pt-24 grid grid-cols-1 md:grid-cols-12 gap-10">
          
          <!-- Sidebar: Contact, Socials, Certs -->
          <div class="md:col-span-4 space-y-10">
            
            <!-- Contact & Socials -->
            <Card class="border-[var(--border-color)] overflow-hidden p-4 space-y-8">
              <div class="space-y-6">
                <h3 class="text-xs font-black uppercase tracking-[0.2em] text-[var(--accent-color)]">Identity & Connectivity</h3>
                
                <div class="space-y-4">
                  <div class="flex flex-col gap-1">
                    <span class="text-[10px] font-black uppercase text-[var(--text-muted)] tracking-widest">Email Address</span>
                    <div v-if="!isEditing" class="flex items-center gap-3 text-sm font-bold text-[var(--text-main)]">
                      <Mail class="h-4 w-4 text-[var(--accent-color)]" />
                      {{ profile.email }}
                    </div>
                    <input 
                      v-else 
                      v-model="profile.email"
                      type="email"
                      class="w-full bg-[var(--bg-main)] border border-[var(--border-color)] rounded-xl py-2 px-3 text-sm font-bold focus:outline-none focus:border-[var(--accent-color)] transition-all"
                    />
                  </div>

                  <div class="flex flex-col gap-1">
                    <span class="text-[10px] font-black uppercase text-[var(--text-muted)] tracking-widest">
                      Phone Number
                    </span>

                    <div v-if="!isEditing" class="text-sm font-bold text-[var(--text-main)]">
                      {{ profile.phone || 'Not provided' }}
                    </div>

                    <input 
                      v-else 
                      v-model="profile.phone"
                      type="text"
                      placeholder="Enter phone number"
                      class="w-full bg-[var(--bg-main)] border border-[var(--border-color)] rounded-xl py-2 px-3 text-sm font-bold"
                    />
                  </div>

                  <div class="flex flex-col gap-3">
                    <span class="text-[10px] font-black uppercase text-[var(--text-muted)] tracking-widest">Digital Presence</span>
                    
                    <div class="grid grid-cols-1 gap-3">
                      <div v-for="(val, key) in profile.socials" :key="key" class="flex items-center gap-3">
                        <div class="h-10 w-10 rounded-2xl bg-[var(--bg-main)] flex items-center justify-center text-[var(--text-muted)] border border-[var(--border-color)]">
                          <Github v-if="key === 'github'" class="h-4 w-4" />
                          <Linkedin v-if="key === 'linkedin'" class="h-4 w-4" />
                          <Twitter v-if="key === 'twitter'" class="h-4 w-4" />
                          <Globe v-if="key === 'website'" class="h-4 w-4" />
                        </div>
                        <div v-if="!isEditing" class="text-xs font-black text-[var(--text-main)] truncate max-w-[150px] uppercase tracking-tighter">
                          {{ key }}
                        </div>
                        <input 
                          v-else 
                          v-model="profile.socials[key]"
                          type="text"
                          :placeholder="`Enter ${key} URL`"
                          class="flex-1 bg-[var(--bg-main)] border border-[var(--border-color)] rounded-xl py-2 px-3 text-[10px] font-bold focus:outline-none focus:border-[var(--accent-color)] transition-all"
                        />
                      </div>
                    </div>
                  </div>
                </div>
              </div>
            </Card>

            <!-- Certifications -->
            <Card class="border-[var(--border-color)] p-4 space-y-6 bg-gradient-to-br from-[var(--bg-card)] to-[var(--accent-color)]/5">
              <div class="flex items-center justify-between pb-4">
                <h3 class="text-xs font-black uppercase tracking-[0.2em] text-[var(--accent-color)]">Credentials</h3>
                <Award class="h-4 w-4 text-[var(--accent-color)]" />
              </div>

              <div class="space-y-4">
                <div v-for="cert in profile.certifications" :key="cert.id" class="group relative p-4 rounded-3xl bg-[var(--bg-main)] border border-[var(--border-color)] hover:border-[var(--accent-color)] transition-all duration-300">
                  <div class="flex items-start gap-4">
                    <div class="h-10 w-10 rounded-2xl bg-[var(--accent-color)]/10 flex items-center justify-center text-[var(--accent-color)]">
                      <Award class="h-6 w-6" />
                    </div>
                    <div class="flex-1 min-w-0">
                      <p class="text-[11px] font-black text-[var(--text-main)] uppercase tracking-tight leading-tight mb-1">{{ cert.name }}</p>
                      <p class="text-[9px] text-[var(--text-muted)] font-black uppercase tracking-widest">{{ cert.issuer }} • {{ cert.year }}</p>
                      <div class="mt-2 flex items-center gap-1.5 text-[8px] font-black text-[var(--accent-color)] bg-[var(--accent-color)]/5 w-fit px-2 py-1 rounded-lg">
                        <FileText class="h-2.5 w-2.5" />
                        {{ cert.fileName }}
                      </div>
                    </div>
                  </div>
                  <!-- Delete btn -->
                  <button v-if="isEditing" @click="removeCert(cert.id)" class="absolute -top-2 -right-2 h-6 w-6 rounded-full bg-red-500 text-white flex items-center justify-center opacity-0 group-hover:opacity-100 transition-opacity shadow-lg">
                    <Trash2 class="h-3 w-3" />
                  </button>
                </div>

                <!-- Add Cert Form -->
                <div v-if="isEditing" class="p-4 rounded-3xl border border-dashed border-[var(--accent-color)]/40 bg-[var(--accent-color)]/5 space-y-3">
                  <input v-model="newCert.name" placeholder="Certification Name" class="w-full bg-[var(--bg-main)] border border-[var(--border-color)] rounded-xl py-2 px-3 text-[10px] font-bold focus:outline-none" />
                  <div class="grid grid-cols-2 gap-2">
                    <input v-model="newCert.issuer" placeholder="Issuer" class="bg-[var(--bg-main)] border border-[var(--border-color)] rounded-xl py-2 px-3 text-[10px] font-bold focus:outline-none" />
                    <input v-model="newCert.year" placeholder="Year" class="bg-[var(--bg-main)] border border-[var(--border-color)] rounded-xl py-2 px-3 text-[10px] font-bold focus:outline-none" />
                  </div>
                  <div 
                    @click="triggerCertUpload"
                    class="w-full border border-dashed border-[var(--accent-color)]/20 rounded-xl py-2 px-3 flex items-center justify-center gap-2 cursor-pointer hover:bg-[var(--accent-color)]/10 transition-all"
                  >
                    <Upload class="h-3 w-3 text-[var(--accent-color)]" />
                    <span class="text-[9px] font-black text-[var(--text-muted)] uppercase">{{ newCert.file ? newCert.file.name : 'Upload Certificate' }}</span>
                  </div>
                  <input type="file" ref="certFileInput" class="hidden" @change="handleCertFile" />
                  <Button @click="addCert" size="sm" class="w-full rounded-xl py-2 text-[10px] font-black uppercase tracking-widest">Add Credential</Button>
                </div>
              </div>
            </Card>
          </div>

          <!-- Main Col: Bio & Skills -->
          <div class="md:col-span-8 space-y-10">
            <!-- Bio -->
            <Card class="border-[var(--border-color)] p-4 space-y-6">
              <div class="flex items-center gap-3 pb-4">
                <div class="h-10 w-10 rounded-2xl bg-violet-500/10 flex items-center justify-center text-violet-500">
                  <User class="h-6 w-6" />
                </div>
                <h2 class="text-2xl font-black text-[var(--text-main)] tracking-tight">The <span class="text-violet-500">Manifesto</span></h2>
              </div>
              <div v-if="!isEditing" class="text-lg font-medium text-[var(--text-muted)] leading-relaxed italic border-l-4 border-violet-500/20 pl-6 py-2">
                {{ profile.bio }}
              </div>
              <textarea 
                v-else 
                v-model="profile.bio"
                rows="6" 
                class="w-full p-6 bg-[var(--bg-main)] border border-[var(--border-color)] rounded-[2.5rem] text-sm font-medium focus:outline-none focus:ring-4 focus:ring-violet-500/5 transition-all outline-none"
                placeholder="Tell your story..."
              ></textarea>
            </Card>

            <!-- Skills -->
            <Card class="border-[var(--border-color)] p-4 space-y-8">
              <div class="flex items-center justify-between">
                <div class="flex items-center gap-3 pb-4">
                  <div class="h-10 w-10 rounded-2xl bg-orange-500/10 flex items-center justify-center text-orange-500">
                    <Shield class="h-6 w-6" />
                  </div>
                  <h2 class="text-2xl font-black text-[var(--text-main)] tracking-tight">Expertise <span class="text-orange-500">Stack</span></h2>
                </div>
                
                <div v-if="isEditing" class="flex items-center gap-2">
                  <input 
                    v-model="newSkill" 
                    @keyup.enter="addSkill"
                    placeholder="New Skill..." 
                    class="bg-[var(--bg-main)] border border-[var(--border-color)] rounded-xl py-2 px-4 text-xs font-bold outline-none focus:border-orange-500/50"
                  />
                  <button @click="addSkill" class="p-2 bg-orange-500 text-white rounded-xl hover:scale-110 transition-transform">
                    <Plus class="h-4 w-4" />
                  </button>
                </div>
              </div>

              <div class="flex flex-wrap gap-4">
                <div 
                  v-for="skill in profile.skills" 
                  :key="skill"
                  class="group relative"
                >
                  <div class="px-6 py-3 rounded-2xl bg-[var(--bg-main)] border border-[var(--border-color)] text-xs font-bold text-[var(--text-main)] transition-all hover:border-orange-500 hover:text-orange-500 hover:shadow-xl hover:shadow-orange-500/10 cursor-default flex items-center gap-2">
                    <div class="h-2 w-2 rounded-full bg-orange-500"></div>
                    {{ skill }}
                  </div>
                  <!-- Delete btn -->
                  <button v-if="isEditing" @click="removeSkill(skill)" class="absolute -top-2 -right-2 h-5 w-5 rounded-full bg-red-500 text-white flex items-center justify-center opacity-0 group-hover:opacity-100 transition-opacity">
                    <Trash2 class="h-2.5 w-2.5" />
                  </button>
                </div>
              </div>
            </Card>
          </div>
        </div>
      </div>
    </div>
  </DashboardLayout>
</template>

<style scoped>
/* Abstract shadow gradients */
.avatar-ring {
  box-shadow: 0 0 40px rgba(var(--accent-color-rgb), 0.2);
}
</style>

