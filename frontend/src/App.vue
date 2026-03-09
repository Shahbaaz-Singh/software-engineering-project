<script setup>
import { ref } from 'vue'
import SigninForm from './components/SigninForm.vue'
import SignupForm from './components/SignupForm.vue'

const isLogin = ref(true)

const togglePage = () => {
  isLogin.value = !isLogin.value
}

const handleLogin = (data) => {
  console.log('App: Login handled', data)
}

const handleSignup = (data) => {
  console.log('App: Signup handled', data)
}
</script>

<template>
  <div class="relative min-h-screen w-full flex items-center justify-center overflow-hidden bg-black font-sans">
    <div 
      class="absolute inset-0 z-0 bg-cover bg-center grayscale opacity-40 brightness-50"
      style="background-image: url('/bg.png')"
    ></div>
    <div class="absolute -top-40 -left-40 w-96 h-96 bg-green-500/20 rounded-full blur-[100px] animate-pulse"></div>
    <div class="absolute -bottom-40 -right-40 w-96 h-96 bg-green-600/10 rounded-full blur-[120px] animate-pulse delay-700"></div>

    <main class="relative z-10 w-full px-4 flex justify-center items-center">
      <Transition name="fade" mode="out-in">
        <SigninForm 
          v-if="isLogin" 
          @toggle-signup="togglePage" 
          @login="handleLogin"
        />
        <SignupForm 
          v-else 
          @toggle-signin="togglePage" 
          @signup="handleSignup"
        />
      </Transition>
    </main>
  </div>
</template>

<style>
.fade-enter-active,
.fade-leave-active {
  transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1);
}

.fade-enter-from {
  opacity: 0;
  transform: translateY(20px) scale(0.95);
}

.fade-leave-to {
  opacity: 0;
  transform: translateY(-20px) scale(0.95);
}

::-webkit-scrollbar {
  width: 6px;
}

::-webkit-scrollbar-track {
  background: #000;
}

::-webkit-scrollbar-thumb {
  background: #22c55e;
  border-radius: 10px;
}
</style>
