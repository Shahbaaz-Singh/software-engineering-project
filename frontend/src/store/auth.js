import { reactive, watch } from 'vue';

// Initialize role from localStorage or default to 'manager'
const savedRole = localStorage.getItem('user-role') || 'manager';
const savedIsLoggedIn = localStorage.getItem('is-logged-in') === 'true';
const savedStatus = localStorage.getItem('user-status') || 'Active';

export const dummyUsers = {
  manager: {
    name: 'Arjun Sharma',
    role: 'manager',
    email: 'manager@creativecloud.ai',
    avatar: 'AS',
    status: 'Active'
  },
  employee: {
    name: 'Rohan Verma',
    role: 'employee',
    email: 'employee@creativecloud.ai',
    avatar: 'RV',
    status: 'Active'
  },
  client: {
    name: 'Priya Singh',
    role: 'client',
    email: 'client@creativecloud.ai',
    avatar: 'PS',
    status: 'Active'
  },
  ceo: {
    name: 'Vikram Malhotra',
    role: 'ceo',
    email: 'ceo@creativecloud.ai',
    avatar: 'VM',
    status: 'Active'
  }
};

const getRegisteredUsers = () => {
  const users = localStorage.getItem('registered-users');
  return users ? JSON.parse(users) : [];
};

export const authState = reactive({
  user: {
  ...(dummyUsers[savedRole] || dummyUsers.manager),
  status: savedStatus
},
  isLoggedIn: savedIsLoggedIn
});

// Watch for changes and save to localStorage
watch(() => authState.user.role, (newRole) => {
  localStorage.setItem('user-role', newRole);
});

watch(() => authState.isLoggedIn, (val) => {
  localStorage.setItem('is-logged-in', val);
});

watch(() => authState.user.status, (status) => {
  localStorage.setItem('user-status', status);
});

export const login = (role) => {
  authState.user = { ...dummyUsers[role] };
  authState.isLoggedIn = true;
};

export const loginWithCredentials = (email, password) => {
  // Check dummy users
  const dummyUser = Object.values(dummyUsers).find(u => u.email === email);
  if (dummyUser && password === 'password123') {
    authState.user = { ...dummyUser };
    authState.isLoggedIn = true;
    return true;
  }

  // Check registered users
  const registeredUsers = getRegisteredUsers();
  const regUser = registeredUsers.find(u => u.email === email && u.password === password);
  if (regUser) {
    authState.user = {
      name: regUser.name,
      role: regUser.role || 'client',
      email: regUser.email,
      avatar: regUser.name.split(' ').map(n => n[0]).join('').toUpperCase(),
      status: 'Active'
    };
    authState.isLoggedIn = true;
    return true;
  }

  return false;
};

export const registerUser = (userData) => {
  const users = getRegisteredUsers();
  users.push({
    ...userData,
    role: 'client' // New accounts are clients by default in this dummy system
  });
  localStorage.setItem('registered-users', JSON.stringify(users));
};

export const logout = () => {
  authState.isLoggedIn = false;
};

export const setRole = (role) => {
  authState.user = { ...dummyUsers[role] };
};
