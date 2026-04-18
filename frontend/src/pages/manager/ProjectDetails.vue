<script setup>
import { ref, onMounted, computed } from 'vue';
import { useRoute, useRouter } from 'vue-router';
import { 
  ArrowLeft, 
  Users, 
  Calendar, 
  CheckCircle2, 
  Clock, 
  MoreHorizontal,
  Flame,
  Target,
  Trophy,
  Activity,
  ChevronRight,
  MessageSquare,
  Plus,
  Edit2,
  X,
  Save,
  Trash
} from 'lucide-vue-next';
import DashboardLayout from '../../components/layout/DashboardLayout.vue';
import { Card, Badge, Button, Avatar } from '../../components/ui';
import { managerService } from '../../services/managerService';

const route = useRoute();
const router = useRouter();
const projectId = route.params.id;

// State
const project = ref(null);
const isLoading = ref(true);
const isEditModalOpen = ref(false);
const editingMilestone = ref(null);
const isSaving = ref(false);

const fetchProject = async () => {
  try {
    const data = await managerService.getProject(projectId);
    project.value = data;
  } catch (error) {
    console.error('Failed to fetch project:', error);
  } finally {
    isLoading.value = false;
  }
};

onMounted(fetchProject);

const openEditMilestone = (milestone) => {
  editingMilestone.value = { ...milestone };
  isEditModalOpen.value = true;
};

const handleUpdateMilestone = async () => {
  if (!editingMilestone.value || isSaving.value) return;
  
  isSaving.value = true;
  try {
    await managerService.updateMilestone(editingMilestone.value.milestone_id, {
      title: editingMilestone.value.title,
      description: editingMilestone.value.description,
      status: editingMilestone.value.status,
      due_date: editingMilestone.value.due_date
    });
    await fetchProject();
    isEditModalOpen.value = false;
  } catch (error) {
    console.error('Failed to update milestone:', error);
    alert('Failed to update milestone');
  } finally {
    isSaving.value = false;
  }
};

const handleDeleteMilestone = async (id) => {
  if (!confirm('Are you sure you want to delete this milestone?')) return;
  try {
    await managerService.deleteMilestone(id);
    await fetchProject();
    if (editingMilestone.value?.milestone_id === id) {
      isEditModalOpen.value = false;
    }
  } catch (error) {
    console.error('Failed to delete milestone:', error);
  }
};

// Computed progress from real milestones
const progressPercentage = computed(() => {
  if (!project.value || !project.value.milestones || project.value.milestones.length === 0) return 0;
  const completed = project.value.milestones.filter(m => m.status === 'completed' || m.status === 'Completed').length;
  return Math.round((completed / project.value.milestones.length) * 100);
});

const handleCompleteProject = async () => {
  if (!confirm('Are you sure you want to mark this project as completed? This will also mark all milestones and tasks as done.')) return;
  isSaving.value = true;
  try {
    await managerService.updateProject(projectId, { status: 'Completed' });
    await fetchProject();
  } catch (error) {
    console.error('Failed to complete project:', error);
    alert('Failed to complete project');
  } finally {
    isSaving.value = false;
  }
};

const goBack = () => {
  router.back();
};
</script>

<template>
  <DashboardLayout>
    <div v-if="isLoading" class="flex justify-center items-center py-20">
      <div class="animate-spin rounded-full h-12 w-12 border-b-2 border-[var(--accent-color)]"></div>
    </div>

    <!-- Header -->
    <div v-else-if="project" class="flex flex-col gap-8">
      <div class="flex flex-col lg:flex-row lg:items-center justify-between gap-6">
        <div class="flex items-center gap-4">
          <button 
            @click="goBack" 
            class="p-2 rounded-xl bg-[var(--bg-card)] border border-[var(--border-color)] text-[var(--text-muted)] hover:text-[var(--accent-color)] hover:border-[var(--accent-color)]/30 transition-all group"
          >
            <ArrowLeft class="h-5 w-5 group-hover:-translate-x-1 transition-transform" />
          </button>
          <div>
            <div class="flex items-center gap-2 mb-1">
               <Badge variant="info" class="text-[9px] uppercase font-black tracking-widest flex items-center gap-1">
                 <span class="h-1.5 w-1.5 rounded-full bg-current animate-pulse"></span>
                 {{ project.status }}
               </Badge>
               <span class="text-[var(--text-muted)] text-[10px] font-black uppercase tracking-widest">Project #{{ project.project_id }}</span>
            </div>
            <h1 class="text-3xl font-black text-[var(--text-main)] tracking-tighter">{{ project.title }}</h1>
          </div>
        </div>

        <div class="flex items-center gap-3">
          <Button 
            v-if="project.status !== 'Completed'"
            variant="outline" 
            @click="handleCompleteProject"
            class="border-2 border-emerald-500/30 text-emerald-500 hover:bg-emerald-500 hover:text-white transition-all text-[10px] font-black uppercase tracking-widest px-6 h-12"
          >
            <CheckCircle2 class="h-4 w-4 mr-2" />
            Complete Project
          </Button>
          <Button variant="outline" @click="() => router.push(`/requests/${project.project_id}`)" class="border-2 text-[10px] font-black uppercase tracking-widest px-6 h-12">
            Edit Project
          </Button>
          <Button @click="() => router.push(`/requests/${project.project_id}`)" class="bg-[var(--accent-color)] hover:shadow-2xl hover:shadow-[var(--accent-color)]/30 transition-all font-black uppercase tracking-widest text-[10px] px-8 h-12">
             Manage Team
          </Button>
        </div>
      </div>

      <!-- Quick Stats / Progress Bar -->
      <Card class="p-8 relative overflow-hidden group">
        <div class="grid grid-cols-1 md:grid-cols-3 gap-8 relative z-10">
          <div class="space-y-4">
             <div class="flex items-center justify-between text-xs font-black uppercase tracking-widest text-[var(--text-muted)]">
                <span>Milestone Progress</span>
                <span class="text-[var(--accent-color)]">{{ progressPercentage }}%</span>
             </div>
             <div class="h-4 w-full bg-[var(--bg-main)] rounded-full overflow-hidden p-1 border border-[var(--border-color)]">
                <div 
                  class="h-full bg-gradient-to-r from-[var(--accent-color)] to-emerald-300 rounded-full transition-all duration-1000 relative overflow-hidden"
                  :style="{ width: `${progressPercentage}%` }"
                >
                   <div class="absolute inset-0 bg-white/20 -translate-x-full group-hover:translate-x-full transition-transform duration-1000"></div>
                </div>
             </div>
          </div>
          
          <div class="flex items-center gap-4 bg-[var(--bg-main)]/50 p-4 rounded-3xl border border-[var(--border-color)]">
             <div class="h-12 w-12 rounded-2xl bg-orange-500/10 flex items-center justify-center text-orange-500">
                <Clock class="h-6 w-6" />
             </div>
             <div>
                <p class="text-[9px] font-black uppercase tracking-widest text-[var(--text-muted)]">Deadline</p>
                <p class="text-lg font-black text-[var(--text-main)] tracking-tight">{{ project.deadline || 'No date set' }}</p>
             </div>
          </div>

          <div class="flex items-center gap-4 bg-[var(--bg-main)]/50 p-4 rounded-3xl border border-[var(--border-color)]">
             <div class="h-12 w-12 rounded-2xl bg-emerald-500/10 flex items-center justify-center text-emerald-500">
                <Activity class="h-6 w-6" />
             </div>
             <div>
                <p class="text-[9px] font-black uppercase tracking-widest text-[var(--text-muted)]">Financials</p>
                <p class="text-lg font-black text-[var(--text-main)] tracking-tight">₹{{ Number(project.budget).toLocaleString() }}</p>
             </div>
          </div>
        </div>
        <!-- Abstract background pattern -->
        <div class="absolute right-0 top-0 h-full w-1/3 bg-gradient-to-l from-[var(--accent-color)]/5 to-transparent skew-x-12 opacity-50"></div>
      </Card>

      <div class="grid grid-cols-1 xl:grid-cols-3 gap-10">
        <!-- Main Content -->
        <div class="xl:col-span-2 space-y-10">
          
          <!-- Milestone Roadmap -->
          <div class="space-y-6">
            <div class="flex items-center gap-2 px-2">
               <Target class="h-6 w-6 text-[var(--accent-color)]" />
               <h3 class="text-2xl font-black text-[var(--text-main)] tracking-tight">Project <span class="text-[var(--accent-color)]">Roadmap</span></h3>
            </div>
            
            <div class="space-y-4">
              <div 
                v-for="(step, index) in project.milestones" 
                :key="index"
                class="relative flex gap-6 group"
              >
                <!-- Timeline connector -->
                <div class="absolute left-6 top-10 bottom-0 w-1 bg-gradient-to-b from-[var(--border-color)] to-transparent -translate-x-1/2 group-last:hidden"></div>
                
                <div class="relative z-10 flex-shrink-0 h-12 w-12 rounded-2xl flex items-center justify-center border-4 border-[var(--bg-main)] transition-all duration-500"
                  :class="[
                    step.status === 'completed' ? 'bg-[var(--accent-color)] text-white shadow-lg shadow-[var(--accent-color)]/20' : 
                    step.status === 'in-progress' ? 'bg-orange-500 text-white shadow-lg shadow-orange-500/20 animate-pulse' :
                    'bg-[var(--bg-card)] text-[var(--text-muted)] border-[var(--border-color)]'
                  ]"
                >
                  <CheckCircle2 v-if="step.status === 'completed'" class="h-5 w-5" />
                  <Flame v-else-if="step.status === 'in-progress'" class="h-5 w-5" />
                  <span v-else class="text-xs font-black">{{ index + 1 }}</span>
                </div>

                <Card class="flex-1 p-5 border-[var(--border-color)] hover:border-[var(--accent-color)]/30 transition-all duration-300 group-hover:translate-x-2">
                  <div class="flex items-center justify-between">
                    <div class="flex-1">
                      <div class="flex items-center gap-2">
                        <h4 class="font-black text-[var(--text-main)] tracking-tight">{{ step.title }}</h4>
                        <button 
                          @click="openEditMilestone(step)"
                          class="p-1.5 rounded-lg hover:bg-[var(--bg-main)] text-[var(--text-muted)] hover:text-[var(--accent-color)] opacity-0 group-hover:opacity-100 transition-all"
                        >
                          <Edit2 class="h-3 w-3" />
                        </button>
                      </div>
                      <p class="text-[10px] font-bold text-[var(--text-muted)] uppercase tracking-widest mt-1">{{ step.due_date || 'N/A' }}</p>
                    </div>
                    <Badge 
                      :variant="step.status === 'completed' || step.status === 'Completed' ? 'success' : (step.status === 'in-progress' || step.status === 'InProgress' ? 'warning' : 'default')"
                      class="uppercase text-[9px] font-black tracking-widest px-3"
                    >
                      {{ step.status }}
                    </Badge>
                  </div>
                </Card>
              </div>
              <div v-if="project.milestones.length === 0" class="text-center py-10 opacity-50 bg-[var(--bg-main)]/30 rounded-3xl border-2 border-dashed border-[var(--border-color)]">
                 <p class="text-[10px] font-black uppercase tracking-widest text-[var(--text-muted)]">No active roadmap available</p>
              </div>
            </div>
          </div>

          <!-- Description Section (from main — more reliable than mock activity) -->
          <div class="space-y-4">
             <div class="flex items-center gap-2 px-2">
                <Activity class="h-6 w-6 text-violet-500" />
                <h3 class="text-2xl font-black text-[var(--text-main)] tracking-tight">Project <span class="text-violet-500">Description</span></h3>
             </div>
             <Card class="p-8 prose prose-invert font-medium text-[var(--text-main)]/80 leading-loose">
                {{ project.description || 'No detailed description provided.' }}
             </Card>
          </div>
        </div>

        <!-- Sidebar / Squad -->
        <div class="space-y-10">
          <!-- Project Squad -->
          <div class="space-y-6">
             <div class="flex items-center justify-between px-2">
                <h3 class="text-xl font-black text-[var(--text-main)] tracking-tight flex items-center gap-2">
                   <Users class="h-5 w-5 text-[var(--accent-color)]" />
                   The <span class="text-[var(--accent-color)]">Squad</span>
                </h3>
                <span class="text-[10px] font-black text-[var(--text-muted)] uppercase tracking-widest">{{ project.team.length }} Members</span>
             </div>

             <div class="space-y-3">
                <Card 
                  v-for="member in project.team" 
                  :key="member.user_id"
                  class="p-4 hover:shadow-xl hover:shadow-black/5 transition-all duration-300 border-[var(--border-color)] hover:border-[var(--accent-color)]/20 group"
                >
                   <div class="flex items-center gap-4">
                      <Avatar :name="member.name" size="md" class="group-hover:rotate-6 transition-transform" />
                      <div class="flex-1">
                         <p class="font-black text-[var(--text-main)] tracking-tight group-hover:text-[var(--accent-color)] transition-colors">{{ member.name }}</p>
                         <p class="text-[10px] font-bold text-[var(--text-muted)] uppercase tracking-widest">{{ member.role }}</p>
                      </div>
                      <div class="opacity-0 group-hover:opacity-100 transition-opacity">
                         <div class="h-8 w-8 rounded-full bg-[var(--bg-main)] flex items-center justify-center text-[var(--text-muted)] hover:text-[var(--accent-color)] cursor-pointer">
                            <ChevronRight class="h-4 w-4" />
                         </div>
                      </div>
                   </div>
                </Card>
             </div>
             
             <Button @click="() => router.push(`/requests/${project.project_id}`)" class="w-full h-14 bg-[var(--bg-main)] hover:bg-[var(--accent-color)] border-2 border-[var(--border-color)] text-[var(--text-main)] hover:text-white hover:border-transparent transition-all duration-500 rounded-[2rem] font-black uppercase text-[10px] tracking-widest">
                Manage Squad
             </Button>
          </div>

          <!-- Project Stats Card -->
          <Card class="p-8 bg-gradient-to-br from-indigo-600 to-violet-700 text-white border-none shadow-2xl shadow-indigo-500/20">
             <div class="flex items-center justify-between mb-8">
                <Trophy class="h-8 w-8 opacity-50" />
                <Badge variant="default" class="bg-white/20 text-white border-none font-black text-[9px] uppercase tracking-widest">
                  {{ project.milestones.filter(m => m.status === 'completed').length }} / {{ project.milestones.length }} Done
                </Badge>
             </div>
             <h4 class="text-2xl font-black tracking-tighter mb-2">Project Vitality</h4>
             <p class="text-white/70 text-sm font-medium leading-relaxed mb-6">Tracking overall milestone completion and project health.</p>
             <div class="space-y-2">
                <div class="flex justify-between text-[10px] font-black uppercase tracking-widest opacity-60">
                   <span>Overall Progress</span>
                   <span>{{ progressPercentage }}%</span>
                </div>
                <div class="h-2 w-full bg-white/10 rounded-full overflow-hidden">
                   <div 
                     class="h-full bg-white rounded-full shadow-[0_0_15px_rgba(255,255,255,0.5)] transition-all duration-1000"
                     :style="{ width: `${progressPercentage}%` }"
                   ></div>
                </div>
             </div>
          </Card>
        </div>
      </div>
    </div>

    <!-- Edit Milestone Modal -->
    <div v-if="isEditModalOpen" class="fixed inset-0 z-[100] flex items-center justify-center p-6">
      <div class="absolute inset-0 bg-slate-900/60 backdrop-blur-sm" @click="isEditModalOpen = false"></div>
      <Card class="relative w-full max-w-lg bg-[var(--bg-card)] border-[var(--border-color)] overflow-hidden shadow-2xl rounded-[2.5rem] animate-in slide-in-from-bottom-4 duration-300">
        <div class="p-8 space-y-8">
          <div class="flex items-center justify-between">
            <h3 class="text-xl font-black text-[var(--text-main)] tracking-tight">Edit <span class="text-[var(--accent-color)]">Milestone</span></h3>
            <button @click="isEditModalOpen = false" class="p-2 rounded-xl bg-[var(--bg-main)] text-[var(--text-muted)] hover:text-rose-500 transition-all">
              <X class="h-5 w-5" />
            </button>
          </div>

          <div class="space-y-6">
            <div class="space-y-2">
              <label class="text-[10px] font-black text-[var(--text-muted)] uppercase tracking-widest pl-1">Milestone Title</label>
              <input 
                v-model="editingMilestone.title" 
                class="w-full bg-[var(--bg-main)] border border-[var(--border-color)] rounded-2xl px-5 py-4 text-sm focus:ring-4 focus:ring-[var(--accent-color)]/10 focus:border-[var(--accent-color)] outline-none transition-all font-bold"
                placeholder="Enter milestone title..."
              />
            </div>

            <div class="grid grid-cols-2 gap-4">
              <div class="space-y-2">
                <label class="text-[10px] font-black text-[var(--text-muted)] uppercase tracking-widest pl-1">Status</label>
                <select 
                  v-model="editingMilestone.status"
                  class="w-full bg-[var(--bg-main)] border border-[var(--border-color)] rounded-2xl px-5 py-4 text-sm focus:ring-4 focus:ring-[var(--accent-color)]/10 focus:border-[var(--accent-color)] outline-none transition-all font-bold cursor-pointer"
                >
                  <option value="upcoming">Upcoming</option>
                  <option value="in-progress">Ongoing</option>
                  <option value="completed">Done</option>
                </select>
              </div>
              <div class="space-y-2">
                <label class="text-[10px] font-black text-[var(--text-muted)] uppercase tracking-widest pl-1">Due Date</label>
                <input 
                  v-model="editingMilestone.due_date" 
                  type="date"
                  class="w-full bg-[var(--bg-main)] border border-[var(--border-color)] rounded-2xl px-5 py-4 text-sm focus:ring-4 focus:ring-[var(--accent-color)]/10 focus:border-[var(--accent-color)] outline-none transition-all font-bold"
                />
              </div>
            </div>

            <div class="space-y-2">
              <label class="text-[10px] font-black text-[var(--text-muted)] uppercase tracking-widest pl-1">Requirement Details</label>
              <textarea 
                v-model="editingMilestone.description" 
                rows="4"
                class="w-full bg-[var(--bg-main)] border border-[var(--border-color)] rounded-2xl px-5 py-4 text-sm focus:ring-4 focus:ring-[var(--accent-color)]/10 focus:border-[var(--accent-color)] outline-none transition-all font-bold resize-none"
                placeholder="What needs to be achieved?"
              ></textarea>
            </div>
          </div>

          <div class="flex items-center gap-4 pt-4">
            <Button 
              @click="handleUpdateMilestone" 
              :disabled="isSaving"
              class="flex-1 bg-[var(--accent-color)] hover:shadow-xl hover:shadow-[var(--accent-color)]/30 h-14 rounded-2xl font-black uppercase tracking-widest text-[10px]"
            >
              <Save class="h-4 w-4 mr-2" />
              {{ isSaving ? 'Saving...' : 'Update Milestone' }}
            </Button>
            <button 
              @click="handleDeleteMilestone(editingMilestone.milestone_id)"
              class="h-14 w-14 rounded-2xl bg-rose-500/10 text-rose-500 hover:bg-rose-500 hover:text-white transition-all flex items-center justify-center border border-rose-500/20"
            >
              <Trash class="h-5 w-5" />
            </button>
          </div>
        </div>
      </Card>
    </div>
  </DashboardLayout>
</template>

<style scoped>
.animate-in {
  animation: fadeIn 0.4s ease-out forwards;
}
@keyframes fadeIn {
  from { opacity: 0; transform: translateY(10px); }
  to { opacity: 1; transform: translateY(0); }
}
</style>