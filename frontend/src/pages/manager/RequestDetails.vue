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
  Rocket
} from 'lucide-vue-next';
import DashboardLayout from '../../components/layout/DashboardLayout.vue';
import { Card, Badge, Button, Avatar } from '../../components/ui';
import { managerService } from '../../services/managerService';
import { authState } from '../../store/auth';

const route = useRoute();
const router = useRouter();
const projectId = route.params.id;

const request = ref(null);
const isLoading = ref(true);

const fetchRequestDetails = async () => {
  try {
    const data = await managerService.getProject(projectId);
    request.value = {
      id: data.project_id,
      project: data.title,
      client: data.client?.name || 'Unknown',
      requester: data.client?.name || 'Unknown',
      budget: data.budget ? new Intl.NumberFormat('en-IN', { style: 'currency', currency: 'INR', maximumFractionDigits: 0 }).format(data.budget) : 'N/A',
      date: new Date(data.created_at).toLocaleDateString(),
      priority: data.priority,
      status: data.status,
      company: {
        name: data.client?.name || 'Unknown',
        industry: 'Client', // Might need more fields in model
        website: 'N/A',
        description: data.client?.email || ''
      },
      aiSummary: data.ai_summary || "No AI summary available.",
      milestones: [
        { title: 'Project Initiation', description: 'Initial setup and requirements gathering.', status: 'upcoming' },
        { title: 'Core Development', description: 'Execution of main project tasks.', status: 'upcoming' }
      ],
      rawRequest: data.description || "No detailed description provided."
    };
  } catch (error) {
    console.error('Failed to load request details:', error);
  } finally {
    isLoading.value = false;
  }
};

onMounted(fetchRequestDetails);

const approveRequest = async () => {
  try {
    // Note: authState.user.id vs authState.user.user_id check
    const managerId = authState.user.user_id || authState.user.id;
    await managerService.updateProject(projectId, { 
      manager_id: managerId,
      status: 'InProgress' 
    });
    router.push('/projects');
  } catch (error) {
    console.error('Failed to approve request:', error);
  }
};

const editMilestone = (index) => {
  console.log('Edit milestone:', index);
};

const assignTeam = () => {
  approveRequest(); // For now, approving assigns current manager
};

const goBack = () => {
  router.back();
};
</script>

<template>
  <DashboardLayout>
    <!-- Header -->
    <div class="flex flex-col gap-6">
      <div class="flex items-center gap-4">
        <button 
          @click="goBack" 
          class="p-2 rounded-xl bg-[var(--bg-card)] border border-[var(--border-color)] text-[var(--text-muted)] hover:text-[var(--accent-color)] hover:border-[var(--accent-color)]/30 transition-all group"
        >
          <ArrowLeft class="h-5 w-5 group-hover:-translate-x-1 transition-transform" />
        </button>
        <div>
          <div class="flex items-center gap-2 mb-1">
             <Badge variant="info" class="text-[9px] uppercase font-black tracking-widest">Request #{{ requestId }}</Badge>
             <span class="text-[var(--text-muted)] text-xs font-bold">{{ request.date }}</span>
          </div>
          <h1 class="text-3xl font-black text-[var(--text-main)] tracking-tighter">{{ request.project }}</h1>
        </div>
      </div>

      <!-- Loading View -->
      <div v-if="isLoading" class="flex justify-center items-center py-20">
        <div class="animate-spin rounded-full h-12 w-12 border-b-2 border-[var(--accent-color)]"></div>
      </div>

      <div v-else-if="request" class="grid grid-cols-1 xl:grid-cols-3 gap-8">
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
                "{{ request.aiSummary }}"
              </p>
              
              <!-- Decorative background element -->
              <div class="absolute -right-10 -bottom-10 h-40 w-40 bg-violet-500/10 rounded-full blur-3xl"></div>
            </Card>
          </div>

          <!-- Milestones Section -->
          <div class="space-y-6">
            <div class="flex items-center justify-between px-2">
              <div class="flex items-center gap-2">
                <Target class="h-6 w-6 text-[var(--accent-color)]" />
                <h3 class="text-2xl font-black text-[var(--text-main)] tracking-tight">Project <span class="text-[var(--accent-color)]">Milestones</span></h3>
              </div>
              <Button @click="editMilestone" variant="outline" size="sm" class="flex items-center gap-2 border-2 text-[10px] font-black uppercase tracking-widest px-4">
                <Plus class="h-4 w-4" />
                Add Milestone
              </Button>
            </div>

            <div class="space-y-4">
              <div 
                v-for="(milestone, index) in request.milestones" 
                :key="index"
                class="group relative"
              >
                <div class="absolute -inset-0.5 bg-gradient-to-r from-[var(--accent-color)]/20 to-transparent rounded-[1.5rem] opacity-0 group-hover:opacity-100 transition duration-300"></div>
                <Card class="relative p-6 border-[var(--border-color)] hover:border-[var(--accent-color)]/30 transition-all duration-300 group-hover:translate-x-2">
                  <div class="flex items-start justify-between gap-4">
                    <div class="flex gap-5">
                      <div class="mt-1 flex flex-col items-center gap-2">
                        <div class="h-10 w-10 rounded-2xl bg-[var(--bg-main)] border border-[var(--border-color)] flex items-center justify-center font-black text-[var(--accent-color)] shadow-inner">
                          {{ index + 1 }}
                        </div>
                        <div v-if="index !== request.milestones.length - 1" class="w-0.5 h-12 bg-gradient-to-b from-[var(--accent-color)]/50 to-transparent"></div>
                      </div>
                      <div class="flex-1">
                        <h4 class="text-lg font-black text-[var(--text-main)] mb-1 group-hover:text-[var(--accent-color)] transition-colors tracking-tight">{{ milestone.title }}</h4>
                        <p class="text-sm text-[var(--text-muted)] font-medium leading-relaxed max-w-xl">{{ milestone.description }}</p>
                      </div>
                    </div>
                    <div class="flex items-center gap-2">
                      <button @click="editMilestone(index)" class="p-2 rounded-xl text-[var(--text-muted)] hover:text-[var(--accent-color)] hover:bg-[var(--accent-color)]/5 transition-all">
                        <Edit3 class="h-4 w-4" />
                      </button>
                      <button class="p-2 rounded-xl text-[var(--text-muted)] hover:text-rose-500 hover:bg-rose-500/5 transition-all">
                        <MoreVertical class="h-4 w-4" />
                      </button>
                    </div>
                  </div>
                </Card>
              </div>
            </div>
          </div>

          <!-- Raw Request Section -->
          <div class="space-y-4">
            <h3 class="text-lg font-black text-[var(--text-main)] tracking-widest uppercase px-2 opacity-50">Raw Client Request</h3>
            <Card class="bg-[var(--bg-main)]/50 border-dashed border-2 border-[var(--border-color)] p-8">
              <div class="prose prose-slate max-w-none">
                <p class="text-[var(--text-main)]/80 font-mono text-sm leading-loose bg-white/5 p-6 rounded-2xl border border-[var(--border-color)]/30">
                  {{ request.rawRequest }}
                </p>
              </div>
            </Card>
          </div>
        </div>

        <!-- Sidebar Details -->
        <div class="space-y-8">
          <!-- Client & Quick Stats -->
          <Card class="p-6 space-y-8 border-2 border-[var(--accent-color)]/10">
            <div class="space-y-6">
              <div class="flex items-center gap-4">
                <Avatar :name="request.requester" size="lg" />
                <div>
                  <h4 class="text-xl font-black text-[var(--text-main)] tracking-tight">{{ request.requester }}</h4>
                  <p class="text-xs font-bold text-[var(--accent-color)] uppercase tracking-wider">{{ request.client }}</p>
                </div>
              </div>

              <div class="grid grid-cols-2 gap-4">
                <div class="bg-[var(--bg-main)] p-4 rounded-3xl border border-[var(--border-color)]">
                  <div class="flex items-center gap-2 text-[var(--text-muted)] mb-1">
                    <DollarSign class="h-3 w-3" />
                    <span class="text-[9px] font-black uppercase tracking-widest">Budget</span>
                  </div>
                  <p class="text-xl font-black text-[var(--text-main)] tracking-tighter">{{ request.budget }}</p>
                </div>
                <div class="bg-[var(--bg-main)] p-4 rounded-3xl border border-[var(--border-color)]">
                  <div class="flex items-center gap-2 text-[var(--text-muted)] mb-1">
                    <Target class="h-3 w-3" />
                    <span class="text-[9px] font-black uppercase tracking-widest">Priority</span>
                  </div>
                  <Badge variant="danger" class="font-black px-3 py-1 text-[10px] tracking-widest">{{ request.priority }}</Badge>
                </div>
              </div>
            </div>

            <!-- Company Info -->
            <div class="pt-6 border-t border-[var(--border-color)] space-y-4">
              <div class="flex items-center gap-2">
                <Building2 class="h-4 w-4 text-[var(--accent-color)]" />
                <h5 class="text-[10px] font-black uppercase tracking-tighter text-[var(--text-muted)]">Company Profile</h5>
              </div>
              <div class="space-y-3">
                <p class="text-sm font-bold text-[var(--text-main)]">{{ request.company.name }}</p>
                <div class="flex items-center gap-2 text-xs text-[var(--text-muted)] font-medium">
                  <span class="bg-[var(--bg-main)] px-2 py-0.5 rounded-lg border border-[var(--border-color)]">{{ request.company.industry }}</span>
                  <span>•</span>
                  <a href="#" class="text-[var(--accent-color)] hover:underline">{{ request.company.website }}</a>
                </div>
                <p class="text-[11px] text-[var(--text-muted)] italic leading-relaxed">{{ request.company.description }}</p>
              </div>
            </div>

            <!-- Team Assignment -->
            <div class="pt-8 space-y-4">
              <Button @click="assignTeam" class="w-full bg-[var(--accent-color)] hover:shadow-2xl hover:shadow-[var(--accent-color)]/40 transition-all h-14 font-black uppercase tracking-widest text-xs flex items-center justify-center gap-3">
                <UserPlus class="h-5 w-5" />
                Assign Specialists
              </Button>
              <div class="text-center">
                 <p class="text-[10px] font-bold text-[var(--text-muted)]">Choose from your pool of freelancers</p>
              </div>
            </div>
          </Card>

          <!-- Timeline or Tags -->
          <Card class="p-6 overflow-hidden relative">
            <div class="relative z-10 flex items-center justify-between mb-2">
               <h5 class="text-[10px] font-black uppercase tracking-widest text-[var(--text-muted)]">Project Pipeline</h5>
               <Rocket class="h-4 w-4 text-[var(--accent-color)]" />
            </div>
            <p class="text-sm font-bold text-[var(--text-main)] mb-6">Ready to initiate?</p>
            <div class="flex flex-wrap gap-2">
              <span v-for="tag in ['UI/UX', 'Branding', 'Fast Track', 'Direct Request']" :key="tag" class="px-3 py-1.5 rounded-xl bg-[var(--bg-main)] text-[var(--text-muted)] text-[10px] font-black uppercase tracking-wider border border-[var(--border-color)]">
                {{ tag }}
              </span>
            </div>
            <!-- Glow decorative -->
            <div class="absolute -right-8 -top-8 h-20 w-20 bg-[var(--accent-color)]/10 rounded-full blur-2xl"></div>
          </Card>
        </div>
      </div>
    </div>
  </DashboardLayout>
</template>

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
