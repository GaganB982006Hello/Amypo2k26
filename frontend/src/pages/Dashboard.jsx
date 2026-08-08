import React, { useState, useEffect } from 'react'
import {
  BarChart3, ClipboardList, BookOpen, FileText,
  AlertTriangle, CheckCircle, Clock, TrendingUp
} from 'lucide-react'
import { api } from '../services/api'
import { Spinner } from '../components/UI'

export default function Dashboard() {
  const [stats, setStats] = useState(null)
  const [loading, setLoading] = useState(true)
  const [recentSubs, setRecentSubs] = useState([])

  useEffect(() => {
    loadDashboard()
  }, [])

  async function loadDashboard() {
    setLoading(true)
    try {
      const [subsRes, rubricRes, qRes] = await Promise.all([
        api.getSubmissions({ limit: 100 }),
        api.getRubrics(),
        api.getQuestions()
      ])

      const subs = subsRes.data
      const evaluated = subs.filter(s => s.status !== 'pending')
      const duplicates = subs.filter(s => s.duplicate_flag)
      const approved = subs.filter(s => s.is_approved)

      const avgScore = evaluated.length > 0
        ? evaluated.reduce((sum, s) => {
            const score = s.final_score ?? s.ai_score ?? 0
            const max = s.max_score ?? 10
            return sum + (score / max * 100)
          }, 0) / evaluated.length
        : 0

      setStats({
        total: subs.length,
        evaluated: evaluated.length,
        duplicates: duplicates.length,
        approved: approved.length,
        avgScore: avgScore.toFixed(1),
        rubrics: rubricRes.data.length,
        questions: qRes.data.length,
      })

      setRecentSubs(subs.slice(0, 5))
    } catch (err) {
      console.error('Dashboard load error:', err)
    } finally {
      setLoading(false)
    }
  }

  if (loading) return <Spinner text="Loading dashboard..." />

  return (
    <div className="page-container">
      {/* Hero Banner */}
      <div className="hero-banner">
        <div className="hero-title">Assessment Intelligence</div>
        <div className="hero-sub">
          AI-powered grading system for HackWithAMYPO 2026 — PS6.
          Evaluate student submissions with rubric-based scoring, instant feedback, and duplicate detection.
        </div>
        <div style={{ display: 'flex', gap: 12, marginTop: 20 }}>
          <a href="/evaluate" className="btn btn-primary">
            <BarChart3 size={16} />
            Evaluate Submission
          </a>
          <a href="/submissions" className="btn btn-secondary">
            <ClipboardList size={16} />
            View All Submissions
          </a>
        </div>
      </div>

      {/* Stat Cards */}
      <div className="stat-grid">
        <div className="stat-card violet">
          <div className="stat-icon violet"><ClipboardList size={20} /></div>
          <div className="stat-label">Total Submissions</div>
          <div className="stat-value">{stats?.total ?? 0}</div>
          <div className="stat-change">{stats?.evaluated} evaluated</div>
        </div>
        <div className="stat-card cyan">
          <div className="stat-icon cyan"><TrendingUp size={20} /></div>
          <div className="stat-label">Average Score</div>
          <div className="stat-value">{stats?.avgScore ?? 0}%</div>
          <div className="stat-change">Across all evaluated</div>
        </div>
        <div className="stat-card red">
          <div className="stat-icon red"><AlertTriangle size={20} /></div>
          <div className="stat-label">Duplicates Flagged</div>
          <div className="stat-value">{stats?.duplicates ?? 0}</div>
          <div className="stat-change">Pending review</div>
        </div>
        <div className="stat-card emerald">
          <div className="stat-icon emerald"><CheckCircle size={20} /></div>
          <div className="stat-label">Instructor Approved</div>
          <div className="stat-value">{stats?.approved ?? 0}</div>
          <div className="stat-change">of {stats?.evaluated} evaluated</div>
        </div>
        <div className="stat-card amber">
          <div className="stat-icon amber"><BookOpen size={20} /></div>
          <div className="stat-label">Rubrics</div>
          <div className="stat-value">{stats?.rubrics ?? 0}</div>
          <div className="stat-change">{stats?.questions} questions</div>
        </div>
      </div>

      {/* Recent Submissions */}
      <div className="table-container">
        <div className="table-header-bar">
          <h3 className="card-title">Recent Submissions</h3>
          <a href="/submissions" className="btn btn-secondary btn-sm">View All →</a>
        </div>

        {recentSubs.length === 0 ? (
          <div className="empty-state" style={{ padding: 48 }}>
            <FileText size={40} style={{ opacity: 0.3, marginBottom: 12 }} />
            <div className="empty-state-title">No submissions yet</div>
            <p style={{ color: 'var(--text-muted)', fontSize: 13 }}>
              Go to Evaluate to submit your first answer
            </p>
          </div>
        ) : (
          <table>
            <thead>
              <tr>
                <th>Student</th>
                <th>Question</th>
                <th>Score</th>
                <th>Grade</th>
                <th>Duplicate</th>
                <th>Status</th>
              </tr>
            </thead>
            <tbody>
              {recentSubs.map(sub => {
                const pct = sub.max_score > 0 ? ((sub.final_score ?? sub.ai_score ?? 0) / sub.max_score * 100) : 0
                const colorClass = pct >= 70 ? 'text-success' : pct >= 45 ? 'text-warning' : 'text-danger'
                return (
                  <tr
                    key={sub.id}
                    className={sub.duplicate_flag ? 'row-duplicate' : ''}
                    onClick={() => window.location.href = `/submissions/${sub.id}`}
                  >
                    <td className="td-primary">{sub.student_name || sub.student_id || 'Anonymous'}</td>
                    <td style={{ maxWidth: 200, overflow: 'hidden', textOverflow: 'ellipsis', whiteSpace: 'nowrap' }}>
                      {sub.question_id}
                    </td>
                    <td>
                      <span className={`font-mono ${colorClass}`}>
                        {(sub.final_score ?? sub.ai_score ?? 0).toFixed(1)}/{sub.max_score ?? 10}
                      </span>
                    </td>
                    <td>
                      <span className="font-mono text-accent">—</span>
                    </td>
                    <td>
                      {sub.duplicate_flag
                        ? <span className="badge badge-danger">⚠ Dup</span>
                        : <span className="badge badge-success">✓ OK</span>
                      }
                    </td>
                    <td>
                      <span className={`badge ${sub.status === 'evaluated' ? 'badge-violet' : sub.status === 'overridden' ? 'badge-warning' : 'badge-info'}`}>
                        {sub.status}
                      </span>
                    </td>
                  </tr>
                )
              })}
            </tbody>
          </table>
        )}
      </div>
    </div>
  )
}
