<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { registerUser } from '../store/auth'

const router = useRouter()
const name = ref('')
const email = ref('')
const password = ref('')
const confirmPassword = ref('')
const showPassword = ref(false)
const showConfirmPassword = ref(false)

const handleSignup = () => {
  if (password.value !== confirmPassword.value) {
    alert('Passwords do not match')
    return
  }
  
  // Register the user in dummy storage
  registerUser({
    name: name.value,
    email: email.value,
    password: password.value
  })
  
  alert('Account created successfully! You can now sign in.')
  router.push('/login')
}
</script>

<template>
  <div class="min-h-screen w-full flex items-center justify-center bg-cover bg-center bg-no-repeat relative px-4" style="background-image: url('/bg.png')">
    <!-- Overlay for better readability -->
    <div class="absolute inset-0 bg-black/40 backdrop-blur-[2px]"></div>

    <div class="w-full max-w-lg p-8! glass rounded-3xl neon-glow transition-all duration-300 hover:scale-[1.01] relative z-10">
    <div class="mb-4! text-center">
      <div class="inline-flex items-center justify-center w-16 h-16 mb-4! rounded-2xl bg-green-500/20 neon-border">
        <svg xmlns="http://www.w3.org/2000/svg" class="w-8 h-8 text-green-400" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M16 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2"/><circle cx="8.5" cy="7" r="4"/><line x1="20" y1="8" x2="20" y2="14"/><line x1="23" y1="11" x2="17" y2="11"/></svg>
      </div>
      <h1 class="text-3xl font-black tracking-tight text-white mb-2!">Create Account</h1>
      <p class="text-gray-400 font-medium">Join our community of future-builders</p>
    </div>

    <form @submit.prevent="handleSignup" class="space-y-2!">
      <div class="space-y-2!">
        <label class="text-sm font-semibold text-gray-300 ml-1!">Full Name</label>
        <input 
          v-model="name"
          type="text" 
          placeholder="Arjun Sharma"
          class="w-full px-5! py-4! bg-white/5 border border-white/10 rounded-2xl text-white placeholder-gray-500 focus:outline-none focus:border-green-500/50 focus:ring-4 focus:ring-green-500/10 transition-all hover:bg-white/10"
          required
        />
      </div>

      <div class="space-y-2!">
        <label class="text-sm font-semibold text-gray-300 ml-1!">Email Address</label>
        <input 
          v-model="email"
          type="email" 
          placeholder="name@example.com"
          class="w-full px-5! py-4! bg-white/5 border border-white/10 rounded-2xl text-white placeholder-gray-500 focus:outline-none focus:border-green-500/50 focus:ring-4 focus:ring-green-500/10 transition-all hover:bg-white/10"
          required
        />
      </div>

      <div class="grid grid-cols-1 md:grid-cols-2 gap-5!">
        <div class="space-y-2!">
          <label class="text-sm font-semibold text-gray-300 ml-1!">Password</label>
          <div class="relative group">
            <input 
              v-model="password"
              :type="showPassword ? 'text' : 'password'" 
              placeholder="••••••••"
              class="w-full px-5! py-4! bg-white/5 border border-white/10 rounded-2xl text-white placeholder-gray-500 focus:outline-none focus:border-green-500/50 focus:ring-4 focus:ring-green-500/10 transition-all hover:bg-white/10"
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
        <div class="space-y-2!">
          <label class="text-sm font-semibold text-gray-300 ml-1!">Confirm</label>
          <div class="relative group">
            <input 
              v-model="confirmPassword"
              :type="showConfirmPassword ? 'text' : 'password'" 
              placeholder="••••••••"
              class="w-full px-5! py-4! bg-white/5 border border-white/10 rounded-2xl text-white placeholder-gray-500 focus:outline-none focus:border-green-500/50 focus:ring-4 focus:ring-green-500/10 transition-all hover:bg-white/10"
              required
            />
            <button 
              type="button"
              @click="showConfirmPassword = !showConfirmPassword"
              class="absolute inset-y-0 right-4 flex items-center text-gray-400 hover:text-green-400 transition-colors hover:cursor-pointer"
            >
              <svg v-if="!showConfirmPassword" xmlns="http://www.w3.org/2000/svg" class="w-5 h-5" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M1 12s4-8 11-8 11 8 11 8-4 8-11 8-11-8-11-8z"/><circle cx="12" cy="12" r="3"/></svg>
              <svg v-else xmlns="http://www.w3.org/2000/svg" class="w-5 h-5" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M17.94 17.94A10.07 10.07 0 0 1 12 20c-7 0-11-8-11-8a18.45 18.45 0 0 1 5.06-5.94M9.9 4.24A9.12 9.12 0 0 1 12 4c7 0 11 8 11 8a18.5 18.5 0 0 1-2.16 3.19m-6.72-1.07a3 3 0 1 1-4.24-4.24"/><line x1="1" y1="1" x2="23" y2="23"/></svg>
            </button>
          </div>
        </div>
      </div>

      <div class="flex items-center space-x-3 ml-1 py-2">
        <input type="checkbox" id="terms" class="w-5 h-5 rounded border-white/10 bg-white/5 text-green-500 focus:ring-green-500/20" required>
        <label for="terms" class="text-xs text-gray-400 font-medium">I agree to the <a href="#" class="text-green-400 hover:underline">Terms</a> and <a href="#" class="text-green-400 hover:underline">Privacy Policy</a></label>
      </div>

      <button 
        type="submit"
        class="w-full py-4! bg-green-500 hover:bg-green-400 text-black font-bold rounded-2xl shadow-[0_0_20px_rgba(34,197,94,0.3)] hover:shadow-[0_0_25px_rgba(34,197,94,0.5)] transform active:scale-95 transition-all duration-200 hover:cursor-pointer"
      >
        Sign Up Now
      </button>
    </form>

    <router-link to="/login">
      <p class="mt-8 text-center text-gray-400 text-sm font-medium">
        Already a member? 
        <button class="text-green-400 font-bold hover:underline underline-offset-4 ml-1 hover:cursor-pointer">Switch to Sign In</button>
      </p>
    </router-link>
  </div>
  </div>
</template>
