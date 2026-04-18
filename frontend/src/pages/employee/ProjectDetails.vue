<script setup>
import { ref, computed, onMounted } from 'vue';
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
  Download,
  Upload,
  Info,
  Briefcase,
  Layers
} from 'lucide-vue-next';
import { Button, Card, Badge, Avatar } from '../../components/ui';
import DashboardLayout from '../../components/layout/DashboardLayout.vue';
import ChatBox from '../../components/chat/ChatBox.vue';
import MilestoneList from '../../components/project/MilestoneList.vue';
import { authState } from '../../store/auth';
import { 
  getProjectById, 
  getProjectTasks, 
  getProjectComments,
  sendProjectComment,
  updateTaskStatus,
  updateMilestoneStatus
} from '../../services/employeeService';

const route = useRoute();
const router = useRouter();
const projectId = route.params.id;

const project = ref(null);
const tasks = ref([]);
const comments = ref([]);
const loading = ref(true);
const error = ref(null);
const activeTab = ref('overview');

const tabs = [
  { id: 'overview', label: 'Overview', icon: FileText },
  { id: 'milestones', label: 'Tasks & Roadmap', icon: Target },
  { id: 'team', label: 'Squad', icon: Users },
  { id: 'messages', label: 'Chat', icon: MessageSquare }
];

// ✅ FETCH DATA
onMounted(async () => {
  try {
    loading.value = true;
    const [projectData, tasksData, commentsData] = await Promise.all([
      getProjectById(projectId),
      getProjectTasks(projectId),
      getProjectComments(projectId)
    ]);
    
    project.value = projectData;
    tasks.value = tasksData;
    
    // Map comments for ChatBox
    comments.value = (Array.isArray(commentsData) ? commentsData : []).map(c => ({
      id: c.comment_id,
      message: c.message,
      sender: c.sender?.name || 'Unknown',
      role: c.sender?.role || '',
      time: new Date(c.created_at).toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' }),
      isMe: c.sender && c.sender.name === authState.user.name
    }));
  } catch (err) {
    error.value = 'Failed to load project details. Please ensure you are assigned to this project.';
    console.error(err);
  } finally {
    loading.value = false;
  }
});

// ✅ SAFE PROJECT DATA
const safeProject = computed(() => ({
  name: project.value?.title || 'Unnamed Project',
  description: project.value?.description || 'No description provided.',
  status: project.value?.status || 'Todo',
  priority: project.value?.priority || 'Medium',
  deadline: project.value?.deadline,
  budget: project.value?.budget || 0,
  client: project.value?.client || { name: 'Direct Client' },
  manager: project.value?.manager || { name: 'Senior Manager' },
  team: project.value?.team || [],
  milestones: project.value?.milestones || []
}));

// ✅ MAP TASKS TO MILESTONELIST FORMAT
const mappedTasks = computed(() => {
  return (tasks.value || []).map(t => ({
    id: t.task_id,
    title: t.title,
    description: t.description || 'Deliverable task',
    status: t.status, // Todo, InProgress, Done
    dueDate: t.due_date ? new Date(t.due_date).toLocaleDateString() : 'TBD'
  }));
});

// ✅ MAP PROJECT MILESTONES TO MILESTONELIST FORMAT
const mappedMilestones = computed(() => {
  return (project.value?.milestones || []).map(m => ({
    id: m.milestone_id,
    title: m.title,
    description: m.description || 'Project objective',
    status: m.status, // upcoming, in-progress, completed
    dueDate: m.due_date ? new Date(m.due_date).toLocaleDateString() : 'TBD'
  }));
});

const projectProgress = computed(() => {
  const allMilestones = project.value?.milestones || [];
  const allTasks = tasks.value || [];
  
  if (allMilestones.length === 0 && allTasks.length === 0) {
    return project.value?.progress || 0;
  }
  
  const completedMilestones = allMilestones.filter(m => m.status === 'completed').length;
  const completedTasks = allTasks.filter(t => t.status === 'Done').length;
  
  const totalCount = allMilestones.length + allTasks.length;
  const completedCount = completedMilestones + completedTasks;
  
  return Math.round((completedCount / totalCount) * 100);
});

// ✅ HANDLERS
const handleStatusUpdate = async ({ id, status }) => {
  try {
    // Map back to DB status for tasks
    const dbStatus = status === 'done' ? 'Done' : status === 'inprogress' ? 'InProgress' : 'Todo';
    await updateTaskStatus(id, dbStatus);
    
    // Optimistic update
    const task = tasks.value.find(t => t.task_id === id);
    if (task) task.status = dbStatus;
  } catch (err) {
    console.error('Failed to update task status:', err);
  }
};

const handleMilestoneStatusUpdate = async ({ id, status }) => {
  try {
    // Map status for milestones (handles upcoming, in-progress, completed)
    // MilestoneList uses value as selected from dropdown
    await updateMilestoneStatus(id, status);
    
    // Optimistic update
    if (project.value && project.value.milestones) {
      const ms = project.value.milestones.find(m => m.milestone_id === id);
      if (ms) ms.status = status;
    }
  } catch (err) {
    console.error('Failed to update milestone status:', err);
  }
};

const onSendMessage = async (message) => {
  try {
    const res = await sendProjectComment(projectId, message);
    comments.value.push({
      id: res.comment_id || Date.now(),
      message: message,
      sender: authState.user.name,
      role: authState.user.role,
      time: new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' }),
      isMe: true
    });
  } catch (err) {
    console.error('Failed to send comment:', err);
  }
};

const downloadBrief = () => {
  if (!project.value?.file_path) return;
  const baseUrl = import.meta.env.VITE_API_BASE_URL.replace('/api', '');
  window.open(`${baseUrl}/uploads/${project.value.file_path}`, '_blank');
};
</script>

<template>
  <DashboardLayout>
    <div v-if="loading" class="flex flex-col items-center justify-center py-20 animate-pulse">
      <div class="h-16 w-16 border-4 border-[var(--accent-color)] border-t-transparent rounded-full animate-spin mb-4"></div>
      <p class="text-[var(--text-muted)] font-black uppercase tracking-widest text-xs">Decrypting Project Data...</p>
    </div>

    <div v-else-if="error" class="max-w-xl mx-auto py-20 text-center">
      <div class="h-20 w-20 bg-rose-500/10 text-rose-500 rounded-full flex items-center justify-center mx-auto mb-6">
        <Shield class="h-10 w-10" />
      </div>
      <h2 class="text-2xl font-black text-[var(--text-main)] mb-2 uppercase italic">Access Denied</h2>
      <p class="text-[var(--text-muted)] mb-8">{{ error }}</p>
      <router-link to="/employee/projects">
        <Button variant="outline" class="rounded-2xl px-8 uppercase font-black text-xs tracking-widest h-12">
          Back to Terminal
        </Button>
      </router-link>
    </div>

    <div v-else class="space-y-12 animate-in fade-in slide-in-from-bottom-4 duration-1000">
      <!-- Header Block -->
      <div class="flex flex-col lg:flex-row lg:items-center justify-between gap-8 pb-8 border-b-2 border-[var(--border-color)]">
        <div class="flex items-start gap-6">
          <router-link to="/employee/projects">
            <button class="h-14 w-14 rounded-2xl bg-[var(--bg-card)] border border-[var(--border-color)] flex items-center justify-center text-[var(--accent-color)] hover:scale-110 transition-all shadow-md group">
              <ArrowLeft class="h-6 w-6 group-hover:-translate-x-1 transition-transform stroke-[2.5]" />
            </button>
          </router-link>
          
          <div class="space-y-2">
            <div class="flex items-center gap-3">
              <span class="text-[10px] font-black text-[var(--accent-color)] uppercase tracking-[0.2em] px-2 py-0.5 bg-[var(--accent-color)]/10 rounded-md">Live Command</span>
              <span class="text-[10px] font-bold text-[var(--text-muted)] uppercase tracking-widest">ID: #{{ project.project_id }}</span>
            </div>
            <h1 class="text-4xl lg:text-5xl font-black text-[var(--text-main)] tracking-tight uppercase leading-none italic">
              {{ safeProject.name }}
            </h1>
          </div>
        </div>

        <div class="flex items-center gap-3">
          <Badge :class="[
            safeProject.status === 'InProgress' ? 'bg-[#5DEE92]/10 text-[#5DEE92] border-[#5DEE92]/20' : 'bg-amber-500/10 text-amber-500 border-amber-500/20',
            'px-6 py-2.5 font-black uppercase text-[11px] tracking-[0.2em] border border-solid rounded-2xl shadow-lg'
          ]">
            {{ safeProject.status }}
          </Badge>
          <Badge :class="[
            safeProject.priority === 'High' ? 'bg-rose-500/10 text-rose-500 border-rose-500/20' : 'bg-blue-500/10 text-blue-500 border-blue-500/20',
            'px-6 py-2.5 font-black uppercase text-[11px] tracking-[0.2em] border border-solid rounded-2xl shadow-lg'
          ]">
            {{ safeProject.priority }} PRIORITY
          </Badge>
        </div>
      </div>

      <div class="grid grid-cols-1 lg:grid-cols-12 gap-12">
        <!-- Sidebar: Performance & Control -->
        <aside class="lg:col-span-4 space-y-8 order-2 lg:order-1">
          <Card class="p-8 bg-[var(--bg-card)]/40 border-[var(--border-color)] border-solid rounded-[3rem] relative overflow-hidden group">
            <div class="absolute -right-12 -top-12 h-40 w-40 bg-[var(--accent-color)] opacity-5 blur-[60px] group-hover:opacity-10 transition-all duration-700"></div>
            
            <div class="space-y-10 relative">
              <!-- Progress Tracking -->
              <div class="space-y-4">
                <div class="flex items-center justify-between mb-4">
                  <h3 class="text-[10px] font-black text-[var(--text-main)] uppercase tracking-[0.2em] flex items-center gap-3 italic">
                    <Cpu class="h-4 w-4 text-[var(--accent-color)]" />
                    Sprint Momentum
                  </h3>
                  <span class="text-lg font-black text-[var(--accent-color)] italic">{{ projectProgress }}%</span>
                </div>
                <div class="h-3 w-full bg-[var(--bg-main)] rounded-full overflow-hidden border border-[var(--border-color)] p-0.5">
                  <div 
                    class="h-full bg-gradient-to-r from-[var(--accent-color)] to-[#5DEE92] rounded-full transition-all duration-1000"
                    :style="{ width: `${projectProgress}%` }"
                  ></div>
                </div>
              </div>

              <!-- Key Dates -->
              <div class="grid grid-cols-1 gap-4">
                <div class="p-6 bg-[var(--bg-main)]/50 rounded-3xl border border-[var(--border-color)] group-hover:bg-[var(--bg-main)] transition-all">
                  <span class="text-[9px] font-black text-[var(--text-muted)] uppercase tracking-[0.3em] mb-3 block">Deployment Date</span>
                  <div class="flex items-center gap-3">
                    <Calendar class="h-5 w-5 text-[var(--accent-color)]" />
                    <span class="text-sm font-black text-[var(--text-main)] italic">
                      {{ safeProject.deadline ? new Date(safeProject.deadline).toLocaleDateString(undefined, { day: 'numeric', month: 'short', year: 'numeric' }) : 'ASAP' }}
                    </span>
                  </div>
                </div>

                <div class="p-6 bg-[var(--bg-main)]/50 rounded-3xl border border-[var(--border-color)] group-hover:bg-[var(--bg-main)] transition-all">
                  <span class="text-[9px] font-black text-[var(--text-muted)] uppercase tracking-[0.3em] mb-3 block">Supervisor</span>
                  <div class="flex items-center gap-3">
                    <div class="h-8 w-8 rounded-xl bg-[var(--accent-color)]/10 flex items-center justify-center text-[var(--accent-color)] font-black text-xs">
                      {{ safeProject.manager.name.charAt(0) }}
                    </div>
                    <span class="text-sm font-black text-[var(--text-main)] italic truncate">
                      {{ safeProject.manager.name }}
                    </span>
                  </div>
                </div>
              </div>

              <!-- Project Assets -->
              <div v-if="project.file_path" class="pt-6 border-t border-[var(--border-color)]/40">
                <h4 class="text-[10px] font-black text-[var(--text-main)] uppercase tracking-[0.3em] mb-6 flex items-center gap-2">
                  <FileText class="h-4 w-4 text-[var(--accent-color)]" />
                  Source Files
                </h4>
                <div 
                  @click="downloadBrief" 
                  class="flex items-center justify-between p-4 bg-white/5 border border-[var(--border-color)] rounded-2xl hover:bg-white/10 transition-all cursor-pointer group/file"
                >
                  <div class="flex items-center gap-3">
                    <Download class="h-4 w-4 text-[var(--accent-color)]" />
                    <span class="text-[10px] font-black text-[var(--text-main)] uppercase tracking-wider">Project Brief</span>
                  </div>
                  <ChevronRight class="h-4 w-4 text-[var(--text-muted)] group-hover/file:translate-x-1 transition-transform" />
                </div>
              </div>
            </div>
          </Card>

          <!-- Security Notice -->
          <div class="p-6 bg-amber-500/5 border border-amber-500/20 rounded-[2rem] flex items-start gap-4">
            <Info class="h-5 w-5 text-amber-500 flex-shrink-0 mt-1" />
            <p class="text-[10px] font-bold text-amber-200/60 leading-relaxed uppercase tracking-widest">
              Please update your task statuses regularly for accurate sprint tracking. All communications are logged for compliance.
            </p>
          </div>
        </aside>

        <!-- Main Content: Tabs & Intel -->
        <main class="lg:col-span-8 space-y-10 order-1 lg:order-2">
          <!-- Navigation -->
          <div class="flex p-1.5 bg-[var(--bg-card)]/40 border border-[var(--border-color)]/80 rounded-[2.5rem] backdrop-blur-xl w-fit overflow-x-auto no-scrollbar">
            <button 
              v-for="tab in tabs" 
              :key="tab.id"
              @click="activeTab = tab.id"
              class="px-8 py-3.5 rounded-[1.8rem] text-[10px] font-black uppercase tracking-[0.2em] transition-all flex items-center gap-3 whitespace-nowrap"
              :class="[
                activeTab === tab.id 
                  ? 'bg-[var(--accent-color)] text-black shadow-lg shadow-[var(--accent-color)]/30 scale-105' 
                  : 'text-[var(--text-muted)] hover:text-[var(--text-main)] hover:bg-[var(--bg-main)]'
              ]"
            >
              <component :is="tab.icon" class="h-4 w-4" />
              {{ tab.label }}
            </button>
          </div>

          <!-- Tab Panels -->
          <div class="animate-in fade-in slide-in-from-right-4 duration-500">
            <!-- OVERVIEW -->
            <div v-if="activeTab === 'overview'" class="space-y-10">
              <Card class="p-10 bg-[var(--bg-card)]/20 border-[var(--border-color)]/40 rounded-[3rem] relative overflow-hidden">
                <h2 class="text-5xl font-black text-[var(--accent-color)] opacity-10 absolute -right-10 -top-10 rotate-12 select-none uppercase">Brief</h2>
                
                <div class="space-y-10 relative">
                  <div>
                    <h3 class="text-2xl font-black text-[var(--text-main)] uppercase italic flex items-center gap-4 mb-8">
                      <span class="h-10 w-2 bg-[var(--accent-color)] rounded-full"></span>
                      Core Objectives
                    </h3>
                    <p class="text-lg text-[var(--text-main)] font-medium leading-[1.8] opacity-90 ">
                      {{ safeProject.description }}
                    </p>
                  </div>

                  <!-- Strategic Intent -->
                  <div class="grid grid-cols-1 md:grid-cols-2 gap-10 pt-10 border-t border-[var(--border-color)]/40">

                    <div class="space-y-6">
                      <h4 class="text-xs font-black text-[var(--text-main)] uppercase tracking-[0.3em] flex items-center gap-3">
                        <Shield class="h-5 w-5 text-emerald-500" />
                        Compliance Protocol
                      </h4>
                      <div class="p-4 bg-[var(--bg-main)]/50 rounded-2xl border border-[var(--border-color)]">
                        <p class="text-[10px] font-bold text-[var(--text-muted)] leading-relaxed uppercase tracking-widest italic opacity-80">
                          All code and assets produced under this project are strictly intellectual property of the CreativeCloud ecosystem. Double-encryption active.
                        </p>
                      </div>
                    </div>
                  </div>
                </div>
              </Card>
            </div>

            <!-- MILESTONES (Tasks for Employees) -->
            <div v-if="activeTab === 'milestones'" class="space-y-10">
              

              <!-- Real Project Milestones first if they exist -->
              <div v-if="mappedMilestones.length > 0" class="space-y-6">
                <h3 class="text-xs font-black text-[var(--text-main)] uppercase tracking-[0.4em] flex items-center gap-4">
                  <Target class="h-5 w-5 text-[var(--accent-color)]" />
                  Project Roadmap
                </h3>
                <MilestoneList 
                  :milestones="mappedMilestones" 
                  :is-editable="true"
                  type="milestone"
                  @update-status="handleMilestoneStatusUpdate"
                />
              </div>

              
            </div>

            <!-- TEAM -->
            <div v-if="activeTab === 'team'" class="grid grid-cols-1 md:grid-cols-2 gap-8">
              <Card 
                v-for="member in safeProject.team" 
                :key="member.user_id"
                class="p-8 bg-[var(--bg-card)]/40 border border-[var(--border-color)] rounded-[3rem] hover:border-[var(--accent-color)]/30 transition-all group"
              >
                <div class="flex flex-col items-center text-center space-y-6">
                  <div class="h-28 w-28 rounded-[2.5rem] bg-[var(--bg-main)] border-2 border-[var(--border-color)] flex items-center justify-center font-black text-4xl text-[var(--accent-color)] group-hover:rotate-6 transition-all shadow-2xl relative">
                    <Avatar :name="member.name" class="h-full w-full rounded-[2.2rem] bg-gradient-to-br from-[var(--accent-color)]/10 to-transparent" />
                  </div>
                  <div class="space-y-1">
                    <h3 class="text-xl font-black text-[var(--text-main)] uppercase tracking-tight">{{ member.name }}</h3>
                    <p class="text-[10px] font-black text-[var(--accent-color)] uppercase tracking-[0.3em]">{{ member.role }}</p>
                  </div>
                </div>
              </Card>
            </div>

            <!-- CHAT -->
            <div v-if="activeTab === 'messages'" class="h-[600px]">
              <ChatBox 
                :channel-name="`SECURE-CHAN | ${safeProject.name}`" 
                :messages="comments" 
                @send="onSendMessage"
                class="h-full"
              />
            </div>
          </div>
        </main>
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