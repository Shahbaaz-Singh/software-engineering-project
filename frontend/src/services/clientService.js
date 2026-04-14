/**
 * clientService.js
 *
 * Centralized API layer for all Client pages.
 *
 * Pages covered:
 *   - ClientDashboard.vue        → getDashboardStats, getMyProjects (ongoing)
 *   - ClientProjects.vue         → getMyProjects (with filters)
 *   - ClientProjectDetails.vue   → getProjectDetails, getProjectTasks, getProjectComments
 *   - NewRequest.vue             → requestProject (with file upload)
 *   - ClientMessages.vue         → getProjectComments (for chat)
 *   - ClientProfile.vue          → (uses employeeService for now)
 *
 * All requests are authenticated via Bearer token from localStorage.
 * Base URL is http://localhost:5000 (matches backend).
 */

const BASE_URL = 'http://localhost:5000';

// ── Helpers ──────────────────────────────────────────────────────────────────

/**
 * Retrieve the JWT token saved during login.
 * @returns {string|null}
 */
function getToken() {
  return localStorage.getItem('auth-token') || null;
}

/**
 * Build the common Authorization header for every request.
 * @returns {Object}
 */
function authHeaders() {
  const token = getToken();
  return {
    'Content-Type': 'application/json',
    ...(token ? { Authorization: `Bearer ${token}` } : {}),
  };
}

/**
 * Generic fetch wrapper that throws a descriptive error on non-2xx status.
 * @param {string} url
 * @param {RequestInit} options
 * @returns {Promise<any>}
 */
async function apiFetch(url, options = {}) {
  const headers = { ...authHeaders(), ...(options.headers || {}) };
  
  // If the body is FormData, the browser must set the Content-Type (with boundary)
  if (options.body instanceof FormData) {
    delete headers['Content-Type'];
  }

  const response = await fetch(`${BASE_URL}${url}`, {
    ...options,
    headers
  });

  if (!response.ok) {
    const errorBody = await response.json().catch(() => ({}));
    throw new Error(errorBody.error || `Request failed with status ${response.status}`);
  }

  return response.json();
}

// ─────────────────────────────────────────────────────────────────────────────
// DASHBOARD  →  ClientDashboard.vue
// Backend: GET /api/clients/dashboard-stats
// ─────────────────────────────────────────────────────────────────────────────

/**
 * Fetch dashboard statistics for the client.
 * Includes total projects, pending requests, ongoing, completed, and budget.
 *
 * Used by: ClientDashboard.vue (StatsGrid)
 *
 * @returns {Promise<{total_projects, pending_requests, ongoing_projects, completed_projects, total_budget_spent}>}
 */
export async function getDashboardStats() {
  return apiFetch('/api/clients/dashboard-stats');
}

/**
 * Fetch ongoing projects for dashboard preview.
 * Convenience wrapper for getMyProjects with status filter.
 *
 * Used by: ClientDashboard.vue (Ongoing Projects section)
 *
 * @returns {Promise<Array>} Array of ongoing project objects
 */
export async function getOngoingProjects() {
  return getMyProjects({ status: 'InProgress' });
}

// ─────────────────────────────────────────────────────────────────────────────
// PROJECTS  →  ClientDashboard.vue, ClientProjects.vue
// Backend: GET /api/clients/my-projects
// ─────────────────────────────────────────────────────────────────────────────

/**
 * Fetch all projects belonging to the authenticated client.
 * Supports optional filters for status and priority.
 *
 * Used by: ClientProjects.vue (full list with search/filter)
 *          ClientDashboard.vue (ongoing projects subset)
 *
 * @param {{ status?: string, priority?: string }} filters
 * @returns {Promise<Array>} Array of project objects
 */
export async function getMyProjects(filters = {}) {
  const params = new URLSearchParams();
  if (filters.status) params.append('status', filters.status);
  if (filters.priority) params.append('priority', filters.priority);

  const query = params.toString() ? `?${params}` : '';
  return apiFetch(`/api/clients/my-projects${query}`);
}

// ─────────────────────────────────────────────────────────────────────────────
// PROJECT REQUESTS  →  NewRequest.vue, ClientProjects.vue (pending)
// Backend: POST /api/clients/request-project
//          GET /api/clients/pending-requests
//          PUT /api/clients/request/:id
//          DELETE /api/clients/request/:id
// ─────────────────────────────────────────────────────────────────────────────

/**
 * Submit a new project request with optional file upload.
 * Supports text description and/or file (PDF, DOCX, TXT, images).
 * Backend processes both and generates AI summary.
 *
 * Used by: NewRequest.vue (form submission)
 *
 * @param {Object} data - Request data
 * @param {string} data.title - Project title
 * @param {string} data.description - Text description
 * @param {string} data.priority - Priority level
 * @param {string} data.deadline - Deadline date
 * @param {number} data.budget - Budget amount
 * @param {File} [data.file] - Optional file upload
 * @returns {Promise<Object>} Created project object with AI summary
 */
export async function requestProject(data) {
  const formData = new FormData();
  formData.append('title', data.title);
  formData.append('description', data.description || '');
  formData.append('priority', data.priority || 'Medium');
  formData.append('deadline', data.deadline || '');
  formData.append('budget', data.budget || '');

  if (data.file) {
    formData.append('file', data.file);
  }

  return apiFetch('/api/clients/request-project', {
    method: 'POST',
    headers: {
      // Remove Content-Type for FormData (browser sets it with boundary)
      ...(getToken() ? { Authorization: `Bearer ${getToken()}` } : {}),
    },
    body: formData,
  });
}

/**
 * Fetch all pending project requests for the client.
 * These are requests not yet approved by a manager.
 *
 * Used by: ClientProjects.vue (pending filter)
 *
 * @returns {Promise<Array>} Array of pending request objects
 */
export async function getPendingRequests() {
  return apiFetch('/api/clients/pending-requests');
}

/**
 * Update a pending project request.
 * Client can modify title, description, priority, budget, deadline.
 *
 * Used by: ClientProjects.vue (edit pending request)
 *
 * @param {number|string} projectId
 * @param {Object} data - Updated fields
 * @returns {Promise<Object>} Updated project object
 */
export async function updateRequest(projectId, data) {
  return apiFetch(`/api/clients/request/${projectId}`, {
    method: 'PUT',
    body: JSON.stringify(data),
  });
}

/**
 * Cancel a pending project request.
 * Only works for requests not yet approved.
 *
 * Used by: ClientProjects.vue (cancel pending request)
 *
 * @param {number|string} projectId
 * @returns {Promise<Object>} Success message
 */
export async function cancelRequest(projectId) {
  return apiFetch(`/api/clients/request/${projectId}`, {
    method: 'DELETE',
  });
}

// ─────────────────────────────────────────────────────────────────────────────
// PROJECT DETAILS  →  ClientProjectDetails.vue
// Backend: GET /api/clients/project/:id
//          GET /api/clients/project/:id/tasks
//          GET /api/clients/project/:id/comments
// ─────────────────────────────────────────────────────────────────────────────

/**
 * Fetch detailed information for a specific project.
 * Includes manager info, task count, progress, etc.
 *
 * Used by: ClientProjectDetails.vue (header and overview)
 *
 * @param {number|string} projectId
 * @returns {Promise<Object>} Full project object
 */
export async function getProjectDetails(projectId) {
  return apiFetch(`/api/clients/project/${projectId}`);
}

/**
 * Fetch all tasks for a specific project.
 * Includes assignee details for each task.
 *
 * Used by: ClientProjectDetails.vue (MilestoneList component)
 *
 * @param {number|string} projectId
 * @returns {Promise<Array>} Array of task objects
 */
export async function getProjectTasks(projectId) {
  return apiFetch(`/api/clients/project/${projectId}/tasks`);
}

/**
 * Fetch all public comments for a project.
 * Internal comments are filtered out for clients.
 *
 * Used by: ClientProjectDetails.vue (ChatBox for manager/client chat)
 *          ClientMessages.vue (project conversations)
 *
 * @param {number|string} projectId
 * @returns {Promise<Array>} Array of comment objects
 */
export async function getProjectComments(projectId) {
  return apiFetch(`/api/clients/project/${projectId}/comments`);
}

// ─────────────────────────────────────────────────────────────────────────────
// COMMENTS / MESSAGES  →  ClientProjectDetails.vue, ClientMessages.vue
// Backend: POST /api/clients/project/:id/comment
// ─────────────────────────────────────────────────────────────────────────────

/**
 * Add a new comment to a project.
 * Clients cannot mark comments as internal.
 *
 * Used by: ClientProjectDetails.vue (ChatBox send)
 *          ClientMessages.vue (send message in conversation)
 *
 * @param {number|string} projectId
 * @param {string} message
 * @param {number|null} [taskId] - Optional: link to specific task
 * @returns {Promise<Object>} Created comment object
 */
export async function addComment(projectId, message, taskId = null) {
  return apiFetch(`/api/clients/project/${projectId}/comment`, { // CHANGED: backend POST is /comment not /comments
    method: 'POST',
    body: JSON.stringify({
      message,
      task_id: taskId,
    }),
  });
}

/**
 * Get user profile by ID.
 *
 * Used by: ClientProfile.vue
 *
 * @param {number|string} userId
 * @returns {Promise<Object>} User profile object
 */
export async function getUserProfile(userId) {
  return apiFetch(`/api/users/${userId}`);
}

/**
 * Update user profile.
 *
 * Used by: ClientProfile.vue
 *
 * @param {number|string} userId
 * @param {Object} data - Updated profile fields
 * @returns {Promise<Object>} Updated user object
 */
export async function updateUserProfile(userId, data) {
  return apiFetch(`/api/users/${userId}`, {
    method: 'PUT',
    body: JSON.stringify(data),
  });
}