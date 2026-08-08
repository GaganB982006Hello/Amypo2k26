import axios from 'axios'

const API_BASE_URL = import.meta.env.VITE_API_BASE_URL || '/api/v1'

const API = axios.create({
  baseURL: API_BASE_URL,
  headers: { 'Content-Type': 'application/json' }
})

export const api = {
  // Health
  health: () => API.get('/health'),

  // Rubrics
  getRubrics: (params = {}) => API.get('/rubrics', { params }),
  getRubric: (id) => API.get(`/rubrics/${id}`),
  createRubric: (data) => API.post('/rubrics', data),
  deleteRubric: (id) => API.delete(`/rubrics/${id}`),

  // Questions
  getQuestions: (params = {}) => API.get('/questions', { params }),
  getQuestion: (id) => API.get(`/questions/${id}`),
  createQuestion: (data) => API.post('/questions', data),
  deleteQuestion: (id) => API.delete(`/questions/${id}`),

  // Evaluate
  evaluate: (data) => API.post('/evaluate', data),

  // Submissions
  getSubmissions: (params = {}) => API.get('/submissions', { params }),
  getSubmission: (id) => API.get(`/submissions/${id}`),
  deleteSubmission: (id) => API.delete(`/submissions/${id}`),

  // Override
  override: (data) => API.post('/override', data),
  approveSubmission: (id) => API.post(`/approve/${id}`),

  // File ingest
  ingest: (formData) => API.post('/ingest', formData, {
    headers: { 'Content-Type': 'multipart/form-data' }
  }),
}

export default api
