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
  <div class="min-h-screen w-full flex items-center justify-center bg-slate-950 p-6 md:p-10 relative overflow-hidden">
    <!-- Subtle background glows -->
    <div class="absolute top-0 left-0 w-1/3 h-1/3 bg-[#5DEE92]/5 blur-[120px] rounded-full"></div>
    <div class="absolute bottom-0 right-0 w-1/3 h-1/3 bg-blue-500/5 blur-[120px] rounded-full"></div>

    <div class="w-full max-w-5xl bg-white dark:bg-slate-900 rounded-[2.5rem] shadow-2xl flex flex-col md:flex-row overflow-hidden relative z-10 border border-slate-200 dark:border-slate-800 animate-fade-in group">
      
      <!-- Left Column: Media & Branding -->
      <div class="w-full md:w-[45%] bg-slate-950 relative overflow-hidden p-10 flex flex-col justify-between min-h-[400px]">
        <!-- Graphic Image -->
        <div class="absolute inset-0 opacity-80 group-hover:scale-105 transition-all duration-700">
          <img src="/login_side_graphic.png" class="w-full h-full object-cover" alt="Branding" />
        </div>
        <div class="absolute inset-0 bg-gradient-to-t from-slate-950 via-slate-950/20 to-transparent"></div>

        <div class="relative z-10">
          <div class="w-12 h-12 rounded-xl bg-white/10 backdrop-blur-md flex items-center justify-center border border-white/20">
            <svg xmlns="http://www.w3.org/2000/svg" class="w-6 h-6 text-[#5DEE92]" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M16 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2"/><circle cx="8.5" cy="7" r="4"/><line x1="20" y1="8" x2="20" y2="14"/><line x1="23" y1="11" x2="17" y2="11"/></svg>
          </div>
        </div>

        <div class="relative z-10 space-y-4">
          <h2 class="text-3xl font-black text-white leading-tight tracking-tight">Expand your <span class="text-[#5DEE92]">creative horizons.</span></h2>
          <p class="text-slate-400 text-sm font-medium">Join the next generation of digital marketing leaders today.</p>
        </div>
      </div>

      <!-- Right Column: Form -->
      <div class="flex-1 p-8 md:p-12 bg-white dark:bg-slate-900 flex flex-col justify-center">
        <div class="mb-8">
          <h1 class="text-3xl font-black text-slate-900 dark:text-white mb-2 tracking-tight">Create Account</h1>
          <p class="text-slate-500 dark:text-slate-400 text-sm font-medium">Welcome to <span class="text-slate-900 dark:text-white font-bold">CreativeCloud</span> — Let's get started</p>
        </div>

        <form @submit.prevent="handleSignup" class="space-y-4">
          <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
            <div class="space-y-1.5">
              <label class="text-[10px] font-black text-slate-500 uppercase tracking-widest ml-1">Full Name</label>
              <input 
                v-model="name"
                type="text" 
                placeholder="Arjun Sharma"
                class="w-full px-5 py-3.5 bg-slate-50 dark:bg-slate-950 border border-slate-200 dark:border-slate-800 rounded-2xl text-slate-900 dark:text-white text-sm placeholder-slate-400 focus:outline-none focus:border-[#5DEE92] focus:ring-4 focus:ring-[#5DEE92]/5 transition-all"
                required
              />
            </div>

            <div class="space-y-1.5">
              <label class="text-[10px] font-black text-slate-500 uppercase tracking-widest ml-1">Corporate Email</label>
              <input 
                v-model="email"
                type="email" 
                placeholder="name@agency.com"
                class="w-full px-5 py-3.5 bg-slate-50 dark:bg-slate-950 border border-slate-200 dark:border-slate-800 rounded-2xl text-slate-900 dark:text-white text-sm placeholder-slate-400 focus:outline-none focus:border-[#5DEE92] focus:ring-4 focus:ring-[#5DEE92]/5 transition-all"
                required
              />
            </div>
          </div>

          <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
            <div class="space-y-1.5">
              <label class="text-[10px] font-black text-slate-500 uppercase tracking-widest ml-1">Pin</label>
              <div class="relative group mt-1">
                <input 
                  v-model="password"
                  :type="showPassword ? 'text' : 'password'" 
                  placeholder="••••"
                  class="w-full px-5 py-3.5 bg-slate-50 dark:bg-slate-950 border border-slate-200 dark:border-slate-800 rounded-2xl text-slate-900 dark:text-white text-sm placeholder-slate-400 focus:outline-none focus:border-[#5DEE92] focus:ring-4 focus:ring-[#5DEE92]/5 transition-all"
                  required
                />
                <button 
                  type="button"
                  @click="showPassword = !showPassword"
                  class="absolute inset-y-0 right-4 flex items-center text-slate-400 hover:text-[#5DEE92] transition-colors"
                >
                  <svg v-if="!showPassword" xmlns="http://www.w3.org/2000/svg" class="w-4 h-4" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M1 12s4-8 11-8 11 8 11 8-4 8-11 8-11-8-11-8z"/><circle cx="12" cy="12" r="3"/></svg>
                  <svg v-else xmlns="http://www.w3.org/2000/svg" class="w-4 h-4" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M17.94 17.94A10.07 10.07 0 0 1 12 20c-7 0-11-8-11-8a18.45 18.45 0 0 1 5.06-5.94M9.9 4.24A9.12 9.12 0 0 1 12 4c7 0 11 8 11 8a18.5 18.5 0 0 1-2.16 3.19m-6.72-1.07a3 3 0 1 1-4.24-4.24"/><line x1="1" y1="1" x2="23" y2="23"/></svg>
                </button>
              </div>
            </div>

            <div class="space-y-1.5">
              <label class="text-[10px] font-black text-slate-500 uppercase tracking-widest ml-1">Confirm Pin</label>
              <div class="relative group mt-1">
                <input 
                  v-model="confirmPassword"
                  :type="showConfirmPassword ? 'text' : 'password'" 
                  placeholder="••••"
                  class="w-full px-5 py-3.5 bg-slate-50 dark:bg-slate-950 border border-slate-200 dark:border-slate-800 rounded-2xl text-slate-900 dark:text-white text-sm placeholder-slate-400 focus:outline-none focus:border-[#5DEE92] focus:ring-4 focus:ring-[#5DEE92]/5 transition-all"
                  required
                />
                <button 
                  type="button"
                  @click="showConfirmPassword = !showConfirmPassword"
                  class="absolute inset-y-0 right-4 flex items-center text-slate-400 hover:text-[#5DEE92] transition-colors"
                >
                  <svg v-if="!showConfirmPassword" xmlns="http://www.w3.org/2000/svg" class="w-4 h-4" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M1 12s4-8 11-8 11 8 11 8-4 8-11 8-11-8-11-8z"/><circle cx="12" cy="12" r="3"/></svg>
                  <svg v-else xmlns="http://www.w3.org/2000/svg" class="w-4 h-4" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M17.94 17.94A10.07 10.07 0 0 1 12 20c-7 0-11-8-11-8a18.45 18.45 0 0 1 5.06-5.94M9.9 4.24A9.12 9.12 0 0 1 12 4c7 0 11 8 11 8a18.5 18.5 0 0 1-2.16 3.19m-6.72-1.07a3 3 0 1 1-4.24-4.24"/><line x1="1" y1="1" x2="23" y2="23"/></svg>
                </button>
              </div>
            </div>
          </div>

          <div class="flex items-center space-x-3 ml-1 py-1">
            <input type="checkbox" id="terms" class="w-4 h-4 rounded border-slate-200 dark:border-slate-800 bg-slate-50 dark:bg-slate-950 text-[#5DEE92] focus:ring-[#5DEE92]/20" required>
            <label for="terms" class="text-[10px] text-slate-500 font-bold uppercase tracking-widest leading-none">I accept all <a href="#" class="text-[#5DEE92] hover:underline underline-offset-4">Terms of Business</a></label>
          </div>

          <button 
            type="submit"
            class="w-full py-4 bg-[#5DEE92] hover:bg-[#5DEE92]/90 text-black font-black rounded-2xl shadow-xl shadow-[#5DEE92]/10 transform active:scale-[0.98] transition-all duration-300 mt-2 uppercase tracking-widest text-xs"
          >
            Create Your Account
          </button>
        </form>

        <router-link to="/login" class="mt-8 text-center group">
          <p class="text-slate-400 dark:text-slate-500 text-[10px] font-bold uppercase tracking-widest">
            Already have an account? 
            <span class="text-slate-900 dark:text-white group-hover:text-[#5DEE92] ml-1 transition-all underline underline-offset-4">Log In</span>
          </p>
        </router-link>
      </div>
    </div>
  </div>
</template>

<style scoped>
.animate-fade-in {
  animation: fadeIn 0.8s cubic-bezier(0.16, 1, 0.3, 1) forwards;
}

@keyframes fadeIn {
  from { opacity: 0; transform: translateY(20px) scale(0.98); }
  to { opacity: 1; transform: translateY(0) scale(1); }
}
</style>
