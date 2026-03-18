import { reactive, watch } from 'vue';

// Initialize role from localStorage or default to 'manager'
const savedRole = localStorage.getItem('user-role') || 'manager';

export const authState = reactive({
  user: {
    name: 'Arjun Sharma',
    role: savedRole, // 'manager', 'employee', 'freelancer'
    email: 'arjun@CreativeCloud.ai',
    avatar: 'AS'
  },
  isLoggedIn: true
});

// Watch for changes and save to localStorage
watch(() => authState.user.role, (newRole) => {
  localStorage.setItem('user-role', newRole);
});

export const setRole = (role) => {
  authState.user.role = role;
};
