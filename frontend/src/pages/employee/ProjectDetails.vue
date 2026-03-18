<script setup>
import { ref, computed } from 'vue';
import { useRoute } from 'vue-router';
import DashboardLayout from '../../components/layout/DashboardLayout.vue';
import Card from '../../components/ui/Card.vue';
import Badge from '../../components/ui/Badge.vue';
import MilestoneList from '../../components/project/MilestoneList.vue';
import TeamMembers from '../../components/project/TeamMembers.vue';
import ChatBox from '../../components/chat/ChatBox.vue';
import { Briefcase, Calendar, FileText, Info, MessageSquare, ChevronLeft, Download, Upload, Plus } from 'lucide-vue-next';
import { authState } from '../../store/auth';

const route = useRoute();
const activeChatTab = ref('manager'); // 'manager' or 'client'
const fileInput = ref(null);

// Mock Project Data (Using reactive ref for state changes)
const project = ref({
  id: route.params.id,
  name: 'SaaS Platform Redesign',
  description: 'Our primary objective is to redesign the entire user experience of the client\'s core SaaS platform. The focus is on a modern, dark-themed interface with glassmorphism elements to appeal to a younger, tech-savvy audience.',
  status: 'In Progress',
  deadline: 'March 25, 2026',
  client: {
    name: 'CreativeCloud Solutions',
    contact: 'Sonal Varma',
    email: 'sonal@CreativeCloud.ai'
  },
  milestones: [
    { id: 1, title: 'UX Audit & Research', description: 'Analyze current pain points and competitor landscape.', status: 'complete', dueDate: 'Mar 05' },
    { id: 2, title: 'Lo-Fi Wireframes', description: 'Basic layout structure and user flow mapping.', status: 'complete', dueDate: 'Mar 12' },
    { id: 3, title: 'Visual Design System', description: 'Defining colors, typography, and core components.', status: 'inprogress', dueDate: 'Mar 20' },
    { id: 4, title: 'Hi-Fi Prototyping', description: 'Interactive prototypes for user testing.', status: 'due', dueDate: 'Mar 28' }
  ],
  members: [
    { id: 1, name: 'Arjun Sharma', role: 'Project Manager' },
    { id: 2, name: 'Priya Patel', role: 'Lead Designer' },
    { id: 3, name: 'Rahul Joshi', role: 'Frontend Engineer' }
  ],
  files: [
    { name: 'Branding_Guide.pdf', size: '4.2 MB', date: 'Mar 01' },
    { name: 'Wireframes_v2.fig', size: '18.5 MB', date: 'Mar 10' }
  ],
  messages: {
    manager: [
      { id: 1, sender: 'Arjun Sharma', content: 'Hey team, how is the design system coming along?', time: '09:30 AM' },
      { id: 2, sender: 'Priya Patel', content: 'Going well! I should have the primary components ready by EOD.', time: '10:15 AM' }
    ],
    client: [
      { id: 1, sender: 'Sonal Varma', content: 'Really liked the initial wireframes. Can we make the dashboard more compact?', time: 'Yesterday' }
    ]
  }
});

const isFreelancer = computed(() => authState.user.role === 'freelancer');

const handleSendMessage = (content) => {
  const newMsg = {
    id: project.value.messages[activeChatTab.value].length + 1,
    sender: authState.user.name,
    content: content,
    time: new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' })
  };
  project.value.messages[activeChatTab.value].push(newMsg);
};

const updateMilestoneStatus = ({ id, status }) => {
  const milestone = project.value.milestones.find(m => m.id === id);
  if (milestone) {
    milestone.status = status;
  }
};

const triggerFileUpload = () => {
  fileInput.value.click();
};

const handleFileUpload = (event) => {
  const files = event.target.files;
  if (!files.length) return;

  for (let i = 0; i < files.length; i++) {
    const file = files[i];
    project.value.files.push({
      name: file.name,
      size: (file.size / (1024 * 1024)).toFixed(1) + ' MB',
      date: new Date().toLocaleDateString([], { month: 'short', day: '2-digit' })
    });
  }
  
  // Reset input
  event.target.value = '';
};
</script>

<template>
  <DashboardLayout>
    <div class="space-y-6">
      <!-- Back Header -->
      <div class="flex items-center justify-between">
        <router-link to="/employee/projects" class="flex items-center gap-2 text-sm font-bold text-[var(--text-muted)] hover:text-[var(--accent-color)] transition-colors group">
          <ChevronLeft class="h-4 w-4 group-hover:-translate-x-1 transition-transform" />
          Back to Projects
        </router-link>
        <Badge variant="emerald">{{ project.status }}</Badge>
      </div>

      <div class="grid grid-cols-1 lg:grid-cols-3 gap-8">
        <!-- Main Content -->
        <div class="lg:col-span-2 space-y-8">
          <!-- Project Info -->
          <div>
            <h1 class="text-3xl font-black text-[var(--text-main)] tracking-tight mb-2">{{ project.name }}</h1>
            <p class="text-[var(--text-muted)] leading-relaxed font-medium">{{ project.description }}</p>
          </div>

          <!-- Milestones -->
          <MilestoneList 
            :milestones="project.milestones" 
            :is-editable="true"
            @update-status="updateMilestoneStatus"
          />

          <!-- Deliverables/Files -->
          <Card class="border-[var(--border-color)]">
            <div class="flex items-center justify-between mb-6">
              <h3 class="text-sm font-black uppercase tracking-widest text-[var(--text-main)] flex items-center gap-2">
                <FileText class="h-4 w-4 text-[var(--accent-color)]" />
                Project Deliverables
              </h3>
              
              <button 
                @click="triggerFileUpload"
                class="flex items-center gap-2 px-4 py-2 rounded-xl bg-[var(--accent-color)]/10 text-[var(--accent-color)] text-[10px] font-black uppercase hover:bg-[var(--accent-color)]/20 transition-all border border-[var(--accent-color)]/20"
              >
                <Upload class="h-3 w-3" />
                Upload File
              </button>
              <input 
                type="file" 
                ref="fileInput" 
                class="hidden" 
                multiple
                @change="handleFileUpload"
              />
            </div>

            <div v-if="project.files.length" class="grid grid-cols-1 sm:grid-cols-2 gap-4">
              <div v-for="file in project.files" :key="file.name" class="p-4 rounded-2xl bg-[var(--bg-main)]/50 border border-[var(--border-color)] flex items-center justify-between group">
                <div class="flex items-center gap-3">
                  <div class="h-10 w-10 rounded-xl bg-[var(--bg-card)] flex items-center justify-center text-[var(--accent-color)] group-hover:bg-[var(--accent-color)] group-hover:text-white transition-all duration-300">
                    <FileText class="h-5 w-5" />
                  </div>
                  <div>
                    <p class="text-xs font-bold text-[var(--text-main)]">{{ file.name }}</p>
                    <div class="flex items-center gap-2">
                      <p class="text-[10px] text-[var(--text-muted)] font-medium">{{ file.size }}</p>
                      <span class="text-[10px] text-[var(--text-muted)]/50">•</span>
                      <p class="text-[10px] text-[var(--text-muted)] font-medium">{{ file.date }}</p>
                    </div>
                  </div>
                </div>
                <button class="p-2 text-[var(--text-muted)] hover:text-[var(--accent-color)] transition-colors">
                  <Download class="h-4 w-4" />
                </button>
              </div>
            </div>
            
            <div v-else class="py-12 flex flex-col items-center justify-center text-center">
              <div class="h-16 w-16 rounded-[2rem] bg-[var(--bg-main)] border border-dashed border-[var(--border-color)] flex items-center justify-center text-[var(--text-muted)] mb-4">
                <Upload class="h-8 w-8" />
              </div>
              <p class="text-sm font-bold text-[var(--text-main)]">No deliverables yet</p>
              <p class="text-xs text-[var(--text-muted)] mt-1">Upload files to mark your progress</p>
            </div>
          </Card>
        </div>

        <!-- Sidebar -->
        <div class="space-y-8">
          <!-- Team & Client -->
          <TeamMembers :members="project.members" />

          <Card class="border-[var(--border-color)]">
            <h3 class="text-sm font-black uppercase tracking-widest text-[var(--text-main)] mb-4 flex items-center gap-2">
              <Info class="h-4 w-4 text-[var(--accent-color)]" />
              Client Information
            </h3>
            <div class="p-4 rounded-[1.5rem] bg-[var(--bg-main)]/50 border border-[var(--border-color)]">
              <p class="text-xs font-black text-[var(--text-main)] uppercase tracking-tight">{{ project.client.name }}</p>
              <p class="text-sm font-bold text-[var(--accent-color)] mt-1">{{ project.client.contact }}</p>
              <p class="text-[10px] text-[var(--text-muted)] font-medium mt-0.5">{{ project.client.email }}</p>
            </div>
          </Card>

          <!-- Chat Section -->
          <div class="space-y-4">
            <div class="flex items-center p-1 bg-[var(--bg-card)] rounded-2xl border border-[var(--border-color)]">
              <button 
                @click="activeChatTab = 'manager'"
                class="flex-1 py-2 text-[10px] font-black uppercase tracking-widest rounded-xl transition-all"
                :class="activeChatTab === 'manager' ? 'bg-[var(--accent-color)] text-white shadow-lg shadow-[var(--accent-color)]/20' : 'text-[var(--text-muted)] hover:text-[var(--text-main)]'"
              >
                Manager
              </button>
              <button 
                @click="activeChatTab = 'client'"
                class="flex-1 py-2 text-[10px] font-black uppercase tracking-widest rounded-xl transition-all"
                :class="activeChatTab === 'client' ? 'bg-[var(--accent-color)] text-white shadow-lg shadow-[var(--accent-color)]/20' : 'text-[var(--text-muted)] hover:text-[var(--text-main)]'"
              >
                Client
              </button>
            </div>

            <ChatBox 
              :channel-name="activeChatTab === 'manager' ? 'Chat with Manager' : 'Direct Client Chat'" 
              :messages="project.messages[activeChatTab]"
              :is-restricted="activeChatTab === 'client' && isFreelancer"
              @send="handleSendMessage"
            />
          </div>
        </div>
      </div>
    </div>
  </DashboardLayout>
</template>

