<script setup>
import { ref } from 'vue';
import { useRoute } from 'vue-router';
import { 
  Bell, 
  ArrowLeft, 
  Calendar, 
  Clock, 
  CheckCircle2, 
  MessageSquare, 
  ChevronRight,
  User,
  ExternalLink,
  Milestone
} from 'lucide-vue-next';
import DashboardLayout from '../../components/layout/DashboardLayout.vue';
import { Button } from '../../components/ui';

const route = useRoute();
const notificationId = route.params.id;

// Mock data for a single notification detail
const notification = ref({
  id: notificationId,
  title: 'Milestone Updated',
  type: 'milestone',
  status: 'Unread',
  time: '2 mins ago',
  date: 'March 17, 2026',
  message: 'The "Final Wireframes" milestone for the Tata E-commerce Redesign project has been marked as complete by Dinesh Kumar.',
  fullDescription: 'This milestone covers the completion of all high-fidelity wireframes, including the checkout flow, user dashboard, and product listing pages. The client has been notified and a review session is scheduled for tomorrow.',
  project: {
    id: 1,
    name: 'Tata E-commerce Redesign',
    client: 'Tata Group',
    manager: 'Arjun Sharma'
  },
  actor: {
    name: 'Dinesh Kumar',
    role: 'Lead Designer',
    avatar: 'DK'
  },
  link: '/projects/1'
});

const getIcon = (type) => {
  if (type === 'milestone') return CheckCircle2;
  if (type === 'message') return MessageSquare;
  return Bell;
};

const getThemeClass = (type) => {
  if (type === 'milestone') return 'bg-green-100 text-green-600 shadow-green-100/30';
  if (type === 'warning') return 'bg-amber-100 text-amber-600 shadow-amber-100/30';
  return 'bg-blue-100 text-blue-600 shadow-blue-100/30';
};
</script>

<template>
  <DashboardLayout>
    <div class="max-w-4xl mx-auto space-y-8 animate-in fade-in slide-in-from-bottom-4 duration-500">
      
      <!-- Top Navigation -->
      <div class="flex items-center justify-between">
        <router-link to="/notifications" class="group flex items-center gap-2 text-sm font-bold text-[var(--text-muted)] hover:text-[var(--accent-color)] transition-colors">
          <div class="h-8 w-8 rounded-full bg-white border border-[var(--border-color)] flex items-center justify-center group-hover:border-[var(--accent-color)]/30 group-hover:bg-[var(--accent-color)]/5 transition-all">
            <ArrowLeft class="h-4 w-4" />
          </div>
          Back to Notifications
        </router-link>
        <div class="flex items-center gap-2">
           <span :class="['px-3 py-1 rounded-full text-[10px] font-bold uppercase tracking-wider', notification.status === 'Unread' ? 'bg-[var(--accent-color)]/10 text-[var(--accent-color)]' : 'bg-slate-100 text-slate-500']">
             {{ notification.status }}
           </span>
        </div>
      </div>

      <!-- Main Notification Content -->
      <div class="bg-[var(--bg-card)] rounded-[2.5rem] border border-[var(--border-color)] shadow-2xl shadow-slate-200/50 overflow-hidden flex flex-col">
        
        <!-- Header Section -->
        <div class="p-8 md:p-12 border-b border-[var(--border-color)] bg-gradient-to-br from-white to-[var(--bg-main)]/50">
          <div class="flex flex-col md:flex-row gap-8 items-start">
            <!-- Icon -->
            <div :class="['h-20 w-20 rounded-3xl flex items-center justify-center flex-shrink-0 shadow-2xl', getThemeClass(notification.type)]">
              <component :is="getIcon(notification.type)" class="h-10 w-10" />
            </div>

            <!-- Content Title -->
            <div class="space-y-4 flex-1">
              <div class="space-y-1">
                <h1 class="text-3xl font-black text-[var(--text-main)] tracking-tight leading-none uppercase">
                  {{ notification.title }}
                </h1>
                <p class="text-[var(--text-muted)] font-medium text-lg">
                  {{ notification.message }}
                </p>
              </div>

              <div class="flex flex-wrap items-center gap-4 text-xs font-bold text-[var(--text-muted)] uppercase tracking-widest">
                <div class="flex items-center gap-1.5 px-3 py-1.5 bg-white rounded-xl border border-[var(--border-color)]">
                  <Calendar class="h-3.5 w-3.5" />
                  {{ notification.date }}
                </div>
                <div class="flex items-center gap-1.5 px-3 py-1.5 bg-white rounded-xl border border-[var(--border-color)]">
                  <Clock class="h-3.5 w-3.5" />
                  {{ notification.time }}
                </div>
              </div>
            </div>
          </div>
        </div>

        <!-- Details Grid -->
        <div class="p-8 md:p-12 grid grid-cols-1 lg:grid-cols-3 gap-12 bg-white">
          <!-- Left Column: Primary Content -->
          <div class="lg:col-span-2 space-y-8">
            <section class="space-y-4">
              <h3 class="text-sm font-black text-[var(--text-main)] uppercase tracking-[0.2em]">Summary</h3>
              <p class="text-[var(--text-muted)] leading-relaxed text-lg">
                {{ notification.fullDescription }}
              </p>
            </section>

            <!-- Actor/User Card -->
            <section class="space-y-4">
              <h3 class="text-sm font-black text-[var(--text-main)] uppercase tracking-[0.2em]">Activity From</h3>
              <div class="flex items-center gap-4 p-4 rounded-3xl bg-[var(--bg-main)]/50 border border-[var(--border-color)] inline-flex">
                <div class="h-12 w-12 rounded-2xl bg-[var(--accent-color)] text-white flex items-center justify-center font-bold text-lg shadow-lg">
                  {{ notification.actor.avatar }}
                </div>
                <div>
                  <h4 class="font-bold text-[var(--text-main)]">{{ notification.actor.name }}</h4>
                  <p class="text-xs text-[var(--text-muted)] font-medium">{{ notification.actor.role }}</p>
                </div>
              </div>
            </section>
          </div>

          <!-- Right Column: Project Context -->
          <div class="space-y-8">
             <section class="bg-[var(--bg-main)]/30 rounded-[2rem] p-6 border border-[var(--border-color)] space-y-6">
                <h3 class="text-xs font-black text-[var(--text-main)] uppercase tracking-[0.2em]">Related Project</h3>
                
                <div class="space-y-4">
                  <div class="space-y-1">
                    <p class="text-xs text-[var(--text-muted)] font-bold uppercase">Project Name</p>
                    <p class="font-bold text-[var(--text-main)]">{{ notification.project.name }}</p>
                  </div>
                  <div class="space-y-1">
                    <p class="text-xs text-[var(--text-muted)] font-bold uppercase">Client</p>
                    <p class="font-bold text-[var(--text-main)]">{{ notification.project.client }}</p>
                  </div>
                </div>

                <router-link :to="notification.link" class="w-full">
                  <Button class="w-full flex items-center justify-center gap-2 py-6 rounded-2xl shadow-lg shadow-[var(--accent-color)]/20">
                    Go to Project
                    <ExternalLink class="h-4 w-4" />
                  </Button>
                </router-link>
             </section>

             <!-- Quick Actions -->
             <div class="space-y-3">
               <Button variant="outline" class="w-full justify-between group">
                  Dismiss Alert
                  <ChevronRight class="h-4 w-4 group-hover:translate-x-1 transition-transform" />
               </Button>
               <Button variant="ghost" class="w-full text-red-500 hover:bg-red-50 font-bold">
                  Report Issue
               </Button>
             </div>
          </div>
        </div>
      </div>

    </div>
  </DashboardLayout>
</template>

<style scoped>
/* Page transition animation */
@keyframes fadeIn {
  from { opacity: 0; transform: translateY(1rem); }
  to { opacity: 1; transform: translateY(0); }
}

.animate-in {
  animation: fadeIn 0.5s cubic-bezier(0.16, 1, 0.3, 1) forwards;
}
</style>
