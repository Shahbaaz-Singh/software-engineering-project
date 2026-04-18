<script setup>
import { ref } from 'vue'
import { registerUser, authState } from '../store/auth'
import { User, Mail, Lock, ShieldCheck, UserPlus, AlertCircle, CheckCircle2 } from 'lucide-vue-next'

const name = ref('')
const email = ref('')
const password = ref('')
const confirmPassword = ref('')
const role = ref('')
const message = ref('')
const error = ref('')

const handleSignup = async () => {
  message.value = ''
  error.value = ''

  if (password.value !== confirmPassword.value) {
    error.value = 'Passwords do not match'
    return
  }
  
  const res = await registerUser({
    name: name.value,
    email: email.value,
    password: password.value,
    role: role.value
  })
  
  if (res.success) {
    message.value = 'User created successfully!'
    name.value = ''
    email.value = ''
    password.value = ''
    confirmPassword.value = ''
    role.value = ''
  } else {
    error.value = res.error || 'Failed to create user'
  }
}
</script>

<template>
  <div class="max-w-3xl bg-[var(--bg-card)] border border-[var(--border-color)] rounded-[2rem] p-8 md:p-10 shadow-xl">
    
    <!-- Status Messages -->
    <div v-if="error" class="mb-6 p-4 bg-rose-500/10 border border-rose-500/20 rounded-2xl flex items-center gap-3 text-rose-500 font-medium">
      <AlertCircle class="w-5 h-5 flex-shrink-0" />
      <span class="text-sm font-bold">{{ error }}</span>
    </div>
    <div v-if="message" class="mb-6 p-4 bg-[#5DEE92]/10 border border-[#5DEE92]/20 rounded-2xl flex items-center gap-3 text-[#5DEE92] font-medium">
      <CheckCircle2 class="w-5 h-5 text-[#5DEE92] flex-shrink-0" />
      <span class="text-sm font-bold">{{ message }}</span>
    </div>

    <!-- Form -->
    <form @submit.prevent="handleSignup" class="space-y-6">
      <div class="grid grid-cols-1 md:grid-cols-2 gap-6">
        
        <!-- Full Name -->
        <div class="space-y-2">
          <label class="text-xs font-bold text-[var(--text-muted)] uppercase tracking-widest pl-1">Full Name</label>
          <div class="relative">
            <div class="absolute inset-y-0 left-0 pl-4 flex items-center pointer-events-none text-slate-400">
              <User class="w-5 h-5 text-[var(--text-muted)]" />
            </div>
            <input 
              v-model="name"
              type="text" 
              placeholder="Full Name"
              class="w-full pl-12 pr-5 py-4 bg-[var(--bg-main)] border border-[var(--border-color)] rounded-2xl text-[var(--text-main)] text-sm placeholder:text-[var(--text-muted)] focus:outline-none focus:border-[var(--accent-color)] focus:ring-4 focus:ring-[var(--accent-color)]/10 transition-all font-medium"
              required
            />
          </div>
        </div>

        <!-- Email Address -->
        <div class="space-y-2">
          <label class="text-xs font-bold text-[var(--text-muted)] uppercase tracking-widest pl-1">Email Address</label>
          <div class="relative">
            <div class="absolute inset-y-0 left-0 pl-4 flex items-center pointer-events-none text-slate-400">
              <Mail class="w-5 h-5 text-[var(--text-muted)]" />
            </div>
            <input 
              v-model="email"
              type="email" 
              placeholder="name@company.com"
              class="w-full pl-12 pr-5 py-4 bg-[var(--bg-main)] border border-[var(--border-color)] rounded-2xl text-[var(--text-main)] text-sm placeholder:text-[var(--text-muted)] focus:outline-none focus:border-[var(--accent-color)] focus:ring-4 focus:ring-[var(--accent-color)]/10 transition-all font-medium"
              required
            />
          </div>
        </div>
      </div>

      <div class="grid grid-cols-1 md:grid-cols-2 gap-6">
        <!-- Password -->
        <div class="space-y-2">
          <label class="text-xs font-bold text-[var(--text-muted)] uppercase tracking-widest pl-1">Generated Pin</label>
          <div class="relative">
            <div class="absolute inset-y-0 left-0 pl-4 flex items-center pointer-events-none text-slate-400">
              <Lock class="w-5 h-5 text-[var(--text-muted)]" />
            </div>
            <input 
              v-model="password"
              type="password" 
              placeholder="••••••••"
              class="w-full pl-12 pr-5 py-4 bg-[var(--bg-main)] border border-[var(--border-color)] rounded-2xl text-[var(--text-main)] text-sm placeholder:text-[var(--text-muted)] focus:outline-none focus:border-[var(--accent-color)] focus:ring-4 focus:ring-[var(--accent-color)]/10 transition-all font-medium"
              required
            />
          </div>
        </div>

        <!-- Confirm Password -->
        <div class="space-y-2">
          <label class="text-xs font-bold text-[var(--text-muted)] uppercase tracking-widest pl-1">Confirm Pin</label>
          <div class="relative">
            <div class="absolute inset-y-0 left-0 pl-4 flex items-center pointer-events-none text-slate-400">
              <ShieldCheck class="w-5 h-5 text-[var(--text-muted)]" />
            </div>
            <input 
              v-model="confirmPassword"
              type="password" 
              placeholder="••••••••"
              class="w-full pl-12 pr-5 py-4 bg-[var(--bg-main)] border border-[var(--border-color)] rounded-2xl text-[var(--text-main)] text-sm placeholder:text-[var(--text-muted)] focus:outline-none focus:border-[var(--accent-color)] focus:ring-4 focus:ring-[var(--accent-color)]/10 transition-all font-medium"
              required
            />
          </div>
        </div>
      </div>

      <!-- Role Selection -->
      <div class="space-y-2 pt-2">
        <label class="text-xs font-bold text-[var(--text-muted)] uppercase tracking-widest pl-1">Access Role</label>
        <select 
          v-model="role"
          class="w-full px-5 py-4 bg-[var(--bg-main)] border border-[var(--border-color)] rounded-2xl text-[var(--text-main)] text-sm focus:outline-none focus:border-[var(--accent-color)] focus:ring-4 focus:ring-[var(--accent-color)]/10 transition-all font-bold cursor-pointer"
          required
        >
          <option value="" disabled selected>Select an assignment role</option>
          <option v-if="authState.user.role === 'ceo'" value="Manager">Manager</option>
          <option value="Employee">Internal Employee</option>
          <option value="Freelancer">External Freelancer</option>
          <option value="Client">Client</option>
        </select>
      </div>

      <!-- Action Button -->
      <div class="pt-6">
        <button 
          type="submit"
          class="flex items-center justify-center gap-2 w-full sm:w-auto px-8 py-4 bg-[var(--accent-color)] hover:bg-[var(--accent-color)]/90 text-white border border-[var(--accent-color)] dark:text-black font-black rounded-2xl shadow-xl shadow-[var(--accent-color)]/20 transform active:scale-[0.98] transition-all duration-300 uppercase tracking-widest text-xs"
        >
          <UserPlus class="w-5 h-5" />
          Create Account
        </button>
      </div>
    </form>
  </div>
</template>
