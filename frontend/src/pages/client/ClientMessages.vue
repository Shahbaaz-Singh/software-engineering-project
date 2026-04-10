<script setup>
// CHANGED: entire script rewritten to use real API instead of hardcoded mock data
import { ref, onMounted, watch, computed } from 'vue';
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
import { getMyProjects, getProjectComments, addComment } from '../../services/clientService'; // CHANGED: real API
import { authState } from '../../store/auth';

const route = useRoute();

// CHANGED: conversations loaded from real projects
const conversations = ref([]);
const selectedChat = ref(null);
const messages = ref([]);
const loading = ref(true);

onMounted(async () => {
  try {
    const projects = await getMyProjects();
    conversations.value = projects.map(p => ({
      id: p.project_id,
      name: p.title,
      role: `${p.status} Project`,
      avatar: p.title.split(' ').map(w => w[0]).join('').substring(0, 2).toUpperCase(),
      lastMsg: p.description ? p.description.substring(0, 50) + '...' : 'No messages yet',
      time: new Date(p.created_at).toLocaleDateString(),
      unread: 0,
      isProject: true
    }));
    if (conversations.value.length > 0) {
      const chatName = route.query.chat;
      if (chatName) {
        const found = conversations.value.find(c => c.name.toLowerCase().replace(/\s+/g, '-') === chatName.toLowerCase());
        selectedChat.value = found || conversations.value[0];
      } else {
        selectedChat.value = conversations.value[0];
      }
      await loadMessages(selectedChat.value.id);
    }
  } catch (err) {
    console.error('Failed to load conversations:', err);
  } finally {
    loading.value = false;
  }
});

// CHANGED: load comments from real API for selected project
const loadMessages = async (projectId) => {
  try {
    const commentsData = await getProjectComments(projectId);
    messages.value = (Array.isArray(commentsData) ? commentsData : []).map(c => ({
      id: c.comment_id,
      sender: c.sender ? c.sender.name : 'Unknown',
      role: c.sender ? c.sender.role : '',
      avatar: c.sender ? c.sender.name.split(' ').map(n => n[0]).join('').toUpperCase() : '??',
      content: c.message,
      time: new Date(c.created_at).toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' }),
      isMe: c.sender && c.sender.name === authState.user.name
    }));
  } catch (err) {
    console.error('Failed to load messages:', err);
    messages.value = [];
  }
};

watch(() => selectedChat.value, async (newChat) => {
  if (newChat) await loadMessages(newChat.id);
});

watch(() => route.query.chat, (newChatName) => {
  if (newChatName && conversations.value.length > 0) {
    const chat = conversations.value.find(c => c.name.toLowerCase().replace(/\s+/g, '-') === newChatName.toLowerCase());
    if (chat) selectedChat.value = chat;
  }
});

// CHANGED: send message via real API
const onSendMessage = async (content) => {
  if (!selectedChat.value) return;
  try {
    await addComment(selectedChat.value.id, content);
    messages.value.push({
      id: Date.now(),
      sender: authState.user.name,
      role: 'Client',
      avatar: authState.user.name.split(' ').map(n => n[0]).join('').toUpperCase(),
      content: content,
      time: new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' }),
      isMe: true
    });
  } catch (err) {
    console.error('Failed to send message:', err);
  }
};
</script>

<template>
  <DashboardLayout>
    <div class="h-[calc(100vh-8rem)]">
      <!-- CHANGED: added loading and empty state guards -->
      <div v-if="loading" class="flex items-center justify-center h-full text-[var(--text-muted)] text-sm uppercase tracking-widest">Loading messages...</div>
      <div v-else-if="conversations.length === 0" class="flex items-center justify-center h-full text-[var(--text-muted)] text-sm uppercase tracking-widest">No projects yet. Submit a request to start a conversation.</div>
      <div v-else class="h-full flex flex-col md:flex-row gap-8 items-stretch">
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
                  selectedChat && selectedChat.id === chat.id 
                    ? 'bg-[var(--accent-color)] text-black shadow-[0_20px_40px_rgba(93,238,146,0.15)] scale-[1.02] border-[var(--accent-color)]' 
                    : 'bg-[var(--bg-main)]/40 border-[var(--border-color)]/40 hover:bg-[var(--bg-main)]/80 hover:border-[var(--accent-color)]/30'
                ]"
              >
                <div class="flex items-center gap-5">
                  <div 
                     class="h-12 w-12 rounded-2xl flex items-center justify-center font-black text-xs transition-all shadow-lg"
                     :class="selectedChat && selectedChat.id === chat.id ? 'bg-black text-[var(--accent-color)]' : 'bg-[var(--bg-card)] text-[var(--accent-color)]'"
                  >
                    <Smartphone v-if="chat.isProject" class="h-6 w-6" />
                    <span v-else>{{ chat.avatar }}</span>
                  </div>
                  <div class="flex-1 min-w-0 space-y-1">
                     <div class="flex items-center justify-between">
                       <h3 class="text-[13px] font-black uppercase tracking-tight truncate">{{ chat.name }}</h3>
                       <span class="text-[9px] font-bold uppercase opacity-60">{{ chat.time }}</span>
                     </div>
                     <p class="text-[10px] font-bold uppercase tracking-widest opacity-80 mb-1" :class="selectedChat && selectedChat.id === chat.id ? 'text-black' : 'text-[var(--accent-color)]'">
                       {{ chat.role }}
                     </p>
                     <p class="text-[11px] truncate opacity-70 italic font-medium" :class="selectedChat && selectedChat.id === chat.id ? 'text-black' : 'text-[var(--text-muted)]'">
                       {{ chat.lastMsg }}
                     </p>
                  </div>
                  <div v-if="chat.unread > 0" class="h-6 w-6 rounded-full flex items-center justify-center text-[10px] font-black shadow-lg" :class="selectedChat && selectedChat.id === chat.id ? 'bg-black text-[var(--accent-color)]' : 'bg-[var(--accent-color)] text-black'">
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
            v-if="selectedChat"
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
