<script setup>
import { ref } from 'vue'

const email = ref('')
const password = ref('')
const showPassword = ref(false)
const emit = defineEmits(['toggle-signup', 'login'])

const handleLogin = () => {
  console.log('Logging in with:', email.value, password.value)
  emit('login', { email: email.value, password: password.value })
}
</script>

<template>
  <div class="min-h-screen w-full flex items-center justify-center bg-cover bg-center bg-no-repeat relative px-4" style="background-image: url('/bg.png')">
    <!-- Overlay for better readability -->
    <div class="absolute inset-0 bg-black/40 backdrop-blur-[2px]"></div>
    
    <div class="w-full max-w-md p-8! glass rounded-3xl neon-glow transition-all duration-300 hover:scale-[1.01] relative z-10">
    <div class="mb-10! text-center">
      <div class="inline-flex items-center justify-center w-16 h-16 mb-4! rounded-2xl bg-green-500/20 neon-border">
        <svg xmlns="http://www.w3.org/2000/svg" class="w-8 h-8 text-green-400" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M15 3h4a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2h-4"/><polyline points="10 17 15 12 10 7"/><line x1="15" y1="12" x2="3" y2="12"/></svg>
      </div>
      <h1 class="text-4xl font-black tracking-tight text-white mb-2!">Welcome Back</h1>
      <p class="text-gray-400 font-medium">Log in to your account to continue</p>
    </div>

    <form @submit.prevent="handleLogin" class="space-y-6!">
      <div class="space-y-2!">
        <label class="text-sm font-semibold text-gray-300 ml-1!">Email Address</label>
        <div class="relative group">
          <input 
            v-model="email"
            type="email" 
            placeholder="name@example.com"
            class="w-full px-5! py-4! mt-2! bg-white/5 border border-white/10 rounded-2xl text-white placeholder-gray-500 focus:outline-none focus:border-green-500/50 focus:ring-4 focus:ring-green-500/10 transition-all group-hover:bg-white/10"
            required
          />
          <div class="absolute inset-y-0 right-4 flex items-center pointer-events-none opacity-50">
            <svg xmlns="http://www.w3.org/2000/svg" class="w-5 h-5" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 4h16c1.1 0 2 .9 2 2v12c0 1.1-.9 2-2 2H4c-1.1 0-2-.9-2-2V6c0-1.1.9-2 2-2z"/><polyline points="22,6 12,13 2,6"/></svg>
          </div>
        </div>
      </div>

      <div class="space-y-2!">
        <div class="flex items-center justify-between ml-1!">
          <label class="text-sm font-semibold text-gray-300">Password</label>
          <a href="#" class="text-xs font-bold text-green-400 hover:text-green-300 transition-colors uppercase tracking-wider">Forgot?</a>
        </div>
        <div class="relative group">
          <input 
            v-model="password"
            :type="showPassword ? 'text' : 'password'" 
            placeholder="••••••••"
            class="w-full px-5! py-4! bg-white/5 border border-white/10 rounded-2xl text-white placeholder-gray-500 focus:outline-none focus:border-green-500/50 focus:ring-4 focus:ring-green-500/10 transition-all group-hover:bg-white/10"
            required
          />
          <button 
            type="button"
            @click="showPassword = !showPassword"
            class="absolute inset-y-0 right-4 flex items-center text-gray-400 hover:text-green-400 transition-colors hover:cursor-pointer"
          >
            <svg v-if="!showPassword" xmlns="http://www.w3.org/2000/svg" class="w-5 h-5" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M1 12s4-8 11-8 11 8 11 8-4 8-11 8-11-8-11-8z"/><circle cx="12" cy="12" r="3"/></svg>
            <svg v-else xmlns="http://www.w3.org/2000/svg" class="w-5 h-5" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M17.94 17.94A10.07 10.07 0 0 1 12 20c-7 0-11-8-11-8a18.45 18.45 0 0 1 5.06-5.94M9.9 4.24A9.12 9.12 0 0 1 12 4c7 0 11 8 11 8a18.5 18.5 0 0 1-2.16 3.19m-6.72-1.07a3 3 0 1 1-4.24-4.24"/><line x1="1" y1="1" x2="23" y2="23"/></svg>
          </button>
        </div>
      </div>

      <button 
        type="submit"
        class="w-full py-4! bg-green-500 hover:bg-green-400 text-black font-bold rounded-2xl shadow-[0_0_20px_rgba(34,197,94,0.3)] hover:shadow-[0_0_25px_rgba(34,197,94,0.5)] transform active:scale-95 transition-all duration-200 hover:cursor-pointer"
      >
        Sign In
      </button>
    </form>

  <router-link to="/signup">
    <p class="mt-8 text-center text-gray-400 text-sm font-medium">
      Don't have an account? 
      <button class="text-green-400 font-bold hover:underline underline-offset-4 ml-1 hover:cursor-pointer">Join the revolution</button>
    </p>
  </router-link>
  </div>
  </div>
</template>
