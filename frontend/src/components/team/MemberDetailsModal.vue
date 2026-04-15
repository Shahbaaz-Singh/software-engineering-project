<script setup>
import { 
  X, 
  Mail, 
  Github, 
  Linkedin, 
  MapPin, 
  Calendar,
  Layers,
  Award,
  Zap
} from 'lucide-vue-next';
import { Card, Badge, Avatar, Button } from '../ui';

const props = defineProps({
  member: Object,
  isOpen: Boolean
});

const emit = defineEmits(['close']);
</script>

<template>
  <div 
    v-if="isOpen" 
    class="fixed inset-0 z-[100] flex items-center justify-center p-4 sm:p-6"
  >
    <!-- Overlay -->
    <div 
      @click="emit('close')"
      class="absolute inset-0 bg-slate-900/40 backdrop-blur-xl transition-opacity animate-[fadeIn_0.3s_ease-out]"
    ></div>

    <!-- Modal Content -->
    <Card class="relative w-full max-w-2xl bg-[var(--bg-card)] border-[var(--border-color)] overflow-hidden shadow-2xl animate-[slideUp_0.4s_cubic-bezier(0.22,1,0.36,1)] rounded-[3rem]">
      <!-- Close Button -->
      <button 
        @click="emit('close')"
        class="absolute top-6 right-6 p-3 rounded-2xl bg-[var(--bg-main)] text-[var(--text-muted)] hover:text-rose-500 transition-all z-10"
      >
        <X class="h-5 w-5" />
      </button>

      <div class="grid grid-cols-1 md:grid-cols-5 h-full">
        <!-- Sidebar -->
        <div class="md:col-span-2 bg-[var(--bg-main)] p-8 flex flex-col items-center text-center border-r border-[var(--border-color)]">
          <Avatar :name="member.name" size="xl" class="mb-6 ring-4 ring-[var(--accent-color)]/20" />
          <h2 class="text-2xl font-black text-[var(--text-main)] tracking-tighter mb-1">{{ member.name }}</h2>
          <p class="text-[10px] font-black text-[var(--accent-color)] uppercase tracking-widest mb-6">{{ member.role }}</p>

          <div class="w-full space-y-4 pt-6 border-t border-[var(--border-color)]">
            <div class="flex items-center gap-3 text-[var(--text-muted)] group">
              <Mail class="h-4 w-4 group-hover:text-[var(--accent-color)] transition-colors flex-shrink-0" />
              <span class="text-xs font-bold truncate">{{ member.email || 'no-email@agency.com' }}</span>
            </div>
            <div class="flex items-center gap-3 text-[var(--text-muted)] group">
              <MapPin class="h-4 w-4 group-hover:text-[var(--accent-color)] transition-colors flex-shrink-0" />
              <span class="text-xs font-bold">{{ member.location || 'Remote' }}</span>
            </div>
          </div>

          <div class="flex gap-4 mt-8">
            <button v-if="member.github" class="p-3 rounded-2xl bg-white border border-[var(--border-color)] text-[var(--text-muted)] hover:text-[var(--accent-color)] transition-all">
              <Github class="h-5 w-5" />
            </button>
            <button v-if="member.linkedin" class="p-3 rounded-2xl bg-white border border-[var(--border-color)] text-[var(--text-muted)] hover:text-blue-600 transition-all">
              <Linkedin class="h-5 w-5" />
            </button>
          </div>
        </div>

        <!-- Main Info -->
        <div class="md:col-span-3 p-8 md:p-10 space-y-8 overflow-y-auto max-h-[80vh] no-scrollbar">
          <section>
            <h3 class="text-[10px] font-black uppercase tracking-[0.2em] text-[var(--text-muted)] mb-4 flex items-center gap-2">
              <Zap class="h-4 w-4 text-[var(--accent-color)]" />
              Manifesto
            </h3>
            <p class="text-[var(--text-main)] leading-relaxed font-medium italic">
              "{{ member.bio || 'This member has not yet written a biography. They are likely too busy shipping amazing features for our clients.' }}"
            </p>
          </section>

          <section v-if="member.skills && member.skills.length">
            <h3 class="text-[10px] font-black uppercase tracking-[0.2em] text-[var(--text-muted)] mb-4">Skill Stack</h3>
            <div class="flex flex-wrap gap-2">
              <span 
                v-for="skill in member.skills" 
                :key="skill"
                class="px-4 py-1.5 rounded-full bg-[var(--bg-main)] border border-[var(--border-color)] text-[10px] font-black uppercase tracking-wider text-[var(--text-muted)]"
              >
                {{ skill.trim() }}
              </span>
            </div>
          </section>

          <section>
             <h3 class="text-[10px] font-black uppercase tracking-[0.2em] text-[var(--text-muted)] mb-4">Combat Record</h3>
             <div class="grid grid-cols-1 gap-4">
                <div class="flex items-start gap-4 p-4 rounded-3xl bg-[var(--bg-main)] border border-[var(--border-color)]">
                   <div class="p-2 bg-white rounded-xl shadow-sm">
                      <Layers class="h-4 w-4 text-violet-500" />
                   </div>
                   <div>
                      <h4 class="text-sm font-black text-[var(--text-main)]">Active Deployments</h4>
                      <p class="text-xs text-[var(--text-muted)] font-bold">Currently handling {{ member.projectsCount }} assigned projects.</p>
                   </div>
                </div>
                <div class="flex items-start gap-4 p-4 rounded-3xl bg-[var(--bg-main)] border border-[var(--border-color)]">
                   <div class="p-2 bg-white rounded-xl shadow-sm">
                      <Award class="h-4 w-4 text-amber-500" />
                   </div>
                   <div>
                      <h4 class="text-sm font-black text-[var(--text-main)]">Seniority Level</h4>
                      <p class="text-xs text-[var(--text-muted)] font-bold">{{ member.xp }}-level contributor at the agency.</p>
                   </div>
                </div>
             </div>
          </section>

          <div class="pt-6">
            <Button class="w-full bg-[var(--accent-color)] h-14 rounded-2xl font-black uppercase tracking-widest text-[10px] shadow-xl shadow-[var(--accent-color)]/20">
              Message {{ member.name.split(' ')[0] }}
            </Button>
          </div>
        </div>
      </div>
    </Card>
  </div>
</template>

<style scoped>
@keyframes fadeIn {
  from { opacity: 0; }
  to { opacity: 1; }
}

@keyframes slideUp {
  from { transform: translateY(40px) scale(0.95); opacity: 0; }
  to { transform: translateY(0) scale(1); opacity: 1; }
}

.no-scrollbar::-webkit-scrollbar {
  display: none;
}
</style>
