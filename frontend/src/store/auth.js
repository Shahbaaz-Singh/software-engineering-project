import { reactive, watch } from 'vue';

const savedRole = localStorage.getItem('user-role') || 'manager';
const savedIsLoggedIn = localStorage.getItem('is-logged-in') === 'true';
const savedToken = localStorage.getItem('auth-token') || null;

export const authState = reactive({
  user: JSON.parse(localStorage.getItem('user-info')) || { role: savedRole },
  isLoggedIn: savedIsLoggedIn,
  token: savedToken
});

watch(() => authState.user, (newInfo) => {
  localStorage.setItem('user-info', JSON.stringify(newInfo));
  localStorage.setItem('user-role', newInfo.role || 'manager');
}, { deep: true });

watch(() => authState.isLoggedIn, (val) => {
  localStorage.setItem('is-logged-in', val);
});

watch(() => authState.token, (val) => {
  if (val) localStorage.setItem('auth-token', val);
  else localStorage.removeItem('auth-token');
});

export const login = (role) => {
  // Demo fast-track login
  authState.user = {
    name: 'Demo ' + role,
    role: role,
    email: role + '@creativecloud.ai',
    avatar: role.substring(0, 2).toUpperCase()
  };
  authState.isLoggedIn = true;
};

export const loginWithCredentials = async (email, password) => {
  try {
    const response = await fetch('http://localhost:5000/api/auth/login', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ email, password })
    });
    const data = await response.json();
    if (response.ok) {
      authState.user = {
        user_id: data.user.user_id, // CHANGED: store user_id for profile/API calls
        name: data.user.name,
        role: data.user.role.toLowerCase(), // frontend expects lowercase
        email: data.user.email,
        is_freelancer: data.user.is_freelancer,
        avatar: data.user.name.split(' ').map(n => n[0]).join('').toUpperCase()
      };
      if (authState.user.role === 'employee' && authState.user.is_freelancer) {
        authState.user.role = 'freelancer';
      }
      authState.token = data.token;
      authState.isLoggedIn = true;
      return true;
    }
    return false;
  } catch (error) {
    console.error('Login error:', error);
    return false;
  }
};

export const registerUser = async (userData) => {
  try {
    const response = await fetch('http://localhost:5000/api/auth/create_user', {
      method: 'POST',
      headers: { 
        'Content-Type': 'application/json',
        'Authorization': `Bearer ${authState.token}`
      },
      body: JSON.stringify(userData)
    });
    const data = await response.json();
    if (response.ok) {
      return { success: true, message: data.message };
    }
    return { success: false, error: data.error };
  } catch (error) {
    return { success: false, error: 'Network error occurred' };
  }
};

export const logout = () => {
  authState.isLoggedIn = false;
  authState.token = null;
  authState.user = { role: 'manager' };
  localStorage.removeItem('user-info');
  localStorage.removeItem('user-role');
  localStorage.removeItem('auth-token');
  localStorage.removeItem('is-logged-in');
};

export const setRole = (role) => {
  login(role);
};
