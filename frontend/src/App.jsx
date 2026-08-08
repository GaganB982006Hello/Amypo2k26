import React, { useEffect, useState } from 'react'
import { BrowserRouter, Routes, Route, Navigate } from 'react-router-dom'
import { Sidebar } from './components/Sidebar'
import Dashboard from './pages/Dashboard'
import Evaluate from './pages/Evaluate'
import Submissions from './pages/Submissions'
import Questions from './pages/Questions'
import Rubrics from './pages/Rubrics'
import Upload from './pages/Upload'
import { api } from './services/api'

function AppShell() {
  const [systemStatus, setSystemStatus] = useState({ model_loaded: false })

  useEffect(() => {
    api.health().then(res => setSystemStatus(res.data)).catch(() => setSystemStatus({ model_loaded: false }))
  }, [])

  return (
    <div className="app-layout">
      <Sidebar systemStatus={systemStatus} />
      <main className="main-content">
        <Routes>
          <Route path="/" element={<Dashboard />} />
          <Route path="/evaluate" element={<Evaluate />} />
          <Route path="/submissions" element={<Submissions />} />
          <Route path="/questions" element={<Questions />} />
          <Route path="/rubrics" element={<Rubrics />} />
          <Route path="/upload" element={<Upload />} />
          <Route path="*" element={<Navigate to="/" replace />} />
        </Routes>
      </main>
    </div>
  )
}

export default function App() {
  return (
    <BrowserRouter>
      <AppShell />
    </BrowserRouter>
  )
}
