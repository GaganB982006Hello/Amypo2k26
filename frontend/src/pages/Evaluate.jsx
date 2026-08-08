import React, { useState, useEffect } from 'react'
import { useNavigate } from 'react-router-dom'
import { Send, Brain, AlertTriangle } from 'lucide-react'
import toast from 'react-hot-toast'
import { api } from '../services/api'
import { ScoreDisplay, GradeBadge, CriterionCard, ScoreBar, DuplicateBadge, Spinner } from '../components/UI'

export default function Evaluate() {
  const navigate = useNavigate()
  const [questions, setQuestions] = useState([])
  const [rubrics, setRubrics] = useState([])
  const [loading, setLoading] = useState(false)
  const [result, setResult] = useState(null)

  const [form, setForm] = useState({
    question_id: '',
    rubric_id: '',
    answer_text: '',
    student_name: '',
    student_id: '',
  })

  useEffect(() => {
    Promise.all([api.getQuestions(), api.getRubrics()]).then(([qRes, rRes]) => {
      setQuestions(qRes.data)
      setRubrics(rRes.data)
      // Auto-select first question and its rubric
      if (qRes.data.length > 0) {
        const q = qRes.data[0]
        setForm(f => ({ ...f, question_id: q.id, rubric_id: q.rubric_id }))
      }
    })
  }, [])

  function handleQuestionChange(e) {
    const qId = e.target.value
    const q = questions.find(q => q.id === qId)
    setForm(f => ({ ...f, question_id: qId, rubric_id: q?.rubric_id || f.rubric_id }))
  }

  async function handleSubmit(e) {
    e.preventDefault()
    if (!form.answer_text.trim()) {
      toast.error('Please enter an answer')
      return
    }
    setLoading(true)
    setResult(null)
    try {
      const res = await api.evaluate(form)
      setResult(res.data)
      toast.success('Evaluation complete!')
    } catch (err) {
      toast.error(err.response?.data?.detail || 'Evaluation failed')
    } finally {
      setLoading(false)
    }
  }

  const selectedQuestion = questions.find(q => q.id === form.question_id)
  const selectedRubric = rubrics.find(r => r.id === form.rubric_id)

  return (
    <div className="page-container">
      <div className="page-header">
        <h1 className="page-title">Evaluate Submission</h1>
        <p className="page-subtitle">
          Submit a student answer for AI-powered rubric-based evaluation
        </p>
      </div>

      <div className="grid-2" style={{ alignItems: 'flex-start' }}>
        {/* Submission Form */}
        <div>
          <div className="card">
            <div className="card-header">
              <h3 className="card-title"><Brain size={18} style={{ display: 'inline', marginRight: 8 }} />Submit Answer</h3>
            </div>

            <form onSubmit={handleSubmit}>
              <div className="grid-2">
                <div className="form-group">
                  <label className="form-label">Student Name</label>
                  <input
                    className="form-input"
                    placeholder="John Doe"
                    value={form.student_name}
                    onChange={e => setForm(f => ({ ...f, student_name: e.target.value }))}
                  />
                </div>
                <div className="form-group">
                  <label className="form-label">Student ID</label>
                  <input
                    className="form-input"
                    placeholder="STU-001"
                    value={form.student_id}
                    onChange={e => setForm(f => ({ ...f, student_id: e.target.value }))}
                  />
                </div>
              </div>

              <div className="form-group">
                <label className="form-label">Question *</label>
                <select className="form-select" value={form.question_id} onChange={handleQuestionChange} required>
                  <option value="">Select a question...</option>
                  {questions.map(q => (
                    <option key={q.id} value={q.id}>
                      [{q.difficulty.toUpperCase()}] {q.question_text.slice(0, 80)}...
                    </option>
                  ))}
                </select>
              </div>

              {selectedQuestion && (
                <div style={{
                  background: 'var(--bg-input)',
                  border: '1px solid var(--border-accent)',
                  borderRadius: 'var(--radius-md)',
                  padding: 14,
                  marginBottom: 16,
                  fontSize: 13,
                  color: 'var(--text-secondary)',
                  lineHeight: 1.7
                }}>
                  <span style={{ color: 'var(--text-accent)', fontWeight: 600 }}>Q: </span>
                  {selectedQuestion.question_text}
                </div>
              )}

              <div className="form-group">
                <label className="form-label">Rubric *</label>
                <select className="form-select" value={form.rubric_id} onChange={e => setForm(f => ({ ...f, rubric_id: e.target.value }))} required>
                  <option value="">Select rubric...</option>
                  {rubrics.map(r => (
                    <option key={r.id} value={r.id}>{r.name} (max {r.total_max_score} pts)</option>
                  ))}
                </select>
              </div>

              <div className="form-group">
                <label className="form-label">Student Answer *</label>
                <textarea
                  className="form-textarea"
                  placeholder="Enter the student's answer here..."
                  value={form.answer_text}
                  onChange={e => setForm(f => ({ ...f, answer_text: e.target.value }))}
                  style={{ minHeight: 180 }}
                  required
                />
                <p className="hint-text">{form.answer_text.length} characters</p>
              </div>

              <button className="btn btn-primary w-full btn-lg" type="submit" disabled={loading}>
                {loading ? <><span className="spinner" style={{ width: 20, height: 20, borderWidth: 2 }} /> Evaluating...</>
                  : <><Send size={18} /> Evaluate with AI</>}
              </button>
            </form>
          </div>

          {/* Rubric Info */}
          {selectedRubric && (
            <div className="card" style={{ marginTop: 16 }}>
              <h3 className="card-title" style={{ marginBottom: 12 }}>
                📋 {selectedRubric.name}
              </h3>
              {selectedRubric.criteria?.map((c, i) => (
                <div key={i} style={{ display: 'flex', justifyContent: 'space-between', padding: '8px 0', borderBottom: '1px solid var(--border-primary)' }}>
                  <div>
                    <div style={{ fontSize: 13, color: 'var(--text-primary)', fontWeight: 500 }}>{c.name}</div>
                    <div style={{ fontSize: 11, color: 'var(--text-muted)' }}>{c.description?.slice(0, 80)}</div>
                  </div>
                  <span className="font-mono" style={{ color: 'var(--text-accent)', fontSize: 14 }}>{c.max_score}pts</span>
                </div>
              ))}
              <div style={{ display: 'flex', justifyContent: 'flex-end', paddingTop: 8, fontWeight: 700, color: 'var(--text-primary)' }}>
                Total: {selectedRubric.total_max_score} pts
              </div>
            </div>
          )}
        </div>

        {/* Results Panel */}
        <div>
          {loading && (
            <div className="card">
              <Spinner text="AI is evaluating your submission..." />
            </div>
          )}

          {result && !loading && (
            <>
              {/* Score Summary */}
              <div className="card" style={{ marginBottom: 16 }}>
                <div style={{ display: 'flex', alignItems: 'center', gap: 20, marginBottom: 16 }}>
                  <GradeBadge grade={result.grade} size="lg" />
                  <div>
                    <ScoreDisplay score={result.score} maxScore={result.max_score} size="lg" />
                    <div style={{ fontSize: 13, color: 'var(--text-muted)', marginTop: 4 }}>
                      {result.percentage}% · {result.grade}
                    </div>
                  </div>
                  <div style={{ marginLeft: 'auto' }}>
                    <DuplicateBadge flag={result.duplicate_flag} similarity={result.duplicate_similarity} />
                  </div>
                </div>
                <ScoreBar score={result.score} maxScore={result.max_score} />

                {result.duplicate_flag && (
                  <div style={{
                    marginTop: 12, padding: 12,
                    background: 'rgba(239,68,68,0.08)',
                    border: '1px solid rgba(239,68,68,0.2)',
                    borderRadius: 'var(--radius-md)',
                    display: 'flex', alignItems: 'center', gap: 8, fontSize: 13
                  }}>
                    <AlertTriangle size={16} color="var(--accent-danger)" />
                    <span style={{ color: 'var(--accent-danger)' }}>
                      Potential duplicate detected ({(result.duplicate_similarity * 100).toFixed(0)}% similarity).
                      Original: {result.duplicate_of}
                    </span>
                  </div>
                )}

                <div style={{ marginTop: 16, display: 'flex', gap: 8 }}>
                  <button
                    className="btn btn-secondary btn-sm"
                    onClick={() => navigate(`/submissions/${result.submission_id}`)}
                  >
                    View Full Report →
                  </button>
                </div>
              </div>

              {/* Criteria Breakdown */}
              <div className="card" style={{ marginBottom: 16 }}>
                <h3 className="card-title" style={{ marginBottom: 12 }}>Criterion Breakdown</h3>
                {result.criteria_breakdown?.map((c, i) => (
                  <CriterionCard key={i} criterion={c} />
                ))}
              </div>

              {/* Feedback */}
              <div className="card">
                <h3 className="card-title" style={{ marginBottom: 12 }}>📝 Structured Feedback</h3>
                <div className="feedback-box">{result.feedback}</div>
              </div>
            </>
          )}

          {!result && !loading && (
            <div className="card">
              <div className="empty-state" style={{ padding: 60 }}>
                <Brain size={48} style={{ opacity: 0.2, marginBottom: 16 }} />
                <div className="empty-state-title">Ready to Evaluate</div>
                <p style={{ color: 'var(--text-muted)', fontSize: 13 }}>
                  Fill in the form and click "Evaluate with AI" to get instant results
                </p>
              </div>
            </div>
          )}
        </div>
      </div>
    </div>
  )
}
