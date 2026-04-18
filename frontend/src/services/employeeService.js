/**
 * employeeService.js
 *
 * Centralised API layer for all Employee (and Freelancer) pages.
 *
 * Pages covered:
 *   - Dashboard.vue        → getEmployeeDashboardStats, getActiveProjects
 *   - ProjectList.vue      → getMyProjects
 *   - ProjectDetails.vue   → getProjectById, getProjectTasks, getProjectComments,
 *                            updateTaskStatus, sendProjectComment, uploadProjectFile
 *   - History.vue          → getCompletedProjects
 *   - Messages.vue         → getConversations, getMessages, sendMessage
 *   - Profile.vue          → getProfile, updateProfile
 *
 * All requests are authenticated via a Bearer token stored in localStorage.
 * Base URL is read from the VITE_API_BASE_URL env variable (defaults to
 * http://localhost:5000).
 */

const BASE_URL = import.meta.env.VITE_API_BASE_URL || 'http://localhost:5000';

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
  const response = await fetch(`${BASE_URL}${url}`, {
    ...options,
    headers: {
      ...authHeaders(),
      ...(options.headers || {}),
    },
  });

  if (!response.ok) {
    const errorBody = await response.json().catch(() => ({}));
    throw new Error(errorBody.error || `Request failed with status ${response.status}`);
  }

  return response.json();
}

// ─────────────────────────────────────────────────────────────────────────────
// PROFILE  →  Profile.vue
// Backend: GET /api/auth/me  |  PUT /api/users/:id
// ─────────────────────────────────────────────────────────────────────────────

/**
 * Fetch the currently authenticated employee's full profile.
 * Combines auth/me (identity) with users/:id (extended fields).
 *
 * Used by: Profile.vue (on mount, to pre-fill form)
 *
 * @returns {Promise<{user_id, name, email, role, is_freelancer, skills, phone, created_at}>}
 */
export async function getProfile() {
  return apiFetch('/api/auth/me');
}

/**
 * Update the employee's own profile.
 * Employees can update: name, phone, skills, password.
 * (role / is_freelancer require CEO privileges — excluded here)
 *
 * Used by: Profile.vue (Save Profile button)
 *
 * @param {number} userId  - The employee's user_id (from getProfile)
 * @param {{name?: string, phone?: string, skills?: string, password?: string}} data
 * @returns {Promise<Object>} Updated user object
 */
export async function updateProfile(userId, data) {
  return apiFetch(`/api/users/${userId}`, {
    method: 'PUT',
    body: JSON.stringify(data),
  });
}

// ─────────────────────────────────────────────────────────────────────────────
// PROJECTS  →  Dashboard.vue, ProjectList.vue
// Backend: GET /api/projects/  |  GET /api/projects/stats/overview
// ─────────────────────────────────────────────────────────────────────────────

/**
 * Fetch all projects assigned to the current employee (via task assignment).
 * The backend automatically filters by the JWT user when role === "Employee".
 *
 * Supports optional query filters:
 *   - status   : "Todo" | "InProgress" | "Blocked" | "Review" | "Completed"
 *   - priority : "Low"  | "Medium" | "High"
 *
 * Used by: ProjectList.vue (full list with search/filter tabs)
 *          Dashboard.vue   (recently active subset)
 *
 * @param {{ status?: string, priority?: string }} filters
 * @returns {Promise<Array>} Array of project objects
 */
export async function getMyProjects(filters = {}) {
  const params = new URLSearchParams();
  if (filters.status)   params.append('status',   filters.status);
  if (filters.priority) params.append('priority', filters.priority);

  const query = params.toString() ? `?${params}` : '';
  return apiFetch(`/api/projects/${query}`);
}

/**
 * Fetch aggregate project statistics (total, by status).
 * Useful for the Dashboard stats grid and future analytics.
 *
 * Used by: Dashboard.vue (StatsGrid – active/completed counts)
 *
 * @returns {Promise<{total, todo, in_progress, completed, blocked}>}
 */
export async function getProjectStats() {
  return apiFetch('/api/projects/stats/overview');
}

/**
 * Convenience wrapper: fetch only "InProgress" projects for the dashboard.
 *
 * Used by: Dashboard.vue (Active Assignments section)
 *
 * @returns {Promise<Array>}
 */
export async function getActiveProjects() {
  return getMyProjects({ status: 'InProgress' });
}

/**
 * Convenience wrapper: fetch only "Completed" projects for the work history page.
 *
 * Used by: History.vue (completed project cards)
 *
 * @returns {Promise<Array>}
 */
export async function getCompletedProjects() {
  return getMyProjects({ status: 'Completed' });
}

// ─────────────────────────────────────────────────────────────────────────────
// PROJECT DETAILS  →  ProjectDetails.vue
// Backend: GET /api/projects/:id
//          GET /api/projects/:id/tasks
//          GET /api/projects/:id/comments
// ─────────────────────────────────────────────────────────────────────────────

/**
 * Fetch a single project by ID, including client & manager info.
 *
 * Used by: ProjectDetails.vue (page header, client info sidebar)
 *
 * @param {number|string} projectId
 * @returns {Promise<Object>} Full project object
 */
export async function getProjectById(projectId) {
  return apiFetch(`/api/projects/${projectId}`);
}

/**
 * Fetch all tasks for a given project.
 * Each task includes its assignee details.
 *
 * Used by: ProjectDetails.vue (MilestoneList component — tasks map to milestones)
 *
 * @param {number|string} projectId
 * @returns {Promise<Array>} Array of task objects
 */
export async function getProjectTasks(projectId) {
  return apiFetch(`/api/projects/${projectId}/tasks`);
}

/**
 * Fetch all (non-internal) comments for a project.
 * Internal comments are filtered server-side for non-manager roles.
 *
 * Used by: ProjectDetails.vue (ChatBox — manager/client chat tabs)
 *
 * @param {number|string} projectId
 * @returns {Promise<Array>} Array of comment objects
 */
export async function getProjectComments(projectId) {
  return apiFetch(`/api/projects/${projectId}/comments`);
}

// ─────────────────────────────────────────────────────────────────────────────
// TASKS  →  ProjectDetails.vue
// Backend: PUT /api/tasks/:id          (full update — employees: status only)
//          PATCH /api/tasks/:id/status (status-only shortcut)
// ─────────────────────────────────────────────────────────────────────────────

/**
 * Update the status of a task assigned to the current employee.
 * Employees are restricted to changing ONLY the status field.
 *
 * Valid status values: "Todo" | "InProgress" | "Blocked" | "Review" | "Done"
 *
 * Used by: ProjectDetails.vue (MilestoneList — updateMilestoneStatus handler)
 *
 * @param {number|string} taskId
 * @param {string} status
 * @returns {Promise<{message: string, status: string}>}
 */
export async function updateTaskStatus(taskId, status) {
  return apiFetch(`/api/tasks/${taskId}/status`, {
    method: 'PATCH',
    body: JSON.stringify({ status }),
  });
}

/**
 * Fetch a single task by ID (e.g., for a detail drawer or quick view).
 *
 * Used by: ProjectDetails.vue (optional — for task detail popups)
 *
 * @param {number|string} taskId
 * @returns {Promise<Object>} Task object
 */
export async function getTaskById(taskId) {
  return apiFetch(`/api/tasks/${taskId}`);
}

// ─────────────────────────────────────────────────────────────────────────────
// COMMENTS / MESSAGES  →  ProjectDetails.vue, Messages.vue
// Backend: POST /api/comments/
//          GET  /api/comments/project/:projectId
//          GET  /api/comments/task/:taskId
// ─────────────────────────────────────────────────────────────────────────────

/**
 * Post a new comment on a project (used as a chat message within ProjectDetails).
 * Employees cannot mark comments as internal.
 *
 * Used by: ProjectDetails.vue (ChatBox send handler — both manager & client tabs)
 *
 * @param {number|string} projectId
 * @param {string}        message
 * @param {number|null}   [taskId]       Optional: links comment to a specific task
 * @param {boolean}       [isInternal]   Always false for employees
 * @returns {Promise<Object>} Created comment object
 */
export async function sendProjectComment(projectId, message, taskId = null, isInternal = false) {
  return apiFetch('/api/comments/', {
    method: 'POST',
    body: JSON.stringify({
      project_id: projectId,
      message,
      task_id: taskId,
      is_internal: isInternal,
    }),
  });
}

/**
 * Fetch all comments for a project via the comments blueprint.
 * (Alternative to the projects/:id/comments route — returns the same data
 *  but goes through the comments blueprint's serializer.)
 *
 * Used by: Messages.vue (if conversations are persisted as project comments)
 *
 * @param {number|string} projectId
 * @returns {Promise<Array>}
 */
export async function getCommentsByProject(projectId) {
  return apiFetch(`/api/comments/project/${projectId}`);
}

/**
 * Fetch all comments scoped to a specific task.
 *
 * Used by: ProjectDetails.vue (task-level comment threads)
 *
 * @param {number|string} taskId
 * @returns {Promise<Array>}
 */
export async function getCommentsByTask(taskId) {
  return apiFetch(`/api/comments/task/${taskId}`);
}

// ─────────────────────────────────────────────────────────────────────────────
// TEAM / USERS  →  ProjectDetails.vue (TeamMembers sidebar)
// Backend: GET /api/users/team
// ─────────────────────────────────────────────────────────────────────────────

/**
 * Fetch a specific user's public profile by ID.
 * Used to look up manager or teammate details from within a project.
 *
 * Used by: ProjectDetails.vue (TeamMembers component — member avatars/roles)
 *
 * @param {number|string} userId
 * @returns {Promise<Object>} User object (public fields)
 */
export async function getUserById(userId) {
  return apiFetch(`/api/users/${userId}`);
}

// ─────────────────────────────────────────────────────────────────────────────
// DASHBOARD STATS  →  Dashboard.vue
// Composed from multiple endpoints (no single "employee dashboard" endpoint exists).
// ─────────────────────────────────────────────────────────────────────────────

/**
 * Aggregate the data needed for the employee Dashboard stats grid.
 * Calls two endpoints in parallel and combines results.
 *
 * Returns:
 *  - activeProjects   : list of in-progress projects
 *  - stats            : { total, todo, in_progress, completed, blocked }
 *
 * Used by: Dashboard.vue (StatsGrid + Active Assignments)
 *
 * @returns {Promise<{ activeProjects: Array, stats: Object }>}
 */
export async function getEmployeeDashboardData() {
  const [activeProjects, stats] = await Promise.all([
    getActiveProjects(),
    getProjectStats(),
  ]);
  return { activeProjects, stats };
}

/**
 * Update the status of a project milestone.
 * 
 * @param {number|string} milestoneId 
 * @param {string} status - 'upcoming', 'inprogress', or 'completed'
 * @returns {Promise<Object>}
 */
export async function updateMilestoneStatus(milestoneId, status) {
  return apiFetch(`/api/projects/milestones/${milestoneId}`, {
    method: 'PUT',
    body: JSON.stringify({ status })
  });
}