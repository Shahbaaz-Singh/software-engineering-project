<script setup>
import { ref, computed, onMounted } from 'vue';
import {
  getProjectById,
  getProjectTasks,
  getProjectComments
} from '../../services/employeeService';
import { useRoute } from 'vue-router';
import DashboardLayout from '../../components/layout/DashboardLayout.vue';
import Card from '../../components/ui/Card.vue';
import Badge from '../../components/ui/Badge.vue';
import MilestoneList from '../../components/project/MilestoneList.vue';
import TeamMembers from '../../components/project/TeamMembers.vue';
import ChatBox from '../../components/chat/ChatBox.vue';
import { FileText, Info, ChevronLeft, Download, Upload } from 'lucide-vue-next';
import { authState } from '../../store/auth';

const route = useRoute();
const activeChatTab = ref('manager');
const fileInput = ref(null);

const project = ref(null);
const tasks = ref([]);
const comments = ref([]);

const isFreelancer = computed(() => authState.user.role === 'freelancer');

// ✅ FETCH DATA
onMounted(async () => {
  try {
    const id = route.params.id;

    project.value = await getProjectById(id);
    tasks.value = await getProjectTasks(id);
    comments.value = await getProjectComments(id);

  } catch (err) {
    console.error(err);
  }
});

// ✅ SAFE PROJECT (no UI break)
const safeProject = computed(() => ({
  name: project.value?.title || '',
  description: project.value?.description || '',
  status: project.value?.status || '',
  client: project.value?.client || {},
  members: project.value?.team || [],
  files: project.value?.files || []
}));

// ✅ TASKS → MILESTONES
const milestones = computed(() => {
  return (tasks.value || []).map(t => ({
    id: t.task_id,
    title: t.title,
    description: t.description,
    status: t.status?.toLowerCase(),
    dueDate: t.due_date,
    hasUnreadFeedback: t.has_unread_feedback
  }));
});

// ✅ COMMENTS → MESSAGES
const messages = computed(() => {
  return (comments.value || []).map(c => ({
    id: c.comment_id ?? Date.now(),
    sender: String(c.user_name ?? "user"),
    message: String(c.message ?? ""),   // ✅ FIXED (IMPORTANT)
  }));
});

// ✅ FIX update (no mock dependency)
const updateMilestoneStatus = ({ id, status }) => {
  const task = tasks.value.find(t => t.task_id === id);
  if (task) task.status = status;
};

// ✅ FIX send message
const handleSendMessage = (content) => {
  comments.value.push({
    comment_id: Date.now(),
    user_name: authState.user.name,
    message: content,
    created_at: new Date().toISOString()
  });
};

// ✅ FILE UPLOAD (unchanged)
const triggerFileUpload = () => {
  fileInput.value.click();
};

const handleFileUpload = (event) => {
  const files = event.target.files;
  if (!files.length) return;

  for (let i = 0; i < files.length; i++) {
    const file = files[i];
    if (!project.value) return;

    if (!project.value.files) {
      project.value.files = [];
    }

    project.value.files.push({
      name: file.name,
      size: (file.size / (1024 * 1024)).toFixed(1) + ' MB',
      date: new Date().toLocaleDateString([], { month: 'short', day: '2-digit' })
    });
  }

  event.target.value = '';
};
</script>

<template>
  <DashboardLayout v-if="project">
    <div class="space-y-6">
      
      <!-- Header -->
      <div class="flex items-center justify-between">
        <router-link to="/employee/projects" class="flex items-center gap-2 text-sm font-bold">
          <ChevronLeft class="h-4 w-4" />
          Back to Projects
        </router-link>
        <Badge variant="success">{{ safeProject.status }}</Badge>
      </div>

      <div class="grid grid-cols-1 lg:grid-cols-3 gap-8">

        <!-- LEFT -->
        <div class="lg:col-span-2 space-y-8">

          <div>
            <h1 class="text-3xl font-black">{{ safeProject.name }}</h1>
            <p>{{ safeProject.description }}</p>
          </div>

          <!-- ✅ MILESTONES -->
          <MilestoneList 
            v-if="milestones && milestones.length"
            :milestones="milestones"
            :is-editable="true"
            @update-status="updateMilestoneStatus"
          >
            <template #indicator="{ milestone }">
              <div v-if="milestone.hasUnreadFeedback" class="absolute -top-1 -right-1 h-3 w-3 bg-[#5DEE92] rounded-full border-2 border-[var(--bg-card)] shadow-[0_0_8px_#5DEE92]"></div>
            </template>
          </MilestoneList>

          <!-- FILES -->
          <Card>
            <div class="flex justify-between mb-6">
              <h3>Project Deliverables</h3>
              <button @click="triggerFileUpload">Upload</button>
              <input type="file" ref="fileInput" class="hidden" multiple @change="handleFileUpload"/>
            </div>

            <div v-if="safeProject.files.length">
              <div v-for="file in safeProject.files" :key="file.name">
                {{ file.name }}
              </div>
            </div>
          </Card>
        </div>

        <!-- RIGHT -->
        <div class="space-y-8">

          <TeamMembers v-if="safeProject.members.length" :members="safeProject.members" />

          <Card>
            <h3>Client Info</h3>
            <p>{{ safeProject.client.name }}</p>
            <p>{{ safeProject.client.contact }}</p>
          </Card>

          <!-- ✅ CHAT -->
          <ChatBox
            v-if="messages.length"
            channel-name="Manager Channel"
            :messages="messages"
            @send="handleSendMessage"
          />

        </div>
      </div>
    </div>
  </DashboardLayout>
</template>