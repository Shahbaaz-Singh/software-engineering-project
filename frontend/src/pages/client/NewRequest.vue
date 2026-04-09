<script setup>
import { 
  Send, 
  ArrowLeft, 
  Calendar, 
  DollarSign, 
  Briefcase, 
  FileText, 
  Zap,
  CheckCircle,
  Smartphone,
  Shield,
  Clock
} from 'lucide-vue-next';
import { Button, Card, Badge } from '../../components/ui';
import DashboardLayout from '../../components/layout/DashboardLayout.vue';
import { ref } from 'vue';
import { useRouter } from 'vue-router';
import { requestProject } from '../../services/clientService';

const router = useRouter();
const isSubmitting = ref(false);
const showSuccess = ref(false);
const selectedFile = ref(null);

const form = ref({
  title: '',
  description: '',
  budget: '',
  deadline: '',
  requirements: ''
});

const handleSubmit = async () => {
  if (!form.value.title || !form.value.description || !form.value.budget || !form.value.deadline) {
    alert('Please fill in all required fields.');
    return;
  }

  isSubmitting.value = true;

  try {
    const formData = new FormData();
    formData.append('title', form.value.title);
    formData.append('description', form.value.description);
    formData.append('budget', parseFloat(form.value.budget));
    formData.append('deadline', form.value.deadline);
    formData.append('requirements', form.value.requirements);

    // Add file if selected
    if (selectedFile.value) {
      formData.append('file', selectedFile.value);
    }

    await requestProject(formData);
    showSuccess.value = true;
    setTimeout(() => {
      router.push('/client/projects');
    }, 2000);
  } catch (error) {
    console.error('Error submitting request:', error);
    alert('Failed to submit request. Please try again.');
  } finally {
    isSubmitting.value = false;
  }
};
</script>

<template>
  <DashboardLayout>
    <div class="space-y-12">
      <!-- Header -->
      <div class="flex items-center gap-8 border-b-2 border-[var(--border-color)] pb-10">
        <router-link to="/client/dashboard">
          <button class="h-16 w-16 rounded-[2rem] bg-[var(--bg-card)] border border-[var(--border-color)] flex items-center justify-center text-[var(--accent-color)] hover:scale-110 transition-all shadow-xl group">
            <ArrowLeft class="h-8 w-8 group-hover:-translate-x-1 transition-transform stroke-[2.5]" />
          </button>
        </router-link>
        <div class="space-y-2">
          <h1 class="text-6xl font-black text-[var(--text-main)] tracking-tighter uppercase italic leading-none">
            NEW <span class="text-[var(--accent-color)] stroke-text">REQUEST</span>
          </h1>
          <p class="text-[10px] font-black text-[var(--text-muted)] uppercase tracking-[0.3em] bg-[var(--bg-card)] px-5 py-2 rounded-full border border-[var(--border-color)] inline-block opacity-80">
            SUBMIT YOUR PROJECT VISION • REAL-TIME AI PROCESSING
          </p>
        </div>
      </div>

      <div class="grid grid-cols-1 lg:grid-cols-12 gap-12 max-w-7xl mx-auto">
        <!-- Info Section -->
        <div class="lg:col-span-4 space-y-8 animate-fade-in-left">
           <Card class="p-8 bg-[var(--bg-card)]/40 border-[var(--border-color)] border-solid rounded-[3rem] relative overflow-hidden group">
              <div class="absolute -right-16 -top-16 h-48 w-48 bg-[var(--accent-color)] opacity-5 blur-[80px] group-hover:opacity-10 transition-all"></div>
              <div class="space-y-10 relative">
                 <h3 class="text-sm font-black text-[var(--accent-color)] uppercase tracking-widest flex items-center gap-3">
                   <Zap class="h-5 w-5 stroke-[2.5]" />
                   How it works
                 </h3>
                 
                 <div class="space-y-8">
                    <div v-for="(step, idx) in 3" :key="idx" class="flex gap-5 group/step">
                       <div class="h-10 w-10 flex-shrink-0 rounded-2xl bg-[var(--bg-main)] border border-[var(--border-color)]/60 flex items-center justify-center font-black text-xs text-[var(--accent-color)] group-hover/step:bg-[var(--accent-color)] group-hover/step:text-black transition-all">
                         0{{ idx + 1 }}
                       </div>
                       <div class="space-y-1">
                          <p class="text-xs font-black text-[var(--text-main)] uppercase tracking-tight">Stage {{ idx + 1 }}</p>
                          <p class="text-[10px] font-bold text-[var(--text-muted)] uppercase tracking-widest leading-relaxed">
                             {{ ['Define Vision', 'AI Estimation', 'Manager Review'][idx] }}
                          </p>
                       </div>
                    </div>
                 </div>

                 <div class="pt-8 border-t border-[var(--border-color)]/40">
                    <p class="text-[10px] font-bold text-[var(--text-muted)] uppercase tracking-widest leading-loose italic opacity-70">
                       Our AI will process your request and assign the best team within 24 hours. Dedicated support on standby.
                    </p>
                 </div>
              </div>
           </Card>

           <div class="p-8 bg-blue-500/5 rounded-[2.5rem] border border-blue-500/20 border-dashed">
              <div class="flex gap-4">
                 <Zap class="h-6 w-6 text-blue-400 shrink-0" />
                 <p class="text-[10px] font-black text-blue-200/60 uppercase tracking-widest leading-relaxed">
                    Budget estimates help our systems allocate the right resources. These are non-binding.
                 </p>
              </div>
           </div>
        </div>

        <!-- Form Section -->
        <div class="lg:col-span-8 space-y-10 animate-fade-in-right">
          <div v-if="showSuccess" class="h-full flex flex-col items-center justify-center p-20 text-center space-y-8 bg-[var(--bg-card)] rounded-[4rem] border-2 border-[var(--accent-color)] shadow-[0_0_50px_rgba(93,238,146,0.1)]">
             <div class="h-24 w-24 rounded-full bg-[#5DEE92]/10 flex items-center justify-center text-[#5DEE92] shadow-[0_0_30px_#5DEE92/30] animate-bounce">
                <CheckCircle class="h-12 w-12" />
             </div>
             <div class="space-y-2">
                <h2 class="text-4xl font-black text-[var(--text-main)] uppercase tracking-tighter">SUBMISSION SUCCESSFUL</h2>
                <p class="text-xs font-bold text-[var(--text-muted)] uppercase tracking-widest">Redirecting to project portal...</p>
             </div>
          </div>

          <form v-else @submit.prevent="handleSubmit" class="space-y-10">
            <Card class="p-12 bg-[var(--bg-card)]/30 border-[var(--border-color)]/60 border-solid rounded-[4rem] backdrop-blur-xl">
               <div class="space-y-12">
                 <!-- Project Title -->
                 <div class="space-y-4">
                    <label class="text-xs font-black text-[var(--accent-color)] uppercase tracking-[0.2em] ml-2 block">PROJECT TITLE</label>
                    <div class="relative group">
                       <Briefcase class="absolute left-6 top-1/2 -translate-y-1/2 h-5 w-5 text-[var(--text-muted)] group-focus-within:text-[var(--accent-color)] transition-all" />
                       <input 
                         v-model="form.title"
                         required
                         type="text" 
                         placeholder="E.G., WEB REVAMP 2024" 
                         class="w-full bg-[var(--bg-main)]/50 border border-[var(--border-color)] rounded-2.5xl px-16 py-6 text-sm font-black text-[var(--text-main)] placeholder-[var(--text-muted)] focus:outline-none focus:ring-2 focus:ring-[var(--accent-color)] transition-all uppercase tracking-widest"
                       />
                    </div>
                 </div>

                 <!-- Grid Layout for Budget & Deadline -->
                 <div class="grid grid-cols-1 md:grid-cols-2 gap-10">
                    <div class="space-y-4">
                      <label class="text-xs font-black text-[var(--accent-color)] uppercase tracking-[0.2em] ml-2 block">PROJECTED BUDGET</label>
                      <div class="relative group">
                         <DollarSign class="absolute left-6 top-1/2 -translate-y-1/2 h-5 w-5 text-[var(--text-muted)] group-focus-within:text-[var(--accent-color)] transition-all" />
                         <input 
                           v-model="form.budget"
                           required
                           type="text" 
                           placeholder="E.G., $5,000 - $10,000" 
                           class="w-full bg-[var(--bg-main)]/50 border border-[var(--border-color)] rounded-2.5xl px-16 py-6 text-sm font-black text-[var(--text-main)] focus:outline-none focus:ring-2 focus:ring-[var(--accent-color)] transition-all uppercase tracking-widest"
                         />
                      </div>
                    </div>
                    <div class="space-y-4">
                      <label class="text-xs font-black text-[var(--accent-color)] uppercase tracking-[0.2em] ml-2 block">TARGET DEADLINE</label>
                      <div class="relative group">
                         <Calendar class="absolute left-6 top-1/2 -translate-y-1/2 h-5 w-5 text-[var(--text-muted)] group-focus-within:text-[var(--accent-color)] transition-all" />
                         <input 
                           v-model="form.deadline"
                           required
                           type="date" 
                           class="w-full bg-[var(--bg-main)]/50 border border-[var(--border-color)] rounded-2.5xl px-16 py-6 text-sm font-black text-[var(--text-main)] focus:outline-none focus:ring-2 focus:ring-[var(--accent-color)] transition-all"
                         />
                      </div>
                    </div>
                 </div>

                 <!-- Description -->
                 <div class="space-y-4">
                    <label class="text-xs font-black text-[var(--accent-color)] uppercase tracking-[0.2em] ml-2 block">PROJECT MISSION BRIEF</label>
                    <div class="relative group">
                       <FileText class="absolute left-6 top-8 h-5 w-5 text-[var(--text-muted)] group-focus-within:text-[var(--accent-color)] transition-all" />
                       <textarea 
                         v-model="form.description"
                         required
                         rows="6"
                         placeholder="DESCRIBE YOUR GOALS AND OBJECTIVES..." 
                         class="w-full bg-[var(--bg-main)]/50 border border-[var(--border-color)] rounded-3xl px-16 py-8 text-sm font-black text-[var(--text-main)] placeholder-[var(--text-muted)] focus:outline-none focus:ring-2 focus:ring-[var(--accent-color)] transition-all uppercase tracking-widest leading-relaxed resize-none"
                       ></textarea>
                    </div>
                 </div>

                 <!-- File Upload -->
                 <div class="space-y-4">
                    <label class="text-xs font-black text-[var(--accent-color)] uppercase tracking-[0.2em] ml-2 block">ATTACH SUPPORTING FILES (OPTIONAL)</label>
                    <div class="relative group">
                       <input
                         @change="selectedFile = $event.target.files[0]"
                         type="file"
                         accept=".pdf,.doc,.docx,.txt,.jpg,.jpeg,.png"
                         class="w-full bg-[var(--bg-main)]/50 border border-[var(--border-color)] rounded-2.5xl px-6 py-6 text-sm font-black text-[var(--text-main)] focus:outline-none focus:ring-2 focus:ring-[var(--accent-color)] transition-all file:mr-4 file:py-2 file:px-4 file:rounded-full file:border-0 file:text-sm file:font-black file:bg-[var(--accent-color)] file:text-black file:uppercase file:tracking-widest hover:file:bg-[var(--accent-color)]/80"
                       />
                    </div>
                    <p class="text-[10px] font-bold text-[var(--text-muted)] uppercase tracking-widest">Supported: PDF, DOC, DOCX, TXT, JPG, PNG (Max 10MB)</p>
                 </div>
               </div>
            </Card>

            <Button 
              type="submit" 
              variant="primary" 
              :disabled="isSubmitting"
              class="w-full rounded-3xl py-8 h-auto text-lg font-black uppercase tracking-[0.4em] shadow-[0_20px_40px_rgba(93,238,146,0.2)] hover:scale-[1.02] transform transition-all flex items-center justify-center gap-4"
            >
               <span v-if="!isSubmitting">INITIATE REQUEST SYSTEM</span>
               <div v-else class="flex items-center gap-3">
                  <div class="h-6 w-6 border-4 border-black/20 border-t-black rounded-full animate-spin"></div>
                  <span>PROCESSING...</span>
               </div>
               <Send v-if="!isSubmitting" class="h-6 w-6 stroke-[3]" />
            </Button>
          </form>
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

@keyframes fade-in-left {
  from { opacity: 0; transform: translateX(-40px); }
  to { opacity: 1; transform: translateX(0); }
}

@keyframes fade-in-right {
  from { opacity: 0; transform: translateX(40px); }
  to { opacity: 1; transform: translateX(0); }
}

.animate-fade-in-left {
  animation: fade-in-left 0.8s cubic-bezier(0.23, 1, 0.32, 1) forwards;
}

.animate-fade-in-right {
  animation: fade-in-right 0.8s cubic-bezier(0.23, 1, 0.32, 1) forwards;
}
</style>
