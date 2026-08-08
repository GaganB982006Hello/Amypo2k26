import React, { useEffect, useState } from 'react'
import toast from 'react-hot-toast'
import { api } from '../services/api'
import { Spinner } from '../components/UI'

export default function Questions() {
  const [questions, setQuestions] = useState([])
  const [rubrics, setRubrics] = useState([])
  const [loading, setLoading] = useState(true)
  const [form, setForm] = useState({ rubric_id: '', question_text: '', reference_answer: '', subject: 'Computer Science', difficulty: 'medium' })
  const [saving, setSaving] = useState(false)

  useEffect(() => {
    loadData()
  }, [])

  async function loadData() {
    setLoading(true)
    try {
      const [qRes, rRes] = await Promise.all([api.getQuestions(), api.getRubrics()])
      setQuestions(qRes.data)
      setRubrics(rRes.data)
      if (rRes.data[0]) setForm(f => ({ ...f, rubric_id: rRes.data[0].id }))
    } catch (err) {
      toast.error('Unable to load questions')
    } finally {
      setLoading(false)
    }
  }

  async function handleSubmit(e) {
    e.preventDefault()
    setSaving(true)
    try {
      await api.createQuestion(form)
      toast.success('Question created')
      setForm(f => ({ ...f, question_text: '', reference_answer: '' }))
      loadData()
    } catch (err) {
      toast.error(err.response?.data?.detail || 'Failed to create question')
    } finally {
      setSaving(false)
    }
  }

  return (
    <div className="page-container">
      <div className="page-header">
        <h1 className="page-title">Questions Library</h1>
        <p className="page-subtitle">Manage prompt questions and reference answers used by the grading engine.</p>
      </div>

      <div className="grid-2" style={{ alignItems: 'flex-start' }}>
        <div className="card">
          <div className="card-header">
            <h3 className="card-title">Existing Questions</h3>
          </div>
          {loading ? <Spinner text="Loading questions..." /> : (
            <div style={{ display: 'grid', gap: 12 }}>
              {questions.map(q => (
                <div key={q.id} className="card" style={{ padding: 16, background: 'rgba(255,255,255,0.03)' }}>
                  <div style={{ fontWeight: 700, marginBottom: 6 }}>{q.question_text}</div>
                  <div style={{ fontSize: 12, color: 'var(--text-muted)' }}>Subject: {q.subject} · Difficulty: {q.difficulty}</div>
                </div>
              ))}
            </div>
          )}
        </div>

        <div className="card">
          <div className="card-header">
            <h3 className="card-title">Create Question</h3>
          </div>
          <form onSubmit={handleSubmit}>
            <div className="form-group">
              <label className="form-label">Rubric</label>
              <select className="form-select" value={form.rubric_id} onChange={e => setForm(f => ({ ...f, rubric_id: e.target.value }))} required>
                {rubrics.map(r => <option key={r.id} value={r.id}>{r.name}</option>)}
              </select>
            </div>
            <div className="form-group">
              <label className="form-label">Subject</label>
              <input className="form-input" value={form.subject} onChange={e => setForm(f => ({ ...f, subject: e.target.value }))} required />
            </div>
            <div className="form-group">
              <label className="form-label">Difficulty</label>
              <select className="form-select" value={form.difficulty} onChange={e => setForm(f => ({ ...f, difficulty: e.target.value }))}>
                <option value="easy">Easy</option>
                <option value="medium">Medium</option>
                <option value="hard">Hard</option>
              </select>
            </div>
            <div className="form-group">
              <label className="form-label">Question</label>
              <textarea className="form-textarea" value={form.question_text} onChange={e => setForm(f => ({ ...f, question_text: e.target.value }))} required />
            </div>
            <div className="form-group">
              <label className="form-label">Reference Answer</label>
              <textarea className="form-textarea" value={form.reference_answer} onChange={e => setForm(f => ({ ...f, reference_answer: e.target.value }))} required />
            </div>
            <button className="btn btn-primary w-full" type="submit" disabled={saving}>{saving ? 'Creating...' : 'Create Question'}</button>
          </form>
        </div>
      </div>
    </div>
  )
}
