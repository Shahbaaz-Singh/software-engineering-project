const API_BASE_URL = 'http://localhost:5000/api';

const getAuthHeaders = () => {
  const token = localStorage.getItem('auth-token');
  return {
    'Authorization': `Bearer ${token}`,
    'Content-Type': 'application/json'
  };
};

export const managerService = {
  getDashboardData: async () => {
    try {
      const response = await fetch(`${API_BASE_URL}/manager/dashboard`, {
        headers: getAuthHeaders()
      });
      if (!response.ok) throw new Error('Failed to fetch dashboard data');
      return await response.json();
    } catch (error) {
      console.error('Error fetching manager dashboard:', error);
      throw error;
    }
  },

  getAllProjects: async () => {
    try {
      const response = await fetch(`${API_BASE_URL}/projects/`, {
        headers: getAuthHeaders()
      });
      if (!response.ok) throw new Error('Failed to fetch projects');
      return await response.json();
    } catch (error) {
      console.error('Error fetching projects:', error);
      throw error;
    }
  },

  getTeam: async () => {
    try {
      const response = await fetch(`${API_BASE_URL}/users/team`, {
        headers: getAuthHeaders()
      });
      if (!response.ok) throw new Error('Failed to fetch team');
      return await response.json();
    } catch (error) {
      console.error('Error fetching team:', error);
      throw error;
    }
  },

  getFreelancers: async () => {
    try {
      const response = await fetch(`${API_BASE_URL}/users/freelancers`, {
        headers: getAuthHeaders()
      });
      if (!response.ok) throw new Error('Failed to fetch freelancers');
      return await response.json();
    } catch (error) {
      console.error('Error fetching freelancers:', error);
      throw error;
    }
  },

  getPendingRequests: async () => {
    try {
      const response = await fetch(`${API_BASE_URL}/projects/?status=pending`, {
        headers: getAuthHeaders()
      });
      if (!response.ok) throw new Error('Failed to fetch pending requests');
      return await response.json();
    } catch (error) {
      console.error('Error fetching pending requests:', error);
      throw error;
    }
  },

  getProject: async (id) => {
    try {
      const response = await fetch(`${API_BASE_URL}/projects/${id}`, {
        headers: getAuthHeaders()
      });
      if (!response.ok) throw new Error('Failed to fetch project');
      return await response.json();
    } catch (error) {
      console.error('Error fetching project:', error);
      throw error;
    }
  },

  updateProject: async (id, data) => {
    try {
      const response = await fetch(`${API_BASE_URL}/projects/${id}`, {
        method: 'PUT',
        headers: getAuthHeaders(),
        body: JSON.stringify(data)
      });
      if (!response.ok) throw new Error('Failed to update project');
      return await response.json();
    } catch (error) {
      console.error('Error updating project:', error);
      throw error;
    }
  },
  
  deleteProject: async (id) => {
    try {
      const response = await fetch(`${API_BASE_URL}/projects/${id}`, {
        method: 'DELETE',
        headers: getAuthHeaders()
      });
      if (!response.ok) throw new Error('Failed to delete project');
      return await response.json();
    } catch (error) {
      console.error('Error deleting project:', error);
      throw error;
    }
  },

  getProfile: async (userId) => {
    try {
      const response = await fetch(`${API_BASE_URL}/users/${userId}`, {
        headers: getAuthHeaders()
      });
      if (!response.ok) throw new Error('Failed to fetch profile');
      return await response.json();
    } catch (error) {
      console.error('Error fetching profile:', error);
      throw error;
    }
  },

  updateProfile: async (userId, data) => {
    try {
      const response = await fetch(`${API_BASE_URL}/users/${userId}`, {
        method: 'PUT',
        headers: getAuthHeaders(),
        body: JSON.stringify(data)
      });
      if (!response.ok) throw new Error('Failed to update profile');
      return await response.json();
    } catch (error) {
      console.error('Error updating profile:', error);
      throw error;
    }
  },

  getAgency: async () => {
    try {
      const response = await fetch(`${API_BASE_URL}/manager/agency`, {
        headers: getAuthHeaders()
      });
      if (!response.ok) throw new Error('Failed to fetch agency');
      return await response.json();
    } catch (error) {
      console.error('Error fetching agency:', error);
      throw error;
    }
  },

  updateAgency: async (data) => {
    try {
      const response = await fetch(`${API_BASE_URL}/manager/agency`, {
        method: 'PUT',
        headers: getAuthHeaders(),
        body: JSON.stringify(data)
      });
      if (!response.ok) throw new Error('Failed to update agency');
      return await response.json();
    } catch (error) {
      console.error('Error updating agency:', error);
      throw error;
    }
  },

  search: async (query) => {
    try {
      const response = await fetch(`${API_BASE_URL}/search/?q=${query}`, {
        headers: getAuthHeaders()
      });
      if (!response.ok) throw new Error('Search failed');
      return await response.json();
    } catch (error) {
      console.error('Search error:', error);
      throw error;
    }
  },

  // Team Management
  addTeamMember: async (projectId, userId) => {
    try {
      const response = await fetch(`${API_BASE_URL}/projects/${projectId}/team`, {
        method: 'POST',
        headers: getAuthHeaders(),
        body: JSON.stringify({ user_id: userId })
      });
      if (!response.ok) throw new Error('Failed to add team member');
      return await response.json();
    } catch (error) {
      console.error('Error adding team member:', error);
      throw error;
    }
  },

  removeTeamMember: async (projectId, userId) => {
    try {
      const response = await fetch(`${API_BASE_URL}/projects/${projectId}/team/${userId}`, {
        method: 'DELETE',
        headers: getAuthHeaders()
      });
      if (!response.ok) throw new Error('Failed to remove team member');
      return await response.json();
    } catch (error) {
      console.error('Error removing team member:', error);
      throw error;
    }
  },

  // Milestone Management
  addMilestone: async (projectId, data) => {
    try {
      const response = await fetch(`${API_BASE_URL}/projects/${projectId}/milestones`, {
        method: 'POST',
        headers: getAuthHeaders(),
        body: JSON.stringify(data)
      });
      if (!response.ok) throw new Error('Failed to add milestone');
      return await response.json();
    } catch (error) {
      console.error('Error adding milestone:', error);
      throw error;
    }
  },

  updateMilestone: async (milestoneId, data) => {
    try {
      const response = await fetch(`${API_BASE_URL}/projects/milestones/${milestoneId}`, {
        method: 'PUT',
        headers: getAuthHeaders(),
        body: JSON.stringify(data)
      });
      if (!response.ok) throw new Error('Failed to update milestone');
      return await response.json();
    } catch (error) {
      console.error('Error updating milestone:', error);
      throw error;
    }
  },

  deleteMilestone: async (milestoneId) => {
    try {
      const response = await fetch(`${API_BASE_URL}/projects/milestones/${milestoneId}`, {
        method: 'DELETE',
        headers: getAuthHeaders()
      });
      if (!response.ok) throw new Error('Failed to delete milestone');
      return await response.json();
    } catch (error) {
      console.error('Error deleting milestone:', error);
      throw error;
    }
  },

  // Comment/Chat Methods
  getProjectComments: async (projectId) => {
    try {
      const response = await fetch(`${API_BASE_URL}/projects/${projectId}/comments`, {
        headers: getAuthHeaders()
      });
      if (!response.ok) throw new Error('Failed to fetch comments');
      return await response.json();
    } catch (error) {
      console.error('Error fetching project comments:', error);
      throw error;
    }
  },

  sendComment: async (data) => {
    try {
      const response = await fetch(`${API_BASE_URL}/comments/`, {
        method: 'POST',
        headers: getAuthHeaders(),
        body: JSON.stringify(data)
      });
      if (!response.ok) throw new Error('Failed to send comment');
      return await response.json();
    } catch (error) {
      console.error('Error sending comment:', error);
      throw error;
    }
  }
};
