<script setup>
import { useRoute, useRouter } from 'vue-router';
import { 
  ArrowLeft, 
  Calendar, 
  Clock, 
  FileText, 
  Users, 
  MessageSquare, 
  ChevronRight,
  TrendingUp,
  Cpu,
  Target,
  Shield,
  Smartphone,
  CheckCircle,
  DollarSign
} from 'lucide-vue-next';
import { Button, Card, Badge, Avatar } from '../../components/ui';
import DashboardLayout from '../../components/layout/DashboardLayout.vue';
import ProgressBar from '../../components/client/ProgressBar.vue';
import MilestoneTimeline from '../../components/client/MilestoneTimeline.vue';
import ChatBox from '../../components/chat/ChatBox.vue';
import { ref, computed, onMounted } from 'vue';
import { authState } from '../../store/auth';
import { getProjectDetails, getProjectTasks, getProjectComments, addComment } from '../../services/clientService';

const route = useRoute();
const router = useRouter();
const projectId = parseInt(route.params.id);

const project = ref(null);
const tasks = ref([]);
const comments = ref([]);
const loading = ref(true);
const error = ref(null);
const newComment = ref('');

onMounted(async () => {
  try {
    const [projectData, tasksData, commentsData] = await Promise.all([
      getProjectDetails(projectId),
      getProjectTasks(projectId),
      getProjectComments(projectId)
    ]);
    project.value = projectData;
    tasks.value = tasksData;
    // CHANGED: map backend comments to format expected by ChatBox components
    comments.value = (Array.isArray(commentsData) ? commentsData : []).map(c => ({
      id: c.comment_id,
      content: c.message,
      sender: c.sender ? c.sender.name : 'Unknown',
      time: new Date(c.created_at).toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' }),
      isMe: c.sender && c.sender.name === authState.user.name
    }));
  } catch (err) {
    error.value = 'Failed to load project details';
    console.error(err);
  } finally {
    loading.value = false;
  }
});

const onSendMessage = async (message) => {
  try {
    await addComment(projectId, message);
    // CHANGED: push to local list in correct format
    comments.value.push({ 
      id: Date.now(), 
      content: message, 
      sender: authState.user.name,
      time: new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' }),
      isMe: true 
    });
    newComment.value = '';
  } catch (err) {
    console.error('Failed to add comment:', err);
  }
};

// CHANGED: removed premature redirect — project.value is always null here since onMounted hasn't run yet
// The v-if="!loading && !error && project" in template handles the empty state correctly

const activeTab = ref('overview');
const tabs = [
  { id: 'overview', label: 'Overview', icon: FileText },
  { id: 'milestones', label: 'Milestones', icon: Target },
  { id: 'team', label: 'Team', icon: Users },
  { id: 'messages', label: 'Messages', icon: MessageSquare }
];

// Use real milestones from the backend
const computedMilestones = computed(() => {
  if (!project.value || !project.value.milestones) return [];
  return project.value.milestones.map(m => ({
    title: m.title,
    status: m.status, // already mapped to 'completed' / 'pending' in backend
    date: m.date ? new Date(m.date).toLocaleDateString() : 'TBD',
    description: m.description || 'Milestone goal'
  }));
});

// CHANGED: Show manager in the team list if project.team is empty
const computedTeam = computed(() => {
  if (project.value?.team && project.value.team.length > 0) return project.value.team;
  if (!project.value?.manager) return [];
  
  return [{
    name: project.value.manager.name,
    role: 'Project Manager',
    avatar: project.value.manager.name.substring(0, 2).toUpperCase(),
    email: project.value.manager.email
  }];
});

const downloadBrief = () => {
  if (!project.value?.file_path) return;
  const baseUrl = import.meta.env.VITE_API_BASE_URL.replace('/api', '');
  window.open(`${baseUrl}/uploads/${project.value.file_path}`, '_blank');
};
</script>

<template>
  <DashboardLayout>
    <div>
      <div v-if="loading" class="text-center py-20">Loading project details...</div>
      <div v-if="error" class="text-center py-20 text-red-500">{{ error }}</div>
      <div v-if="!loading && !error && project" class="space-y-12">
      <!-- Breadcrumb & Back -->
      <div class="flex items-center justify-between pb-8 border-b-2 border-[var(--border-color)]">
        <div class="flex items-center gap-6">
          <router-link to="/client/projects">
            <button class="h-14 w-14 rounded-2xl bg-[var(--bg-card)] border border-[var(--border-color)] flex items-center justify-center text-[var(--accent-color)] hover:scale-110 transition-all shadow-md group">
              <ArrowLeft class="h-6 w-6 group-hover:-translate-x-1 transition-transform stroke-[2.5]" />
            </button>
          </router-link>
          <div class="space-y-1">
            <div class="flex items-center gap-2">
              <span class="text-[10px] font-black text-[var(--accent-color)] uppercase tracking-widest">Active Project</span>
              <span class="h-1.5 w-1.5 rounded-full bg-[var(--accent-color)] shadow-[0_0_8px_#5DEE92]"></span>
              <span class="text-[10px] font-bold text-[var(--text-muted)] uppercase tracking-widest">CREATIVECLOUD-{{ project.project_id }}-P</span>
            </div>
            <h1 class="text-4xl font-black text-[var(--text-main)] tracking-tight uppercase leading-none">{{ project.title }}</h1>
          </div>
        </div>
        <div class="hidden md:flex items-center gap-4">
          <Badge :class="[
            project.status === 'InProgress' ? 'bg-[#5DEE92]/10 text-[#5DEE92] border-[#5DEE92]/20' : project.status === 'Completed' ? 'bg-blue-500/10 text-blue-400 border-blue-500/20' : 'bg-amber-500/10 text-amber-400 border-amber-500/20', // CHANGED: handle backend status values
            'px-6 py-2 font-black uppercase text-[11px] tracking-widest border border-solid rounded-2xl'
          ]">
            {{ project.status }}
          </Badge>
        </div>
      </div>

      <div class="grid grid-cols-1 lg:grid-cols-12 gap-12">
        <!-- Project Stats Sidebar -->
        <div class="lg:col-span-4 space-y-8 order-2 lg:order-1">
          <Card class="p-8 bg-[var(--bg-card)]/40 border-[var(--border-color)] border-solid rounded-[2.5rem] relative overflow-hidden group">
            <!-- Background Effect -->
            <div class="absolute -right-12 -top-12 h-40 w-40 bg-[var(--accent-color)] opacity-5 blur-[60px] group-hover:opacity-15 transition-all"></div>
            
            <div class="space-y-10 relative">
              <div>
                <h3 class="text-sm font-black text-[var(--text-main)] uppercase tracking-[0.2em] mb-6 flex items-center gap-3">
                  <Cpu class="h-5 w-5 text-[var(--accent-color)]" />
                  Live Tracking
                </h3>
                <ProgressBar :progress="project.progress" height="h-3" show-label />
                <p class="text-[10px] font-bold text-[var(--text-muted)] mt-4 uppercase tracking-widest italic leading-relaxed opacity-70">
                  Last updated: {{ new Date().toLocaleDateString() }} by System AI
                </p>
              </div>

              <div class="grid grid-cols-2 gap-4">
                  <span class="text-[9px] font-black text-[var(--text-muted)] uppercase tracking-widest mb-1 block">Budget</span>
                  <span class="text-lg font-black text-[var(--text-main)] italic">₹{{ Number(project.budget || 0).toLocaleString() }}</span>
                </div>
                <div class="p-6 bg-[var(--bg-main)]/50 rounded-2xl border border-[var(--border-color)] border-solid group-hover:bg-[var(--bg-main)] transition-all">
                  <span class="text-[9px] font-black text-[var(--text-muted)] uppercase tracking-widest mb-1 block">Deadline</span>
                  <span class="text-lg font-black text-[var(--text-main)] flex items-center gap-1">
                     <Clock class="h-4 w-4 text-[var(--accent-color)]" />
                  </span>
                  <p class="text-[10px] font-black text-[var(--text-main)]">
                    {{ project.deadline ? new Date(project.deadline).toLocaleDateString(undefined, { month: 'short', day: 'numeric', year: 'numeric' }) : 'No Deadline' }}
                  </p>
                </div>
              </div>

              <div class="space-y-6">
                <h3 class="text-sm font-black text-[var(--text-main)] uppercase tracking-[0.2em] flex items-center gap-3 border-b border-[var(--border-color)]/40 pb-4">
                  <Users class="h-5 w-5 text-[var(--accent-color)]" />
                  Project Squad
                </h3>
                <div v-if="computedTeam.length > 0" class="space-y-5">
                  <div v-for="member in computedTeam" :key="member.name" class="flex items-center justify-between group/mem">
                    <div class="flex items-center gap-4">
                      <div class="h-10 w-10 rounded-2xl bg-[var(--bg-main)] border border-[var(--border-color)] flex items-center justify-center font-black text-xs text-[var(--accent-color)] group-hover/mem:scale-110 transition-transform">
                        {{ member.avatar }}
                      </div>
                      <div>
                        <p class="text-xs font-black text-[var(--text-main)] uppercase tracking-tight">{{ member.name }}</p>
                        <p class="text-[9px] font-bold text-[var(--text-muted)] uppercase tracking-widest">{{ member.role }}</p>
                      </div>
                    </div>
                    <Badge 
                      v-if="member.role === 'Freelancer'" 
                      class="bg-purple-500/10 text-purple-400 border-purple-500/20 px-3 py-1 font-black uppercase text-[8px] tracking-[0.15em] border border-solid rounded-lg"
                    >
                      Managed Externally
                    </Badge>
                    <div v-else class="h-2 w-2 rounded-full bg-[#5DEE92] shadow-[0_0_8px_#5DEE92]"></div>
                  </div>
                </div>
              </div>

              <!-- New: Source Files Section -->
              <div v-if="project.file_path" class="pt-6 border-t border-[var(--border-color)]/40">
                <h3 class="text-sm font-black text-[var(--text-main)] uppercase tracking-[0.2em] flex items-center gap-3 mb-6">
                  <FileText class="h-5 w-5 text-[var(--accent-color)]" />
                  Project Assets
                </h3>
                <div 
                  @click="downloadBrief" 
                  class="flex items-center justify-between p-4 bg-violet-500/5 border border-violet-500/20 rounded-2xl hover:bg-violet-500/10 transition-all group/file cursor-pointer"
                >
                  <div class="flex items-center gap-3">
                    <Download class="h-5 w-5 text-violet-400" />
                    <span class="text-[10px] font-black text-violet-200 uppercase tracking-widest">Download Brief</span>
                  </div>
                  <ArrowUpRight class="h-4 w-4 text-violet-400 opacity-0 group-hover/file:opacity-100 transition-all" />
                </div>
              </div>
            </Card>

          <!-- Tooltip Card -->
          <Card class="p-6 bg-purple-500/5 border-purple-500/20 border-solid rounded-[2rem] border-2">
             <div class="flex gap-4">
               <div class="h-10 w-10 flex-shrink-0 rounded-2xl bg-purple-500/10 border border-purple-500/20 flex items-center justify-center text-purple-400">
                 <Shield class="h-5 w-5" />
               </div>
               <p class="text-[10px] font-bold text-purple-200/80 leading-relaxed uppercase tracking-widest">
                 Freelancers are managed via the project manager. Direct communication is restricted for efficiency.
               </p>
             </div>
          </Card>
        </div>

        <!-- Main Content Area -->
        <div class="lg:col-span-8 space-y-10 order-1 lg:order-2">
          <!-- Navigation Tabs -->
          <div class="flex p-1.5 bg-[var(--bg-card)]/40 border border-[var(--border-color)]/80 rounded-2.5xl backdrop-blur-xl w-fit">
            <button 
              v-for="tab in tabs" 
              :key="tab.id"
              @click="activeTab = tab.id"
              class="px-6 py-3 rounded-2xl text-[10px] font-black uppercase tracking-[0.15em] transition-all flex items-center gap-3"
              :class="[
                activeTab === tab.id 
                  ? 'bg-[var(--accent-color)] text-black shadow-lg shadow-[var(--accent-color)]/20 scale-105' 
                  : 'text-[var(--text-muted)] hover:text-[var(--text-main)] hover:bg-[var(--bg-main)]'
              ]"
            >
              <component :is="tab.icon" class="h-4 w-4" />
              {{ tab.label }}
            </button>
          </div>

          <!-- Tab Content -->
          <div class="animate-fade-in min-h-[500px]">
            <!-- Overview Tab -->
            <div v-if="activeTab === 'overview'" class="space-y-10">
              <Card class="p-10 bg-[var(--bg-card)]/20 border-[var(--border-color)]/60 border-solid rounded-[3rem] relative overflow-hidden">
                 <div class="space-y-8 relative">
                   <div>
                     <h2 class="text-2xl font-black text-[var(--accent-color)] stroke-text uppercase italic mb-6">Case Brief</h2>
                     <p class="text-base text-[var(--text-main)] font-medium leading-loose opacity-90 first-letter:text-5xl first-letter:font-black first-letter:text-[var(--accent-color)] first-letter:mr-3 first-letter:float-left uppercase tracking-tight">
                       {{ project.description }}
                     </p>
                   </div>
                   
                   <div class="grid grid-cols-1 md:grid-cols-2 gap-10 pt-10 border-t border-[var(--border-color)]/40">
                     <div class="space-y-4">
                       <h4 class="text-sm font-black text-[var(--text-main)] uppercase tracking-widest flex items-center gap-3">
                         <Target class="h-5 w-5 text-[var(--accent-color)]" />
                         Strategic Goals
                       </h4>
                       <ul class="space-y-3">
                          <li v-for="i in 3" :key="i" class="flex items-center gap-4 group/item">
                            <CheckCircle class="h-4 w-4 text-[var(--accent-color)] group-hover/item:scale-125 transition-transform" />
                            <span class="text-[11px] font-bold text-[var(--text-muted)] uppercase tracking-widest">Optimized Performance Goal #{{ i }}</span>
                          </li>
                       </ul>
                     </div>
                     <div class="space-y-4">
                       <h4 class="text-sm font-black text-[var(--text-main)] uppercase tracking-widest flex items-center gap-3">
                         <Shield class="h-5 w-5 text-[var(--accent-color)]" />
                         Compliance
                       </h4>
                       <p class="text-[10px] font-bold text-[var(--text-muted)] leading-relaxed uppercase tracking-widest opacity-80 italic">
                          All project assets are secured under the CreativeCloud Intellectual Property agreement. Real-time encryption active.
                       </p>
                     </div>
                   </div>
                 </div>
              </Card>
            </div>

            <!-- Milestones Tab -->
            <div v-if="activeTab === 'milestones'" class="space-y-8">
              <div class="p-8 bg-[var(--bg-main)]/50 rounded-[3rem] border border-[var(--border-color)]/60">
                <MilestoneTimeline v-if="computedMilestones.length > 0" :milestones="computedMilestones" />
                <div v-else class="text-center py-10 text-[var(--text-muted)] text-xs uppercase tracking-widest italic">
                  No milestones recorded for this project yet.
                </div>
              </div>
            </div>

            <!-- Team Tab -->
            <div v-if="activeTab === 'team' && computedTeam.length > 0" class="grid grid-cols-1 md:grid-cols-2 gap-8">
              <Card 
                v-for="member in computedTeam" 
                :key="member.name" 
                class="p-8 bg-[var(--bg-card)]/40 border-[var(--border-color)]/60 border-solid rounded-[2.5rem] hover:border-[var(--accent-color)]/30 transition-all group"
              >
                <div class="flex flex-col items-center text-center space-y-6">
                  <div class="h-24 w-24 rounded-[2rem] bg-[var(--bg-main)] border-2 border-[var(--border-color)] flex items-center justify-center font-black text-3xl text-[var(--accent-color)] group-hover:rotate-6 transition-all shadow-xl">
                    {{ member.avatar }}
                  </div>
                  <div class="space-y-1">
                    <h3 class="text-xl font-black text-[var(--text-main)] uppercase tracking-tighter">{{ member.name }}</h3>
                    <p class="text-xs font-black text-[var(--accent-color)] uppercase tracking-[0.2em]">{{ member.role }}</p>
                  </div>
                  <div class="pt-6 border-t border-[var(--border-color)]/40 w-full flex justify-center gap-6">
                    <div class="flex flex-col items-center">
                      <span class="text-[10px] font-black text-[var(--text-main)] uppercase">15</span>
                      <span class="text-[8px] font-bold text-[var(--text-muted)] uppercase">Tasks</span>
                    </div>
                    <div class="w-[1px] h-6 bg-[var(--border-color)]"></div>
                    <div class="flex flex-col items-center">
                      <span class="text-[10px] font-black text-[var(--text-main)] uppercase">98%</span>
                      <span class="text-[8px] font-bold text-[var(--text-muted)] uppercase">Score</span>
                    </div>
                  </div>
                  <Button 
                    v-if="member.role !== 'Freelancer'" 
                    variant="outline" 
                    @click="router.push(`/client/messages?chat=${member.name.toLowerCase().replace(/\s+/g, '-')}`)"
                    class="w-full rounded-2xl text-[10px] font-black uppercase tracking-widest border-2 py-3 hover:bg-[var(--accent-color)] hover:text-black transition-all"
                  >
                    Chat Privately
                  </Button>
                  <div v-else class="text-[9px] font-bold text-purple-400 uppercase tracking-widest bg-purple-500/10 px-4 py-2 rounded-xl border border-purple-500/20 w-full">
                    Managed via Manager
                  </div>
                </div>
              </Card>
            </div>

            <!-- Messages Tab -->
            <div v-if="activeTab === 'messages'" class="animate-fade-in relative z-10">
              <ChatBox 
                :channel-name="`PROJ-${project.project_id} | ${project.title}`"
                :messages="comments"
                @send="onSendMessage"
              />
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
  </DashboardLayout>
</template>

<style scoped>
.stroke-text {
  -webkit-text-stroke: 1px var(--accent-color);
  color: transparent;
}

@keyframes fade-in {
  from { opacity: 0; transform: translateY(10px); }
  to { opacity: 1; transform: translateY(0); }
}

.animate-fade-in {
  animation: fade-in 0.5s ease-out forwards;
}
</style>