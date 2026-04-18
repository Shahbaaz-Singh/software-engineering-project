<script setup>
import { ref, computed, onMounted, watch } from 'vue';
import { getMyProjects, getCommentsByProject, sendProjectComment } from "../../services/employeeService";
import DashboardLayout from '../../components/layout/DashboardLayout.vue';
import ChatBox from '../../components/chat/ChatBox.vue';
import Card from '../../components/ui/Card.vue';
import { MessageSquare, Users, Shield, Smartphone, Search } from 'lucide-vue-next';
import { authState } from '../../store/auth';

const selectedChat = ref(null);
const isFreelancer = computed(() => authState.user.role === 'freelancer');

const conversations = ref([]);
const loading = ref(true);

onMounted(async () => {
  try {
    loading.value = true;
    const projects = await getMyProjects();
    conversations.value = projects.map(p => ({
      id: p.project_id,
      name: p.title,
      type: 'manager',
      lastMsg: '',
      time: '',
      unread: 0
    }));
    if (conversations.value.length) {
      selectedChat.value = conversations.value[0].id;
      await loadMessages(conversations.value[0].id);
    } else {
      selectedChat.value = null;
    }
  } catch (err) {
    console.error("Failed to load conversations:", err);
  } finally {
    loading.value = false;
  }
});

const loadMessages = async (projectId) => {
  try {
    const data = await getCommentsByProject(projectId);
    messages.value = data.map(c => ({
      id: c.comment_id,
      sender: c.sender.name,
      role: c.sender.role,
      message: c.message || '',
      time: new Date(c.created_at).toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' })
    }));
  } catch (err) {
    console.error(err);
  }
};

watch(selectedChat, async (newId) => {
  if (newId) await loadMessages(newId);
});

const filteredConversations = computed(() => {
  if (isFreelancer.value) {
    return conversations.value.filter(c => c.type === 'manager');
  }
  return conversations.value;
});

// ✅ REAL messages (API)
const messages = ref([]);

// ✅ SEND message (API)
const handleSendMessage = async (content) => {
  try {
    await sendProjectComment(selectedChat.value, content);

    messages.value.push({
      id: Date.now(),
      sender: authState.user.name,
      role: authState.user.role,
      message: content,
      time: new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' })
    });

  } catch (err) {
    console.error(err);
  }
};
</script>

<template>
  <DashboardLayout>
    <div v-if="loading" class="flex items-center justify-center min-h-[60vh]">
      <div class="h-12 w-12 border-4 border-[var(--accent-color)]/20 border-t-[var(--accent-color)] rounded-full animate-spin"></div>
    </div>
    <div v-else-if="conversations.length === 0" class="flex flex-col items-center justify-center min-h-[60vh] text-center p-8 bg-[var(--bg-card)] rounded-[3rem] border border-dashed border-[var(--border-color)]">
      <div class="h-20 w-20 rounded-full bg-[var(--bg-main)] flex items-center justify-center mb-6">
        <MessageSquare class="h-10 w-10 text-[var(--text-muted)] opacity-20" />
      </div>
      <h2 class="text-2xl font-black text-[var(--text-main)] uppercase tracking-tight">No Conversations Yet</h2>
      <p class="text-[var(--text-muted)] max-w-md mx-auto mt-2 font-medium">You haven't been assigned to any project teams yet. When you are assigned to a project, the manager chat will appear here.</p>
    </div>
    <div v-else class="h-[calc(100vh-140px)] flex flex-col space-y-6">
      <!-- Header -->
      <div class="flex items-center justify-between">
        <div>
          <h1 class="text-3xl font-black text-[var(--text-main)] tracking-tight flex items-center gap-3">
            <MessageSquare class="h-8 w-8 text-[var(--accent-color)]" />
            Communications
          </h1>
          <p class="text-[var(--text-muted)] font-medium">Connect with your team and clients in real-time.</p>
        </div>
      </div>

      <div class="flex-1 flex gap-8 min-h-0">
        <!-- Sidebar -->
        <div class="w-80 flex flex-col gap-4">
          <div class="relative group">
            <Search class="absolute left-3 top-1/2 -translate-y-1/2 h-4 w-4 text-[var(--text-muted)] group-focus-within:text-[var(--accent-color)]" />
            <input 
              type="text" 
              placeholder="Search chats..." 
              class="w-full pl-10 pr-4 py-3 bg-[var(--bg-card)] border border-[var(--border-color)] rounded-2xl text-xs focus:outline-none focus:ring-2 focus:ring-[var(--accent-color)]/20 focus:border-[var(--accent-color)] transition-all"
            />
          </div>

          <div class="flex-1 overflow-y-auto space-y-2 pr-2 custom-scrollbar">
            <button 
              v-for="chat in filteredConversations" 
              :key="chat.id"
              @click="selectedChat = chat.id"
              class="w-full p-4 rounded-3xl border transition-all text-left flex items-start gap-3 group"
              :class="selectedChat === chat.id 
                ? 'bg-[var(--accent-color)] border-[var(--accent-color)] text-white shadow-lg shadow-[var(--accent-color)]/20' 
                : 'bg-[var(--bg-card)] border-[var(--border-color)] text-[var(--text-main)] hover:border-[var(--accent-color)]/50'"
            >
              <div class="h-10 w-10 rounded-xl bg-white/20 flex items-center justify-center relative flex-shrink-0">
                <Shield v-if="chat.type === 'manager'" class="h-5 w-5" />
                <Smartphone v-else class="h-5 w-5" />
                <span v-if="chat.unread > 0 && selectedChat !== chat.id" class="absolute -top-1 -right-1 h-4 w-4 bg-red-500 text-white text-[8px] font-black rounded-full flex items-center justify-center border-2 border-[var(--bg-card)]">
                  {{ chat.unread }}
                </span>
              </div>
              
              <div class="flex-1 min-w-0">
                <div class="flex items-center justify-between mb-0.5">
                  <h4 class="text-xs font-black uppercase tracking-tight truncate">{{ chat.name }}</h4>
                  <span class="text-[8px] font-bold" :class="selectedChat === chat.id ? 'text-white/70' : 'text-[var(--text-muted)]'">{{ chat.time }}</span>
                </div>
                <p class="text-[10px] font-medium truncate opacity-70">{{ chat.lastMsg }}</p>
              </div>
            </button>
          </div>
        </div>

        <!-- Chat -->
        <div class="flex-1 flex flex-col min-w-0">
          <ChatBox 
            v-if="selectedChat && filteredConversations.find(c => c.id === selectedChat)"
            :channel-name="filteredConversations.find(c => c.id === selectedChat)?.name" 
            :messages="messages"
            @send="handleSendMessage"
            class="h-full flex-1"
          />
          <div v-else class="flex-1 flex flex-col items-center justify-center bg-[var(--bg-card)] rounded-[3rem] border border-[var(--border-color)] text-center p-8 border-dashed">
            <div class="h-20 w-20 rounded-full bg-[var(--bg-main)] flex items-center justify-center mb-4">
              <MessageSquare class="h-10 w-10 text-[var(--text-muted)] opacity-20" />
            </div>
            <h3 class="font-black text-[var(--text-main)] uppercase tracking-widest">Select a Conversation</h3>
            <p class="text-xs text-[var(--text-muted)] mt-2">Pick a chat from the left to start messaging.</p>
          </div>
        </div>
      </div>
    </div>
  </DashboardLayout>
</template>