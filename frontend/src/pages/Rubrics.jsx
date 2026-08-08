import React, { useEffect, useState } from 'react'
import toast from 'react-hot-toast'
import { api } from '../services/api'
import { Spinner } from '../components/UI'

export default function Rubrics() {
  const [rubrics, setRubrics] = useState([])
  const [loading, setLoading] = useState(true)
  const [form, setForm] = useState({ name: '', subject: 'Computer Science', description: '', criteria: [{ name: 'Core Concept', description: '', max_score: 5, keywords: ['concept'] }] })
  const [saving, setSaving] = useState(false)

  useEffect(() => {
    loadData()
  }, [])

  async function loadData() {
    setLoading(true)
    try {
      const res = await api.getRubrics()
      setRubrics(res.data)
    } catch (err) {
      toast.error('Unable to load rubrics')
    } finally {
      setLoading(false)
    }
  }

  async function handleSubmit(e) {
    e.preventDefault()
    setSaving(true)
    try {
      await api.createRubric(form)
      toast.success('Rubric created')
      setForm(f => ({ ...f, name: '', description: '', criteria: [{ name: 'Core Concept', description: '', max_score: 5, keywords: ['concept'] }] }))
      loadData()
    } catch (err) {
      toast.error(err.response?.data?.detail || 'Failed to create rubric')
    } finally {
      setSaving(false)
    }
  }

  return (
    <div className="page-container">
      <div className="page-header">
        <h1 className="page-title">Rubrics Library</h1>
        <p className="page-subtitle">Create and review grading rubrics that structure evaluation criteria.</p>
      </div>

      <div className="grid-2" style={{ alignItems: 'flex-start' }}>
        <div className="card">
          <div className="card-header">
            <h3 className="card-title">Existing Rubrics</h3>
          </div>
          {loading ? <Spinner text="Loading rubrics..." /> : (
            <div style={{ display: 'grid', gap: 12 }}>
              {rubrics.map(r => (
                <div key={r.id} className="card" style={{ padding: 16, background: 'rgba(255,255,255,0.03)' }}>
                  <div style={{ fontWeight: 700, marginBottom: 4 }}>{r.name}</div>
                  <div style={{ fontSize: 12, color: 'var(--text-muted)' }}>{r.description || 'No description'}</div>
                  <div style={{ fontSize: 12, color: 'var(--text-accent)', marginTop: 6 }}>Max score: {r.total_max_score}</div>
                </div>
              ))}
            </div>
          )}
        </div>

        <div className="card">
          <div className="card-header">
            <h3 className="card-title">Create Rubric</h3>
          </div>
          <form onSubmit={handleSubmit}>
            <div className="form-group">
              <label className="form-label">Name</label>
              <input className="form-input" value={form.name} onChange={e => setForm(f => ({ ...f, name: e.target.value }))} required />
            </div>
            <div className="form-group">
              <label className="form-label">Subject</label>
              <input className="form-input" value={form.subject} onChange={e => setForm(f => ({ ...f, subject: e.target.value }))} required />
            </div>
            <div className="form-group">
              <label className="form-label">Description</label>
              <textarea className="form-textarea" value={form.description} onChange={e => setForm(f => ({ ...f, description: e.target.value }))} />
            </div>
            <div className="form-group">
              <label className="form-label">Criteria JSON</label>
              <textarea className="form-textarea" value={JSON.stringify(form.criteria, null, 2)} onChange={e => setForm(f => ({ ...f, criteria: JSON.parse(e.target.value || '[]') }))} style={{ minHeight: 160 }} />
            </div>
            <button className="btn btn-primary w-full" type="submit" disabled={saving}>{saving ? 'Creating...' : 'Create Rubric'}</button>
          </form>
        </div>
      </div>
    </div>
  )
}
