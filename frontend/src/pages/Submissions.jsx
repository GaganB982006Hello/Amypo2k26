import React, { useEffect, useState } from 'react'
import { FileText, CheckCircle2, AlertTriangle } from 'lucide-react'
import toast from 'react-hot-toast'
import { api } from '../services/api'
import { Spinner, StatusBadge } from '../components/UI'

export default function Submissions() {
  const [submissions, setSubmissions] = useState([])
  const [questions, setQuestions] = useState([])
  const [loading, setLoading] = useState(true)
  const [overrideForm, setOverrideForm] = useState({ submission_id: '', instructor_score: '', instructor_note: '' })
  const [submitting, setSubmitting] = useState(false)

  useEffect(() => {
    loadData()
  }, [])

  async function loadData() {
    setLoading(true)
    try {
      const [subRes, qRes] = await Promise.all([api.getSubmissions({ limit: 100 }), api.getQuestions()])
      setSubmissions(subRes.data)
      setQuestions(qRes.data)
    } catch (err) {
      toast.error('Unable to load submissions')
    } finally {
      setLoading(false)
    }
  }

  async function handleOverride(e) {
    e.preventDefault()
    setSubmitting(true)
    try {
      await api.override({
        submission_id: overrideForm.submission_id,
        instructor_score: Number(overrideForm.instructor_score),
        instructor_note: overrideForm.instructor_note || 'Reviewed by instructor',
        override_by: 'instructor'
      })
      toast.success('Override saved')
      setOverrideForm({ submission_id: '', instructor_score: '', instructor_note: '' })
      loadData()
    } catch (err) {
      toast.error(err.response?.data?.detail || 'Override failed')
    } finally {
      setSubmitting(false)
    }
  }

  const questionMap = Object.fromEntries(questions.map(q => [q.id, q]))

  return (
    <div className="page-container">
      <div className="page-header">
        <h1 className="page-title">Submission Review</h1>
        <p className="page-subtitle">Inspect scored submissions, duplicate flags, and instructor overrides.</p>
      </div>

      <div className="grid-2" style={{ alignItems: 'flex-start' }}>
        <div className="card">
          <div className="card-header">
            <h3 className="card-title">All Submissions</h3>
          </div>
          {loading ? <Spinner text="Loading submissions..." /> : (
            <div className="table-container">
              <table>
                <thead>
                  <tr>
                    <th>Student</th>
                    <th>Question</th>
                    <th>Score</th>
                    <th>Status</th>
                    <th>Dup</th>
                  </tr>
                </thead>
                <tbody>
                  {submissions.map(sub => (
                    <tr key={sub.id} onClick={() => setOverrideForm(f => ({ ...f, submission_id: sub.id }))}>
                      <td>{sub.student_name || sub.student_id || 'Anonymous'}</td>
                      <td>{questionMap[sub.question_id]?.question_text?.slice(0, 50) || sub.question_id}</td>
                      <td>{sub.final_score?.toFixed(1) || sub.ai_score?.toFixed(1) || '—'}/{sub.max_score ?? 10}</td>
                      <td><StatusBadge status={sub.status} /></td>
                      <td>{sub.duplicate_flag ? <span className="badge badge-danger">⚠</span> : <span className="badge badge-success">✓</span>}</td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          )}
        </div>

        <div className="card">
          <div className="card-header">
            <h3 className="card-title">Instructor Override</h3>
          </div>
          <form onSubmit={handleOverride}>
            <div className="form-group">
              <label className="form-label">Submission ID</label>
              <input className="form-input" value={overrideForm.submission_id} onChange={e => setOverrideForm(f => ({ ...f, submission_id: e.target.value }))} placeholder="Paste a submission id" required />
            </div>
            <div className="form-group">
              <label className="form-label">Instructor Score</label>
              <input className="form-input" type="number" value={overrideForm.instructor_score} onChange={e => setOverrideForm(f => ({ ...f, instructor_score: e.target.value }))} required />
            </div>
            <div className="form-group">
              <label className="form-label">Note</label>
              <textarea className="form-textarea" value={overrideForm.instructor_note} onChange={e => setOverrideForm(f => ({ ...f, instructor_note: e.target.value }))} placeholder="Reason for override" />
            </div>
            <button className="btn btn-primary w-full" type="submit" disabled={submitting}>
              {submitting ? 'Saving...' : 'Save Override'}
            </button>
          </form>
        </div>
      </div>
    </div>
  )
}
