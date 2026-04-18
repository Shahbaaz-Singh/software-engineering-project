<script setup>
import { ref } from 'vue';
import { Send, Paperclip, MoreVertical, Smartphone, Shield } from 'lucide-vue-next';
import MessageBubble from './MessageBubble.vue';
import ChatInput from './ChatInput.vue';
import { authState } from '../../store/auth';

const props = defineProps({
  channelName: {
    type: String,
    default: ''
  },
  messages: Array,
  isRestricted: {
    type: Boolean,
    default: false
  }
});

const emit = defineEmits(['send']);

const onSendMessage = (content) => {
  emit('send', content);
};
</script>

<template>
  <div class="flex flex-col h-[600px] bg-[var(--bg-card)] rounded-[2.5rem] border border-[var(--border-color)] overflow-hidden">
    <!-- Header -->
    <div class="p-6 border-b border-[var(--border-color)] flex items-center justify-between bg-[var(--bg-main)]/30 backdrop-blur-sm">
      <div class="flex items-center gap-4">
        <div class="h-12 w-12 rounded-2xl bg-[var(--accent-color)]/10 flex items-center justify-center text-[var(--accent-color)]">
          <Smartphone v-if="channelName.includes('Client')" class="h-6 w-6" />
          <Shield v-else class="h-6 w-6" />
        </div>
        <div>
          <h3 class="font-black text-[var(--text-main)] tracking-tight uppercase text-sm">{{ channelName }}</h3>
          <div class="flex items-center gap-1.5">
            <span class="h-2 w-2 rounded-full bg-[#5DEE92] shadow-[0_0_8px_#5DEE92]"></span>
            <span class="text-[10px] font-bold text-[var(--text-muted)] uppercase tracking-wider">Online</span>
          </div>
        </div>
      </div>
      <button class="p-2 text-[var(--text-muted)] hover:text-[var(--text-main)] transition-colors">
        <MoreVertical class="h-5 w-5" />
      </button>
    </div>

    <!-- Messages Area -->
    <div class="flex-1 overflow-y-auto p-6 space-y-6 scroll-smooth bg-[url('https://www.transparenttextures.com/patterns/carbon-fibre.png')] bg-fixed opacity-90">
      <div v-if="isRestricted" class="flex flex-col items-center justify-center h-full text-center space-y-4">
        <div class="h-16 w-16 rounded-full bg-amber-500/10 flex items-center justify-center text-amber-500">
          <Shield class="h-8 w-8" />
        </div>
        <div>
          <h4 class="font-bold text-[var(--text-main)]">Restricted Access</h4>
          <p class="text-xs text-[var(--text-muted)] max-w-[200px] mx-auto">Freelancers are not permitted to communicate directly with clients.</p>
        </div>
      </div>
      
      <template v-else>
        <MessageBubble
          v-for="msg in messages"
          :key="msg.id"
          :message="msg"
          :is-me="msg.sender === authState.user.name"
        />
      </template>
    </div>

    <!-- Input Area -->
    <div class="p-6 bg-[var(--bg-main)]/50 border-t border-[var(--border-color)]">
      <ChatInput 
        :disabled="isRestricted" 
        :placeholder="isRestricted ? 'You cannot send messages here' : 'Type your message...'"
        @send="onSendMessage" 
      />
    </div>
  </div>
</template>
