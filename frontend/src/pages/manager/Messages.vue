<script setup>
import { ref, onMounted, onUnmounted, computed, nextTick } from 'vue';
import { 
  Search, 
  Send, 
  Paperclip, 
  Smile, 
  MoreVertical, 
  Phone, 
  Video,
  ChevronLeft,
  Circle,
  Hash,
  Info,
  CheckCheck
} from 'lucide-vue-next';
import DashboardLayout from '../../components/layout/DashboardLayout.vue';
import { Button } from '../../components/ui';

// --- Mock Data ---
const projects = ref([
  {
    id: 1,
    name: 'E-commerce Redesign',
    client: 'Tata Group',
    lastMessage: 'The new designs look great! Can we start...',
    time: '10:25 AM',
    unread: 2,
    avatar: 'TG',
    status: 'online',
    category: 'Design'
  },
  {
    id: 2,
    name: 'Mobile App API',
    client: 'Reliance Jio',
    lastMessage: 'I have updated the documentation...',
    time: 'Yesterday',
    unread: 0,
    avatar: 'RJ',
    status: 'offline',
    category: 'Development'
  },
  {
    id: 3,
    name: 'Brand Identity',
    client: 'Infosys',
    lastMessage: 'Will the logo be ready by Friday?',
    time: 'Monday',
    unread: 0,
    avatar: 'IN',
    status: 'online',
    category: 'Branding'
  }
]);

const messages = ref({
  1: [
    { id: 101, sender: 'client', text: 'Hi Arjun, how is the progress on the e-commerce redesign?', time: '09:00 AM', status: 'read' },
    { id: 102, sender: 'me', text: 'Hey! We have finished the initial wireframes and started on the high-fidelity mockups.', time: '09:15 AM', status: 'read' },
    { id: 103, sender: 'client', text: 'That sounds good. Can we see them soon?', time: '09:20 AM', status: 'read' },
    { id: 104, sender: 'me', text: 'Absolutely, I plan to share them in our meeting tomorrow.', time: '09:30 AM', status: 'read' },
    { id: 105, sender: 'client', text: 'The new designs look great! Can we start on the dev planning?', time: '10:25 AM', status: 'delivered' },
  ],
  2: [
    { id: 201, sender: 'client', text: 'Did you check the API documentation?', time: 'Yesterday', status: 'read' },
    { id: 202, sender: 'me', text: 'Yes, looking through it now.', time: 'Yesterday', status: 'read' },
  ],
  3: []
});

// --- State ---
const activeProjectId = ref(1);
const searchQuery = ref('');
const newMessage = ref('');
const messageContainer = ref(null);
const pollingInterval = ref(null);
const isTyping = ref(false);

const activeProject = computed(() => projects.value.find(p => p.id === activeProjectId.value));
const currentMessages = computed(() => messages.value[activeProjectId.value] || []);

const filteredProjects = computed(() => {
  if (!searchQuery.value) return projects.value;
  const q = searchQuery.value.toLowerCase();
  return projects.value.filter(p => 
    p.name.toLowerCase().includes(q) || 
    p.client.toLowerCase().includes(q)
  );
});

// --- Actions ---
const scrollToBottom = async () => {
  await nextTick();
  if (messageContainer.value) {
    messageContainer.value.scrollTo({
      top: messageContainer.value.scrollHeight,
      behavior: 'smooth'
    });
  }
};

const sendMessage = () => {
  if (!newMessage.value.trim()) return;
  
  const msg = {
    id: Date.now(),
    sender: 'me',
    text: newMessage.value,
    time: new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' }),
    status: 'sent'
  };
  
  messages.value[activeProjectId.value].push(msg);
  
  // Update last message in project list
  const project = projects.value.find(p => p.id === activeProjectId.value);
  if (project) {
    project.lastMessage = newMessage.value;
    project.time = msg.time;
  }
  
  newMessage.value = '';
  scrollToBottom();

  // Simulate status update
  setTimeout(() => msg.status = 'delivered', 1500);
  setTimeout(() => msg.status = 'read', 3000);
};

// --- Polling Simulation ---
const simulateIncomingMessage = () => {
  // We only simulate if there's an active project to make it visible
  if (!activeProjectId.value) return;

  isTyping.value = true;
  
  setTimeout(() => {
    isTyping.value = false;
    const incoming = {
      id: Date.now(),
      sender: 'client',
      text: "Checking in! Any updates on the latest milestone? 🚀",
      time: new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' }),
      status: 'none'
    };
    
    if (messages.value[activeProjectId.value]) {
      messages.value[activeProjectId.value].push(incoming);
      
      const project = projects.value.find(p => p.id === activeProjectId.value);
      if (project) {
        project.lastMessage = incoming.text;
        project.time = incoming.time;
      }
      scrollToBottom();
    }
  }, 2500);
};

onMounted(() => {
  // Initial scroll to bottom
  setTimeout(() => {
    scrollToBottom();
  }, 100);
  
  // Polling every 10 seconds
  pollingInterval.value = setInterval(() => {
    if (Math.random() < 0.4) {
      simulateIncomingMessage();
    }
  }, 10000);
});

onUnmounted(() => {
  if (pollingInterval.value) {
    clearInterval(pollingInterval.value);
  }
});

const setActiveProject = (id) => {
  activeProjectId.value = id;
  const project = projects.value.find(p => p.id === id);
  if (project) project.unread = 0;
  scrollToBottom();
};
</script>

<template>
  <DashboardLayout>
    <!-- We use a wrapper to ensure the card fits perfectly in the available screen space -->
    <div class="h-[calc(100vh-11rem)] md:h-[calc(100vh-12rem)] min-h-[500px] flex overflow-hidden rounded-3xl border border-[var(--border-color)] bg-[var(--bg-card)] shadow-2xl transition-all duration-500">
      
      <!-- Conversations Sidebar -->
      <div :class="['w-full md:w-80 lg:w-96 border-r border-[var(--border-color)] flex flex-col bg-[var(--bg-card)] transition-all', activeProjectId ? 'hidden md:flex' : 'flex']">
        <!-- Sidebar Header -->
        <div class="p-6 border-b border-[var(--border-color)] flex-shrink-0">
          <h2 class="text-xl font-bold text-[var(--text-main)] mb-4">Messages</h2>
          <div class="relative">
            <Search class="absolute left-3 top-1/2 -translate-y-1/2 h-4 w-4 text-[var(--text-muted)]" />
            <input 
              v-model="searchQuery"
              type="text" 
              placeholder="Search projects..."
              class="w-full bg-[var(--bg-main)]/50 border border-[var(--border-color)] rounded-xl pl-10 pr-4 py-2.5 text-sm focus:ring-2 focus:ring-[var(--accent-color)]/20 focus:border-[var(--accent-color)] outline-none transition-all"
            />
          </div>
        </div>

        <!-- Conversations List - Individually scrollable -->
        <div class="flex-1 overflow-y-auto custom-scrollbar p-2">
          <div 
            v-for="project in filteredProjects" 
            :key="project.id"
            @click="setActiveProject(project.id)"
            :class="[
              'p-4 cursor-pointer rounded-2xl transition-all flex items-center gap-4 mb-2 group relative',
              activeProjectId === project.id 
                ? 'bg-[var(--accent-color)] shadow-lg shadow-[var(--accent-color)]/20' 
                : 'hover:bg-[var(--bg-main)]'
            ]"
          >
            <!-- Avatar with dynamic status -->
            <div class="relative flex-shrink-0">
              <div :class="[
                'h-12 w-12 rounded-xl flex items-center justify-center font-bold text-lg transition-transform group-hover:scale-110',
                activeProjectId === project.id ? 'bg-white text-[var(--accent-color)]' : 'bg-gradient-to-br from-[var(--accent-color)] to-[var(--accent-color)]/60 text-white shadow-lg shadow-[var(--accent-color)]/10'
              ]">
                {{ project.avatar }}
              </div>
              <div 
                v-if="project.status === 'online'"
                class="absolute -bottom-1 -right-1 h-4 w-4 rounded-full border-2 border-white bg-green-500"
              ></div>
            </div>

            <!-- Preview Info -->
            <div class="flex-1 min-w-0">
              <div class="flex items-center justify-between mb-0.5">
                <h4 :class="['font-bold truncate text-sm transition-colors', activeProjectId === project.id ? 'text-white' : 'text-[var(--text-main)]']">
                  {{ project.name }}
                </h4>
                <span :class="['text-[10px] whitespace-nowrap', activeProjectId === project.id ? 'text-white/70' : 'text-[var(--text-muted)]']">
                  {{ project.time }}
                </span>
              </div>
              <div class="flex items-center justify-between">
                <p :class="['text-xs truncate italic pr-2', activeProjectId === project.id ? 'text-white/80' : 'text-[var(--text-muted)]']">
                  {{ project.client }}: {{ project.lastMessage }}
                </p>
                <div 
                  v-if="project.unread > 0" 
                  class="bg-red-500 text-white text-[10px] h-5 w-5 rounded-full flex items-center justify-center font-bold ring-2 ring-white animate-bounce"
                >
                  {{ project.unread }}
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>

      <!-- Chat Area -->
      <div v-if="activeProject" class="flex-1 flex flex-col bg-[var(--bg-card)] relative overflow-hidden h-full">
        
        <!-- Chat Header -->
        <header class="h-20 flex-shrink-0 flex items-center justify-between px-6 border-b border-[var(--border-color)] bg-[var(--bg-card)]/80 backdrop-blur-md z-10">
          <div class="flex items-center gap-4">
            <button @click="activeProjectId = null" class="md:hidden p-2 -ml-2 rounded-lg hover:bg-[var(--bg-main)]">
              <ChevronLeft class="h-6 w-6" />
            </button>
            <div class="flex items-center gap-3">
              <div class="hidden sm:flex h-10 w-10 bg-[var(--bg-main)] rounded-lg items-center justify-center">
                <Hash class="h-5 w-5 text-[var(--accent-color)]" />
              </div>
              <div>
                <h3 class="font-bold text-[var(--text-main)] flex items-center gap-2 text-lg">
                  {{ activeProject.name }}
                  <span class="px-2 py-0.5 rounded-full bg-[var(--accent-color)]/10 text-[var(--accent-color)] text-[10px] font-bold uppercase tracking-wider">
                    {{ activeProject.category }}
                  </span>
                </h3>
                <p class="text-xs text-[var(--text-muted)] font-medium">{{ activeProject.client }} • Managing Project</p>
              </div>
            </div>
          </div>
          <div class="flex items-center gap-3">
            <Button variant="ghost" size="icon" class="rounded-xl">
              <Info class="h-5 w-5 text-[var(--text-muted)]" />
            </Button>
          </div>
        </header>

        <!-- Messages Flow - This is the primary scroll area -->
        <div 
          ref="messageContainer"
          class="flex-1 overflow-y-auto p-6 space-y-6 bg-gradient-to-b from-[var(--bg-main)]/30 to-transparent custom-scrollbar flex flex-col"
          style="min-height: 0;"
        >
          <!-- Flexible spacer to push messages to bottom if there are few -->
          <div class="flex-1"></div>
          
          <TransitionGroup name="list">
            <div v-for="(msg, index) in currentMessages" :key="msg.id">
              <!-- Date Separator -->
              <div v-if="index === 0" class="flex justify-center my-8">
                <span class="px-4 py-1.5 bg-[var(--bg-main)] border border-[var(--border-color)] rounded-full text-[10px] text-[var(--text-muted)] font-bold uppercase tracking-widest shadow-sm">
                  Project Workspace Initiated
                </span>
              </div>

              <!-- Message Bubble -->
              <div :class="['flex w-full mb-8', msg.sender === 'me' ? 'justify-end' : 'justify-start']">
                <div :class="[
                  'group max-w-[80%] md:max-w-[70%] px-6 py-4 transition-all relative',
                  msg.sender === 'me' 
                    ? 'text-right border-r-2 border-[var(--accent-color)] hover:border-r-4' 
                    : 'text-left border-l-2 border-[var(--border-color)] hover:border-l-4'
                ]">
                  <p class="text-[15px] leading-relaxed whitespace-pre-wrap font-semibold text-[var(--text-main)] transition-all">{{ msg.text }}</p>
                  
                  <div :class="['flex items-center gap-1.5 mt-2 opacity-60', msg.sender === 'me' ? 'justify-end' : 'justify-start']">
                    <span class="text-[10px] font-bold">{{ msg.time }}</span>
                    <CheckCheck 
                      v-if="msg.sender === 'me'" 
                      :class="['h-3 w-3', msg.status === 'read' ? 'text-blue-200' : 'text-white/60']" 
                    />
                  </div>
                </div>
              </div>
            </div>
          </TransitionGroup>

          <!-- Typing Indicator -->
          <div v-if="isTyping" class="flex justify-start mb-4 animate-in slide-in-from-left duration-300">
            <div class="bg-transparent border-l-2 border-[var(--border-color)] pl-6 py-3 flex items-center gap-1.5">
              <span class="w-1.5 h-1.5 bg-[var(--accent-color)] rounded-full animate-bounce"></span>
              <span class="w-1.5 h-1.5 bg-[var(--accent-color)] rounded-full animate-bounce [animation-delay:0.2s]"></span>
              <span class="w-1.5 h-1.5 bg-[var(--accent-color)] rounded-full animate-bounce [animation-delay:0.4s]"></span>
            </div>
          </div>
        </div>

        <!-- Message Input Area - Fixed at bottom -->
        <div class="p-4 bg-[var(--bg-card)] border-t border-[var(--border-color)] flex-shrink-0">
          <div class="max-w-5xl mx-auto">
            <form @submit.prevent="sendMessage" class="flex items-center gap-2 bg-[var(--bg-main)]/50 border-2 border-[var(--border-color)] rounded-full px-4 py-2 group hover:bg-[var(--bg-main)] transition-all focus-within:ring-4 focus-within:ring-[var(--accent-color)]/10 focus-within:border-[var(--accent-color)]">
              <!-- Actions -->
              <div class="flex items-center gap-1 flex-shrink-0">
                <button type="button" class="p-2 rounded-full text-[var(--text-muted)] hover:text-[var(--accent-color)] hover:bg-[var(--accent-color)]/5 transition-all">
                  <Paperclip class="h-5 w-5" />
                </button>
                <button type="button" class="p-2 rounded-full text-[var(--text-muted)] hover:text-[var(--accent-color)] hover:bg-[var(--accent-color)]/5 transition-all">
                  <Smile class="h-5 w-5" />
                </button>
              </div>

              <!-- Input - Changed from textarea to input -->
              <input 
                v-model="newMessage"
                type="text"
                placeholder="Message colleagues or clients..."
                class="flex-1 bg-transparent border-none outline-none py-2 text-sm font-medium placeholder:text-[var(--text-muted)]"
              />

              <!-- Send -->
              <button 
                type="submit"
                :disabled="!newMessage.trim()"
                class="h-10 w-10 min-w-[40px] rounded-full bg-[var(--accent-color)] text-white flex items-center justify-center shadow-lg shadow-[var(--accent-color)]/20 hover:scale-105 active:scale-95 transition-all disabled:opacity-30 disabled:scale-100 disabled:shadow-none flex-shrink-0"
              >
                <Send class="h-4 w-4 fill-white" />
              </button>
            </form>
          </div>
        </div>

      </div>

      <!-- No Selection State (Empty) -->
      <div v-else class="flex-1 hidden md:flex flex-col items-center justify-center bg-gradient-to-br from-[var(--bg-main)] to-transparent p-12 text-center">
        <div class="relative mt-8 mb-8">
          <div class="h-32 w-32 bg-white rounded-[2.5rem] shadow-2xl flex items-center justify-center animate-pulse">
            <Send class="h-16 w-16 text-[var(--accent-color)] -rotate-12" />
          </div>
          <div class="absolute -top-4 -right-4 h-12 w-12 bg-[var(--accent-color)] rounded-2xl shadow-lg flex items-center justify-center text-white scale-75 animate-bounce">
            <CheckCheck class="h-6 w-6" />
          </div>
        </div>
        <h3 class="text-3xl font-black text-[var(--text-main)] mt-8 mb-4 tracking-tight uppercase">Your Workspace</h3>
        <p class="text-[var(--text-muted)] max-w-sm text-lg font-medium">
          Select a project conversation to start collaborating with your agency team and clients.
        </p>
        <div class="mt-8 mb-8 flex gap-4">
          <div class="px-6 py-3 rounded-2xl bg-white border border-[var(--border-color)] text-sm font-bold shadow-sm">
            {{ projects.length }} active threads
          </div>
        </div>
      </div>

    </div>
  </DashboardLayout>
</template>

<style scoped>
.custom-scrollbar::-webkit-scrollbar {
  width: 5px;
}
.custom-scrollbar::-webkit-scrollbar-track {
  background: transparent;
}
.custom-scrollbar::-webkit-scrollbar-thumb {
  background: #e2e8f0;
  border-radius: 10px;
}
.custom-scrollbar-hide::-webkit-scrollbar {
  display: none;
}

/* Animations */
.list-enter-active,
.list-leave-active {
  transition: all 0.4s ease;
}
.list-enter-from,
.list-leave-to {
  opacity: 0;
  transform: translateY(20px);
}

.animate-in {
  animation: fadeIn 0.4s ease-out forwards;
}

@keyframes fadeIn {
  from { opacity: 0; transform: translateY(10px); }
  to { opacity: 1; transform: translateY(0); }
}
</style>
