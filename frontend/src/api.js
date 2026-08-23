import axios from 'axios'

const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000'

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
})

// API functions
export const submitAssessment = async (assessmentData) => {
  const response = await api.post('/api/assessment', assessmentData)
  return response.data
}

export const getRoadmap = async (roadmapId) => {
  const response = await api.get(`/api/roadmap/${roadmapId}`)
  return response.data
}

export const sendChatMessage = async (message, sessionId = null) => {
  const response = await api.post('/api/chat', {
    message,
    session_id: sessionId,
  })
  return response.data
}

export const getChatHistory = async (sessionId) => {
  const response = await api.get(`/api/chat/${sessionId}/history`)
  return response.data
}

export const getSalaryData = async (role, yoe, location) => {
  const response = await api.get('/api/salary-data', {
    params: { role, yoe, location },
  })
  return response.data
}

export const getTrendingSkills = async (limit = 10) => {
  const response = await api.get('/api/skills/trending', {
    params: { limit },
  })
  return response.data
}

export default api
