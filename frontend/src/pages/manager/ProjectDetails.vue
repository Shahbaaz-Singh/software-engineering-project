<script setup>
import { ref } from 'vue';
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
  MessageSquare
} from 'lucide-vue-next';
import DashboardLayout from '../../components/layout/DashboardLayout.vue';
import { Card, Badge, Button, Avatar } from '../../components/ui';

const route = useRoute();
const router = useRouter();
const projectId = route.params.id;

// Mock Data
const project = ref({
  id: projectId,
  name: 'Brand Refresh 2026',
  client: 'Tata Group',
  status: 'In Progress',
  progress: 75,
  deadline: 'Mar 25, 2026',
  startedDate: 'Feb 10, 2026',
  team: [
    { name: 'Aditi Sharma', role: 'Lead Designer', avatar: 'AS', status: 'Active' },
    { name: 'Rohan Mehra', role: 'UX Researcher', avatar: 'RM', status: 'On Leave' },
    { name: 'Chaitanya Reddy', role: 'Illustrator', avatar: 'CR', status: 'Offline' },
    { name: 'Divya Nair', role: 'Branding Strategist', avatar: 'DN', status: 'Active' }
  ],
  milestones: [
    { title: 'Brand Discovery', status: 'completed', date: 'Feb 15' },
    { title: 'Initial Concepts', status: 'completed', date: 'Feb 22' },
    { title: 'Client Feedback Loop 1', status: 'completed', date: 'Mar 01' },
    { title: 'Visual Identity System', status: 'in-progress', date: 'Mar 15' },
    { title: 'Final Handover', status: 'upcoming', date: 'Mar 25' }
  ],
  recentActivity: [
    { user: 'Aditi', action: 'uploaded new logo concepts', time: '2h ago' },
    { user: 'Rohan', action: 'completed UX Audit report', time: '5h ago' },
    { user: 'Chaitanya', action: 'commented on the color palette', time: '1d ago' }
  ]
});

const goBack = () => {
  router.back();
};
</script>

<template>
  <DashboardLayout>
    <!-- Header -->
    <div class="flex flex-col gap-8">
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
               <span class="text-[var(--text-muted)] text-[10px] font-black uppercase tracking-widest">Project #{{ projectId }}</span>
            </div>
            <h1 class="text-3xl font-black text-[var(--text-main)] tracking-tighter">{{ project.name }}</h1>
          </div>
        </div>

        <div class="flex items-center gap-3">
          <Button variant="outline" class="border-2 text-[10px] font-black uppercase tracking-widest px-6 h-12">
            View Details
          </Button>
          <Button class="bg-[var(--accent-color)] hover:shadow-2xl hover:shadow-[var(--accent-color)]/30 transition-all font-black uppercase tracking-widest text-[10px] px-8 h-12">
             Manage Team
          </Button>
        </div>
      </div>

      <!-- Quick Stats / Progress Bar -->
      <Card class="p-8 relative overflow-hidden group">
        <div class="grid grid-cols-1 md:grid-cols-3 gap-8 relative z-10">
          <div class="space-y-4">
             <div class="flex items-center justify-between text-xs font-black uppercase tracking-widest text-[var(--text-muted)]">
                <span>Overall Progress</span>
                <span class="text-[var(--accent-color)]">{{ project.progress }}%</span>
             </div>
             <div class="h-4 w-full bg-[var(--bg-main)] rounded-full overflow-hidden p-1 border border-[var(--border-color)]">
                <div 
                  class="h-full bg-gradient-to-r from-[var(--accent-color)] to-emerald-300 rounded-full transition-all duration-1000 relative overflow-hidden"
                  :style="{ width: `${project.progress}%` }"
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
                <p class="text-lg font-black text-[var(--text-main)] tracking-tight">{{ project.deadline }}</p>
             </div>
          </div>

          <div class="flex items-center gap-4 bg-[var(--bg-main)]/50 p-4 rounded-3xl border border-[var(--border-color)]">
             <div class="h-12 w-12 rounded-2xl bg-emerald-500/10 flex items-center justify-center text-emerald-500">
                <Activity class="h-6 w-6" />
             </div>
             <div>
                <p class="text-[9px] font-black uppercase tracking-widest text-[var(--text-muted)]">Active Sprints</p>
                <p class="text-lg font-black text-[var(--text-main)] tracking-tight">Stage 4 / 5</p>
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
                    <div>
                      <h4 class="font-black text-[var(--text-main)] tracking-tight">{{ step.title }}</h4>
                      <p class="text-[10px] font-bold text-[var(--text-muted)] uppercase tracking-widest mt-1">{{ step.date }}</p>
                    </div>
                    <Badge 
                      :variant="step.status === 'completed' ? 'success' : step.status === 'in-progress' ? 'warning' : 'default'"
                      class="uppercase text-[9px] font-black tracking-widest px-3"
                    >
                      {{ step.status }}
                    </Badge>
                  </div>
                </Card>
              </div>
            </div>
          </div>

          <!-- Team Discussion / Activity -->
          <div class="space-y-6">
            <div class="flex items-center justify-between px-2">
               <div class="flex items-center gap-2">
                 <Activity class="h-6 w-6 text-violet-500" />
                 <h3 class="text-2xl font-black text-[var(--text-main)] tracking-tight">Recent <span class="text-violet-500">Activity</span></h3>
               </div>
               <button class="text-xs font-black text-[var(--accent-color)] uppercase tracking-widest hover:opacity-70 transition-opacity">View All</button>
            </div>

            <div class="bg-[var(--bg-card)] rounded-[2.5rem] border border-[var(--border-color)] overflow-hidden">
               <div v-for="(act, idx) in project.recentActivity" :key="idx" class="p-6 flex items-center gap-4 border-b border-[var(--border-color)] last:border-0 hover:bg-[var(--bg-main)]/50 transition-colors group">
                  <Avatar :name="act.user" size="sm" class="group-hover:scale-110 transition-transform" />
                  <div class="flex-1">
                     <p class="text-sm font-bold text-[var(--text-main)] tracking-tight">
                        <span class="text-[var(--accent-color)]">{{ act.user }}</span> {{ act.action }}
                     </p>
                     <p class="text-[10px] uppercase font-black text-[var(--text-muted)] mt-1 tracking-tighter">{{ act.time }}</p>
                  </div>
                  <MessageSquare class="h-4 w-4 text-[var(--text-muted)] opacity-0 group-hover:opacity-100 transition-opacity" />
               </div>
            </div>
          </div>
        </div>

        <!-- Sidebar / Squad -->
        <div class="space-y-10">
          <!-- Project Squad -->
          <div class="space-y-6">
             <div class="flex items-center justify-between px-2">
                <h3 class="text-xl font-black text-[var(--text-main)] tracking-tight flex items-center gap-2">
                   <Users class="h-5 w-5 text-[var(--accent-color)]" />
                   The <span class="text-[var(--accent-color)]">Team</span>
                </h3>
                <span class="text-[10px] font-black text-[var(--text-muted)] uppercase tracking-widest">{{ project.team.length }} Members</span>
             </div>

             <div class="space-y-3">
                <Card 
                  v-for="member in project.team" 
                  :key="member.name"
                  class="p-4 hover:shadow-xl hover:shadow-black/5 transition-all duration-300 border-[var(--border-color)] hover:border-[var(--accent-color)]/20 group"
                >
                   <div class="flex items-center gap-4">
                      <Avatar :name="member.name" size="md" class="group-hover:rotate-6 transition-transform" />
                      <div>
                      <div class="flex items-center gap-2">
                        <span 
                          :class="[
                            'h-2.5 w-2.5 rounded-full',
                            member.status === 'Active' ? 'bg-green-500' :
                            member.status === 'On Leave' ? 'bg-yellow-500' :
                            'bg-gray-400'
                          ]"
                        ></span>

                        <p class="font-black text-[var(--text-main)] tracking-tight group-hover:text-[var(--accent-color)] transition-colors">
                          {{ member.name }}
                        </p>
                      </div>
                         <p class="text-[10px] font-bold text-[var(--text-muted)] uppercase tracking-widest">{{ member.role }}</p>
                      </div>
                      <div class="ml-auto opacity-0 group-hover:opacity-100 transition-opacity">
                         <div class="h-8 w-8 rounded-full bg-[var(--bg-main)] flex items-center justify-center text-[var(--text-muted)] hover:text-[var(--accent-color)] cursor-pointer">
                            <ChevronRight class="h-4 w-4" />
                         </div>
                      </div>
                   </div>
                </Card>
             </div>
             
             <Button class="w-full h-14 bg-[var(--bg-main)] hover:bg-[var(--accent-color)] border-2 border-[var(--border-color)] text-[var(--text-main)] hover:text-white hover:border-transparent transition-all duration-500 rounded-[2rem] font-black uppercase text-[10px] tracking-widest">
                Add Team Member
             </Button>
          </div>

          <!-- Project Milestones Health -->
          <Card class="p-8 bg-gradient-to-br from-indigo-600 to-violet-700 text-white border-none shadow-2xl shadow-indigo-500/20">
             <div class="flex items-center justify-between mb-8">
                <Trophy class="h-8 w-8 opacity-50" />
                <Badge variant="default" class="bg-white/20 text-white border-none font-black text-[9px] uppercase tracking-widest">Stage 4 / 5</Badge>
             </div>
             <h4 class="text-2xl font-black tracking-tighter mb-2">Final Phase 🚀</h4>
             <p class="text-white/70 text-sm font-medium leading-relaxed mb-6">You are currently in the Visual Identity phase. One step remaining until project completion.</p>
             <div class="space-y-2">
                <div class="flex justify-between text-[10px] font-black uppercase tracking-widest opacity-60">
                   <span>Project Goal</span>
                   <span>90% Reach</span>
                </div>
                <div class="h-2 w-full bg-white/10 rounded-full overflow-hidden">
                   <div class="h-full bg-white rounded-full w-[90%] shadow-[0_0_15px_rgba(255,255,255,0.5)]"></div>
                </div>
             </div>
          </Card>
        </div>
      </div>
    </div>
  </DashboardLayout>
</template>

<style scoped>
/* Abstract animations if needed */
</style>
