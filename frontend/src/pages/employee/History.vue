<script setup>
import { ref, onMounted } from 'vue';
import { useRouter } from 'vue-router';
import { getCompletedProjects } from "../../services/employeeService";

import DashboardLayout from '../../components/layout/DashboardLayout.vue';
import Card from '../../components/ui/Card.vue';
import Badge from '../../components/ui/Badge.vue';
import { History, Search, Download, ExternalLink, Star } from 'lucide-vue-next';

const router = useRouter();

// ✅ REAL DATA
const completedProjects = ref([]);

// ✅ FETCH DATA
onMounted(async () => {
  try {
    const data = await getCompletedProjects();

    completedProjects.value = data.map(p => ({
      id: p.project_id,
      name: p.name,
      client: p.client_name || "Client",
      date: p.created_at ? new Date(p.created_at).toLocaleDateString() : "",
      rating: 5,   // 🔥 backend doesn't provide → keep static
      role: "Employee" // 🔥 backend doesn't provide → keep static
    }));

    console.log("COMPLETED:", completedProjects.value);

  } catch (err) {
    console.error(err);
  }
});

// NAVIGATION
const navigateToDetails = (id) => {
  router.push({ name: 'EmployeeProjectDetails', params: { id } });
};
</script>

<template>
  <DashboardLayout>
    <div class="space-y-8">
      <div>
        <h1 class="text-3xl font-black text-[var(--text-main)] tracking-tight flex items-center gap-3">
          <History class="h-8 w-8 text-[var(--accent-color)]" />
          Work History
        </h1>
        <p class="text-[var(--text-muted)] font-medium">Review your previous contributions and accomplishments.</p>
      </div>

      <div class="grid grid-cols-1 gap-4">
        <Card 
          v-for="project in completedProjects" 
          :key="project.id"
          class="p-6 border-[var(--border-color)] hover:border-[var(--accent-color)]/30 transition-all flex flex-col md:flex-row md:items-center justify-between gap-6 group"
        >
          <div class="flex items-center gap-6">
            <div class="h-16 w-16 rounded-[2rem] bg-[var(--bg-main)] border border-[var(--border-color)] flex items-center justify-center text-[var(--accent-color)] group-hover:bg-[var(--accent-color)] group-hover:text-white transition-all duration-500">
              <History class="h-8 w-8" />
            </div>
            <div>
              <div class="flex items-center gap-2 mb-1">
                <h3 class="font-black text-lg text-[var(--text-main)]">{{ project.name }}</h3>
                <Badge variant="slate">Completed</Badge>
              </div>
              <div class="flex items-center gap-3 text-xs text-[var(--text-muted)] font-medium">
                <span class="flex items-center gap-1"><Star class="h-3 w-3 fill-amber-400 text-amber-400" /> {{ project.rating }}</span>
                <span>•</span>
                <span>Role: {{ project.role }}</span>
                <span>•</span>
                <span>{{ project.date }}</span>
              </div>
            </div>
          </div>

          <div class="flex items-center gap-3">
            <button class="px-5 py-2.5 rounded-2xl bg-[var(--bg-card)] border border-[var(--border-color)] text-xs font-black text-[var(--text-main)] hover:bg-[var(--bg-main)] transition-all flex items-center gap-2">
              <Download class="h-4 w-4" /> Case Study
            </button>
            <button 
              @click="navigateToDetails(project.id)"
              class="px-5 py-2.5 rounded-2xl bg-[var(--accent-color)] text-white text-xs font-black hover:scale-105 active:scale-95 transition-all flex items-center gap-2 shadow-lg shadow-[var(--accent-color)]/20"
            >
              <ExternalLink class="h-4 w-4" /> Details
            </button>
          </div>
        </Card>
      </div>
    </div>
  </DashboardLayout>
</template>