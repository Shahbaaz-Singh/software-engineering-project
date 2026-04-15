<script setup>
import { ref, onMounted } from 'vue';
import { useRoute, useRouter } from 'vue-router';
import { 
  ArrowLeft, 
  Sparkles, 
  Target, 
  Edit3, 
  UserPlus, 
  DollarSign, 
  Building2, 
  Calendar,
  CheckCircle2,
  MoreVertical,
  ChevronRight,
  Plus,
  Rocket,
  Trash2,
  X,
  Check
} from 'lucide-vue-next';
import DashboardLayout from '../../components/layout/DashboardLayout.vue';
import { Card, Badge, Button, Avatar } from '../../components/ui';
import { managerService } from '../../services/managerService';
import { authState } from '../../store/auth';

const route = useRoute();
const router = useRouter();
const projectId = route.params.id;

const projectData = ref(null);
const isLoading = ref(true);
const availableTeam = ref([]);
const isAssigningTeam = ref(false);
const isAddingMilestone = ref(false);
const newMilestone = ref({ title: '', description: '', status: 'upcoming', due_date: '' });

const fetchDetails = async () => {
  try {
    const data = await managerService.getProject(projectId);
    projectData.value = data;
    
    // Fetch available team members
    const [team, freelancers] = await Promise.all([
      managerService.getTeam(),
      managerService.getFreelancers()
    ]);
    availableTeam.value = [...team, ...freelancers];
  } catch (error) {
    console.error('Failed to load project details:', error);
  } finally {
    isLoading.value = false;
  }
};

onMounted(fetchDetails);

const approveRequest = async () => {
  try {
    const managerId = authState.user?.id;
    await managerService.updateProject(projectId, { 
      manager_id: managerId,
      status: 'InProgress' 
    });
    router.push(`/projects/${projectId}`);
  } catch (error) {
    console.error('Failed to approve request:', error);
  }
};

const handleAddMilestone = async () => {
  if (!newMilestone.value.title) return;
  try {
    await managerService.addMilestone(projectId, newMilestone.value);
    await fetchDetails();
    isAddingMilestone.value = false;
    newMilestone.value = { title: '', description: '', status: 'upcoming', due_date: '' };
  } catch (error) {
    console.error('Failed to add milestone:', error);
  }
};

const removeMilestone = async (id) => {
  if (!confirm('Delete this milestone?')) return;
  try {
    await managerService.deleteMilestone(id);
    await fetchDetails();
  } catch (error) {
    console.error('Failed to delete milestone:', error);
  }
};

const toggleTeamMember = async (userId) => {
  try {
    const isAssigned = projectData.value.team.some(m => m.user_id === userId);
    if (isAssigned) {
      await managerService.removeTeamMember(projectId, userId);
    } else {
      await managerService.addTeamMember(projectId, userId);
    }
    await fetchDetails();
  } catch (error) {
    console.error('Failed to toggle team member:', error);
  }
};

const goBack = () => {
  router.back();
};
</script>

<template>
  <DashboardLayout>
    <!-- Header -->
    <div class="flex flex-col gap-6" v-if="projectData">
      <div class="flex items-center justify-between">
        <div class="flex items-center gap-4">
          <button 
            @click="goBack" 
            class="p-2 rounded-xl bg-[var(--bg-card)] border border-[var(--border-color)] text-[var(--text-muted)] hover:text-[var(--accent-color)] hover:border-[var(--accent-color)]/30 transition-all group"
          >
            <ArrowLeft class="h-5 w-5 group-hover:-translate-x-1 transition-transform" />
          </button>
          <div>
            <div class="flex items-center gap-2 mb-1">
               <Badge variant="info" class="text-[9px] uppercase font-black tracking-widest">Request #{{ projectData.project_id }}</Badge>
               <span class="text-[var(--text-muted)] text-xs font-bold">{{ new Date(projectData.created_at).toLocaleDateString() }}</span>
            </div>
            <h1 class="text-3xl font-black text-[var(--text-main)] tracking-tighter">{{ projectData.title }}</h1>
          </div>
        </div>
        
        <div v-if="projectData.status === 'Todo'" class="flex items-center gap-3">
          <Button variant="danger" outline @click="() => router.push('/dashboard')">Reject Request</Button>
          <Button @click="approveRequest">Accept & Start Project</Button>
        </div>
      </div>

      <!-- Loading View -->
      <div v-if="isLoading" class="flex justify-center items-center py-20">
        <div class="animate-spin rounded-full h-12 w-12 border-b-2 border-[var(--accent-color)]"></div>
      </div>

      <div v-else class="grid grid-cols-1 xl:grid-cols-3 gap-8">
        <!-- Main Analysis Content -->
        <div class="xl:col-span-2 space-y-8">
          
          <!-- AI Summary Section -->
          <div class="relative group">
            <div class="absolute -inset-1 bg-gradient-to-r from-violet-500/20 via-[var(--accent-color)]/20 to-cyan-500/20 rounded-[2.5rem] blur-xl opacity-50 group-hover:opacity-100 transition duration-1000"></div>
            <Card class="relative border-none bg-white/[0.02] backdrop-blur-3xl overflow-hidden p-8">
              <div class="flex items-center gap-3 mb-6">
                <div class="p-3 bg-gradient-to-br from-violet-500 to-[var(--accent-color)] rounded-2xl text-white shadow-lg shadow-violet-500/20">
                  <Sparkles class="h-6 w-6" />
                </div>
                <div>
                  <h3 class="text-xl font-black text-[var(--text-main)] tracking-tight">AI <span class="text-transparent bg-clip-text bg-gradient-to-r from-violet-500 to-[var(--accent-color)]">Summary</span></h3>
                  <p class="text-[10px] uppercase font-black tracking-widest text-[var(--text-muted)]">Insights & Recommendations</p>
                </div>
              </div>
              <p class="text-[var(--text-main)]/90 leading-relaxed font-medium text-lg italic">
                "{{ projectData.ai_summary || 'Analyzing project requirements...' }}"
              </p>
            </Card>
          </div>

          <!-- Milestones Section -->
          <div class="space-y-6">
            <div class="flex items-center justify-between px-2">
              <div class="flex items-center gap-2">
                <Target class="h-6 w-6 text-[var(--accent-color)]" />
                <h3 class="text-2xl font-black text-[var(--text-main)] tracking-tight">Project <span class="text-[var(--accent-color)]">Milestones</span></h3>
              </div>
              <Button @click="isAddingMilestone = true" variant="outline" size="sm" class="flex items-center gap-2 border-2 text-[10px] font-black uppercase tracking-widest px-4">
                <Plus class="h-4 w-4" />
                Add Milestone
              </Button>
            </div>

            <!-- Add Milestone Form -->
            <Card v-if="isAddingMilestone" class="p-6 border-dashed border-2 border-[var(--accent-color)]/30">
              <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
                <div class="md:col-span-2">
                  <label class="text-xs font-black uppercase text-[var(--text-muted)]">Title</label>
                  <input v-model="newMilestone.title" type="text" class="w-full bg-[var(--bg-main)] border border-[var(--border-color)] rounded-xl p-3 text-[var(--text-main)] mt-1" placeholder="e.g. Design Proposal">
                </div>
                <div class="md:col-span-2">
                  <label class="text-xs font-black uppercase text-[var(--text-muted)]">Description</label>
                  <textarea v-model="newMilestone.description" class="w-full bg-[var(--bg-main)] border border-[var(--border-color)] rounded-xl p-3 text-[var(--text-main)] mt-1" rows="2"></textarea>
                </div>
                <div>
                  <label class="text-xs font-black uppercase text-[var(--text-muted)]">Due Date</label>
                  <input v-model="newMilestone.due_date" type="date" class="w-full bg-[var(--bg-main)] border border-[var(--border-color)] rounded-xl p-3 text-[var(--text-main)] mt-1">
                </div>
                <div class="flex items-end gap-2">
                  <Button @click="handleAddMilestone" class="flex-1">Save</Button>
                  <Button variant="outline" @click="isAddingMilestone = false">Cancel</Button>
                </div>
              </div>
            </Card>

            <div class="space-y-4">
              <div 
                v-for="(milestone, index) in projectData.milestones" 
                :key="milestone.milestone_id"
                class="group relative"
              >
                <Card class="relative p-6 border-[var(--border-color)] hover:border-[var(--accent-color)]/30 transition-all duration-300">
                  <div class="flex items-start justify-between gap-4">
                    <div class="flex gap-5">
                      <div class="h-10 w-10 rounded-2xl bg-[var(--bg-main)] border border-[var(--border-color)] flex items-center justify-center font-black text-[var(--accent-color)] shadow-inner">
                        {{ index + 1 }}
                      </div>
                      <div class="flex-1">
                        <h4 class="text-lg font-black text-[var(--text-main)] mb-1 tracking-tight">{{ milestone.title }}</h4>
                        <p class="text-sm text-[var(--text-muted)] font-medium leading-relaxed max-w-xl">{{ milestone.description }}</p>
                        <div class="flex items-center gap-3 mt-3">
                          <Badge :variant="milestone.status === 'completed' ? 'success' : 'warning'" class="uppercase text-[8px] font-black">{{ milestone.status }}</Badge>
                          <span class="text-[10px] text-[var(--text-muted)] font-bold">Due: {{ milestone.due_date || 'N/A' }}</span>
                        </div>
                      </div>
                    </div>
                    <button @click="removeMilestone(milestone.milestone_id)" class="p-2 rounded-xl text-[var(--text-muted)] hover:text-rose-500 hover:bg-rose-500/5 transition-all">
                      <Trash2 class="h-4 w-4" />
                    </button>
                  </div>
                </Card>
              </div>
              <div v-if="projectData.milestones.length === 0" class="text-center py-10 opacity-50">
                <Target class="h-12 w-12 mx-auto mb-2 opacity-20" />
                <p class="font-bold text-[var(--text-muted)] uppercase tracking-widest text-[10px]">No milestones defined yet</p>
              </div>
            </div>
          </div>

          <!-- Raw Request Section -->
          <div class="space-y-4">
            <h3 class="text-lg font-black text-[var(--text-main)] tracking-widest uppercase px-2 opacity-50">Detailed Brief</h3>
            <Card class="bg-[var(--bg-main)]/50 border-dashed border-2 border-[var(--border-color)] p-8">
              <p class="text-[var(--text-main)]/80 font-medium leading-loose">
                {{ projectData.description || 'No detailed brief provided by the client.' }}
              </p>
            </Card>
          </div>
        </div>

        <!-- Sidebar Details -->
        <div class="space-y-8">
          <!-- Client & Quick Stats -->
          <Card class="p-6 space-y-8 border-2 border-[var(--accent-color)]/10">
            <div class="space-y-6">
              <div class="flex items-center gap-4">
                <Avatar :name="projectData.client.name" size="lg" />
                <div>
                  <h4 class="text-xl font-black text-[var(--text-main)] tracking-tight">{{ projectData.client.name }}</h4>
                  <p class="text-xs font-bold text-[var(--accent-color)] uppercase tracking-wider">{{ projectData.client.email }}</p>
                </div>
              </div>

              <div class="grid grid-cols-1 gap-4">
                <div class="bg-[var(--bg-main)] p-4 rounded-3xl border border-[var(--border-color)]">
                  <div class="flex items-center gap-2 text-[var(--text-muted)] mb-1">
                    <DollarSign class="h-3 w-3" />
                    <span class="text-[9px] font-black uppercase tracking-widest">Est. Budget</span>
                  </div>
                  <p class="text-xl font-black text-[var(--text-main)] tracking-tighter">₹{{ Number(projectData.budget).toLocaleString() }}</p>
                </div>
                <div class="bg-[var(--bg-main)] p-4 rounded-3xl border border-[var(--border-color)]">
                  <div class="flex items-center gap-2 text-[var(--text-muted)] mb-1">
                    <Target class="h-3 w-3" />
                    <span class="text-[9px] font-black uppercase tracking-widest">Priority Level</span>
                  </div>
                  <Badge variant="danger" class="font-black px-3 py-1 text-[10px] tracking-widest">{{ projectData.priority }}</Badge>
                </div>
              </div>
            </div>

            <!-- Squad Selection -->
            <div class="pt-8 space-y-4 border-t border-[var(--border-color)]">
              <div class="flex items-center justify-between mb-2">
                <h5 class="text-[10px] font-black uppercase tracking-widest text-[var(--text-muted)]">Active Squad</h5>
                <span class="text-[var(--accent-color)] font-black text-[10px]">{{ projectData.team.length }} Assigned</span>
              </div>
              
              <div class="space-y-2 max-h-60 overflow-y-auto pr-2 custom-scrollbar">
                <div v-for="member in projectData.team" :key="member.user_id" class="flex items-center justify-between p-3 rounded-2xl bg-[var(--bg-main)] border border-[var(--border-color)]">
                   <div class="flex items-center gap-3">
                     <Avatar :name="member.name" size="xs" />
                     <span class="text-xs font-bold text-[var(--text-main)]">{{ member.name }}</span>
                   </div>
                   <button @click="toggleTeamMember(member.user_id)" class="text-rose-500 hover:bg-rose-500/10 p-1.5 rounded-lg transition-colors">
                     <Trash2 class="h-4 w-4" />
                   </button>
                </div>
              </div>

              <Button @click="isAssigningTeam = !isAssigningTeam" variant="outline" class="w-full border-2 border-dashed h-12 text-[10px]">
                {{ isAssigningTeam ? 'Close Member List' : '+ Assign Team Members' }}
              </Button>

              <div v-if="isAssigningTeam" class="space-y-2 mt-4">
                <div 
                  v-for="user in availableTeam.filter(u => !projectData.team.some(m => m.user_id === u.user_id))" 
                  :key="user.user_id"
                  @click="toggleTeamMember(user.user_id)"
                  class="flex items-center gap-3 p-3 rounded-2xl border border-transparent hover:border-[var(--accent-color)]/30 hover:bg-[var(--accent-color)]/5 cursor-pointer transition-all"
                >
                  <Avatar :name="user.name" size="xs" />
                  <div class="flex-1">
                    <p class="text-xs font-bold text-[var(--text-main)]">{{ user.name }}</p>
                    <p class="text-[8px] uppercase font-black text-[var(--text-muted)]">{{ user.role }}</p>
                  </div>
                  <Plus class="h-4 w-4 text-[var(--accent-color)]" />
                </div>
              </div>
            </div>
          </Card>
        </div>
      </div>
    </div>
  </DashboardLayout>
</template>

<style scoped>
.custom-scrollbar::-webkit-scrollbar {
  width: 4px;
}
.custom-scrollbar::-webkit-scrollbar-track {
  background: transparent;
}
.custom-scrollbar::-webkit-scrollbar-thumb {
  background: var(--border-color);
  border-radius: 10px;
}
</style>
>

<style scoped>
/* Page Animations */
.request-content-enter-active {
  transition: all 0.6s cubic-bezier(0.22, 1, 0.36, 1);
}
.request-content-enter-from {
  opacity: 0;
  transform: translateY(20px);
}
</style>
