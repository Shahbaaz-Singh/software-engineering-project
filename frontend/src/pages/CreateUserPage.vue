<script setup>
import DashboardLayout from '@/components/layout/DashboardLayout.vue'
import CreateUser from './CreateUser.vue'
</script>

<template>
  <DashboardLayout>
    <div class="animate-fade-in">
      <header class="flex flex-col md:flex-row md:items-end justify-between gap-6 mb-8 mt-2">
        <div class="space-y-2">
          <h1 class="text-4xl font-black text-[var(--text-main)] tracking-tighter transition-colors">Team Management</h1>
          <p class="text-[var(--text-muted)] font-medium transition-colors">Add new members to your organization</p>
        </div>
      </header>

      <CreateUser />
    </div>
  </DashboardLayout>
</template>

<style scoped>
.animate-fade-in {
  animation: fadeIn 0.8s ease-out forwards;
}

@keyframes fadeIn {
  from { opacity: 0; transform: translateY(20px); }
  to { opacity: 1; transform: translateY(0); }
}
</style>
