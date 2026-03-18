<script setup>
import { ref, onMounted, watch } from 'vue';
import { useRoute } from 'vue-router';
import { 
  Search, 
  Users, 
  MessageSquare, 
  ChevronRight,
  Shield,
  Smartphone
} from 'lucide-vue-next';
import { Card, Avatar, Button } from '../../components/ui';
import DashboardLayout from '../../components/layout/DashboardLayout.vue';
import ChatBox from '../../components/chat/ChatBox.vue';
import { clientMessages } from '../../data/clientMock.js';

const conversations = [
  { 
    id: 1, 
    name: 'Project Square', 
    role: 'Active Project Channel', 
    avatar: 'PS', 
    lastMsg: "I've just uploaded the latest drafts.", 
    time: '12:35 PM', 
    unread: 2,
    isProject: true
  },
  { 
    id: 2, 
    name: 'Arjun Sharma', 
    role: 'Agency Manager', 
    avatar: 'AS', 
    lastMsg: "Let's schedule a call for tomorrow.", 
    time: 'Yesterday', 
    unread: 0,
    isProject: false
  },
  { 
    id: 3, 
    name: 'Sarah Miller', 
    role: 'Lead Designer', 
    avatar: 'SM', 
    lastMsg: "The revisions are ready for review.", 
    time: 'Mon', 
    unread: 0,
    isProject: false
  }
];

const route = useRoute();
const selectedChat = ref(conversations[0]);
const messages = ref(clientMessages);

onMounted(() => {
  const chatName = route.query.chat;
  if (chatName) {
    const chat = conversations.find(c => c.name.toLowerCase().replace(/\s+/g, '-') === chatName.toLowerCase());
    if (chat) {
      selectedChat.value = chat;
    }
  }
});

watch(() => route.query.chat, (newChatName) => {
  if (newChatName) {
    const chat = conversations.find(c => c.name.toLowerCase().replace(/\s+/g, '-') === newChatName.toLowerCase());
    if (chat) {
      selectedChat.value = chat;
    }
  }
});

const onSendMessage = (content) => {
  messages.value.push({
    id: Date.now(),
    sender: 'Client (You)',
    role: 'Client',
    avatar: 'CL',
    text: content,
    time: new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' }),
    isMe: true
  });
};
</script>

<template>
  <DashboardLayout>
    <div class="h-[calc(100vh-8rem)]">
      <div class="h-full flex flex-col md:flex-row gap-8 items-stretch">
        <!-- Sidebar -->
        <div class="w-full md:w-[24rem] flex flex-col h-full space-y-6 group min-w-0 flex-shrink-0">
          <div class="space-y-4">
            <h1 class="text-6xl font-black text-[var(--text-main)] tracking-tighter uppercase italic leading-none">
              MESSAGES<span class="text-[var(--accent-color)] stroke-text">.CHAT</span>
            </h1>
            <div class="relative">
              <Search class="absolute left-6 top-1/2 -translate-y-1/2 h-5 w-5 text-[var(--text-muted)] group-focus-within:text-[var(--accent-color)] transition-colors" />
              <input 
                type="text" 
                placeholder="SEARCH CHANNELS..." 
                class="w-full bg-[var(--bg-card)]/40 border border-[var(--border-color)]/60 rounded-[1.5rem] py-5 pl-16 pr-6 text-sm font-bold text-[var(--text-main)] placeholder-[var(--text-muted)] focus:outline-none focus:ring-2 focus:ring-[var(--accent-color)] transition-all uppercase tracking-widest"
              />
            </div>
          </div>

          <Card class="flex-1 bg-[var(--bg-card)]/30 border-2 border-[var(--border-color)] border-solid rounded-[3rem] overflow-hidden backdrop-blur-xl">
            <div class="p-4 overflow-y-auto h-full space-y-3 custom-scrollbar">
              <div 
                v-for="chat in conversations" 
                :key="chat.id"
                @click="selectedChat = chat"
                class="p-5 rounded-[2rem] cursor-pointer transition-all duration-500 relative group/item border border-transparent"
                :class="[
                  selectedChat.id === chat.id 
                    ? 'bg-[var(--accent-color)] text-black shadow-[0_20px_40px_rgba(93,238,146,0.15)] scale-[1.02] border-[var(--accent-color)]' 
                    : 'bg-[var(--bg-main)]/40 border-[var(--border-color)]/40 hover:bg-[var(--bg-main)]/80 hover:border-[var(--accent-color)]/30'
                ]"
              >
                <div class="flex items-center gap-5">
                  <div 
                     class="h-12 w-12 rounded-2xl flex items-center justify-center font-black text-xs transition-all shadow-lg"
                     :class="selectedChat.id === chat.id ? 'bg-black text-[var(--accent-color)]' : 'bg-[var(--bg-card)] text-[var(--accent-color)]'"
                  >
                    <Smartphone v-if="chat.isProject" class="h-6 w-6" />
                    <span v-else>{{ chat.avatar }}</span>
                  </div>
                  <div class="flex-1 min-w-0 space-y-1">
                     <div class="flex items-center justify-between">
                       <h3 class="text-[13px] font-black uppercase tracking-tight truncate">{{ chat.name }}</h3>
                       <span class="text-[9px] font-bold uppercase opacity-60">{{ chat.time }}</span>
                     </div>
                     <p class="text-[10px] font-bold uppercase tracking-widest opacity-80 mb-1" :class="selectedChat.id === chat.id ? 'text-black' : 'text-[var(--accent-color)]'">
                       {{ chat.role }}
                     </p>
                     <p class="text-[11px] truncate opacity-70 italic font-medium" :class="selectedChat.id === chat.id ? 'text-black' : 'text-[var(--text-muted)]'">
                       {{ chat.lastMsg }}
                     </p>
                  </div>
                  <div v-if="chat.unread > 0" class="h-6 w-6 rounded-full flex items-center justify-center text-[10px] font-black shadow-lg" :class="selectedChat.id === chat.id ? 'bg-black text-[var(--accent-color)]' : 'bg-[var(--accent-color)] text-black'">
                    {{ chat.unread }}
                  </div>
                </div>
              </div>
            </div>
          </Card>
        </div>

        <!-- Chat Area -->
        <div class="flex-1 flex flex-col animate-fade-in relative top-24 h-full">
          <ChatBox 
            :key="selectedChat.id"
            :channel-name="selectedChat.name"
            :messages="messages"
            @send="onSendMessage"
            class="h-full rounded-[3rem] shadow-2xl border-2 border-[var(--border-color)]/60"
          />
          
          <!-- Decorative Elements -->
          <div class="absolute -top-10 -right-10 h-40 w-40 bg-[var(--accent-color)] opacity-5 blur-[100px] -z-10 animate-pulse"></div>
          <div class="absolute -bottom-10 -left-10 h-40 w-40 bg-blue-500 opacity-5 blur-[100px] -z-10 animate-pulse"></div>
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

.scale-102 {
  transform: scale(1.02);
}

@keyframes fade-in {
  from { opacity: 0; transform: translateX(20px); }
  to { opacity: 1; transform: translateX(0); }
}

.animate-fade-in {
  animation: fade-in 0.6s cubic-bezier(0.23, 1, 0.32, 1) forwards;
}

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
.custom-scrollbar::-webkit-scrollbar-thumb:hover {
  background: var(--accent-color);
}
</style>
