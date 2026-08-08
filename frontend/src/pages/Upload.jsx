import React, { useState } from 'react'
import toast from 'react-hot-toast'
import { api } from '../services/api'

export default function Upload() {
  const [file, setFile] = useState(null)
  const [questionId, setQuestionId] = useState('')
  const [rubricId, setRubricId] = useState('')
  const [loading, setLoading] = useState(false)
  const [result, setResult] = useState(null)

  async function handleSubmit(e) {
    e.preventDefault()
    if (!file) return toast.error('Choose a file')
    setLoading(true)
    try {
      const formData = new FormData()
      formData.append('file', file)
      formData.append('question_id', questionId)
      formData.append('rubric_id', rubricId)
      const res = await api.ingest(formData)
      setResult(res.data)
      toast.success('File ingested and evaluated')
    } catch (err) {
      toast.error(err.response?.data?.detail || 'Upload failed')
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="page-container">
      <div className="page-header">
        <h1 className="page-title">Upload Assessment File</h1>
        <p className="page-subtitle">Ingest PDFs, images, or audio and evaluate them automatically.</p>
      </div>
      <div className="card">
        <form onSubmit={handleSubmit}>
          <div className="form-group">
            <label className="form-label">Question ID</label>
            <input className="form-input" value={questionId} onChange={e => setQuestionId(e.target.value)} placeholder="q-oop-1" required />
          </div>
          <div className="form-group">
            <label className="form-label">Rubric ID</label>
            <input className="form-input" value={rubricId} onChange={e => setRubricId(e.target.value)} placeholder="rubric-cs-general" required />
          </div>
          <div className="form-group">
            <label className="form-label">File</label>
            <input className="form-input" type="file" onChange={e => setFile(e.target.files?.[0] || null)} required />
          </div>
          <button className="btn btn-primary" type="submit" disabled={loading}>{loading ? 'Processing...' : 'Upload & Evaluate'}</button>
        </form>

        {result && (
          <div className="card" style={{ marginTop: 16, background: 'rgba(255,255,255,0.03)' }}>
            <div style={{ fontWeight: 700, marginBottom: 8 }}>Result</div>
            <div>Score: {result.score}/{result.max_score}</div>
            <div style={{ marginTop: 8, color: 'var(--text-muted)' }}>{result.feedback}</div>
          </div>
        )}
      </div>
    </div>
  )
}
