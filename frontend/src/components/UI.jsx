import React from 'react'

export function ScoreBar({ score, maxScore, animated = true }) {
  const pct = maxScore > 0 ? (score / maxScore) * 100 : 0
  const colorClass = pct >= 70 ? 'high' : pct >= 45 ? 'mid' : 'low'

  return (
    <div className="score-bar-container">
      <div
        className={`score-bar ${colorClass}`}
        style={{ width: animated ? `${pct}%` : '0%', transition: animated ? 'width 1s ease' : 'none' }}
      />
    </div>
  )
}

export function ScoreDisplay({ score, maxScore, size = 'md' }) {
  const pct = maxScore > 0 ? (score / maxScore) * 100 : 0
  const colorClass = pct >= 70 ? 'high' : pct >= 45 ? 'mid' : 'low'
  const fontSize = size === 'lg' ? 42 : size === 'sm' ? 24 : 32

  return (
    <span className={`score-display ${colorClass}`} style={{ fontSize }}>
      {score?.toFixed(1)}<span style={{ fontSize: '0.5em', opacity: 0.6 }}>/{maxScore}</span>
    </span>
  )
}

export function GradeBadge({ grade, size = 'md' }) {
  const dim = size === 'lg' ? 64 : size === 'sm' ? 36 : 52
  const fs = size === 'lg' ? 22 : size === 'sm' ? 13 : 18

  return (
    <div className={`grade-badge grade-${grade}`} style={{ width: dim, height: dim, fontSize: fs }}>
      {grade}
    </div>
  )
}

export function DuplicateBadge({ flag, similarity }) {
  if (!flag) return (
    <span className="badge badge-success">✓ Original</span>
  )
  return (
    <span className="badge badge-danger">⚠ Duplicate {(similarity * 100).toFixed(0)}%</span>
  )
}

export function StatusBadge({ status }) {
  const map = {
    pending: { cls: 'badge-info', label: '⏳ Pending' },
    evaluated: { cls: 'badge-violet', label: '🧠 Evaluated' },
    overridden: { cls: 'badge-warning', label: '✏️ Overridden' },
  }
  const { cls, label } = map[status] || { cls: 'badge-info', label: status }
  return <span className={`badge ${cls}`}>{label}</span>
}

export function CriterionCard({ criterion }) {
  const pct = criterion.max_score > 0 ? (criterion.score / criterion.max_score) * 100 : 0
  const colorClass = pct >= 70 ? 'high' : pct >= 45 ? 'mid' : 'low'

  return (
    <div className="criterion-card">
      <div className="criterion-header">
        <span className="criterion-name">{criterion.criterion_name}</span>
        <span className={`criterion-score score-display ${colorClass}`} style={{ fontSize: 16 }}>
          {criterion.score?.toFixed(1)}/{criterion.max_score}
        </span>
      </div>
      <ScoreBar score={criterion.score} maxScore={criterion.max_score} />
      <p style={{ fontSize: 12, color: 'var(--text-muted)', marginTop: 8 }}>
        {criterion.feedback}
      </p>
      {criterion.missed_keywords?.length > 0 && (
        <div style={{ marginTop: 8 }}>
          {criterion.missed_keywords.map(kw => (
            <span key={kw} className="keyword-chip">{kw}</span>
          ))}
        </div>
      )}
      <div style={{ display: 'flex', gap: 16, marginTop: 8 }}>
        <span className="text-xs text-muted">
          Semantic: <span className="font-mono">{(criterion.semantic_score * 100).toFixed(0)}%</span>
        </span>
        <span className="text-xs text-muted">
          Keywords: <span className="font-mono">{(criterion.keyword_coverage * 100).toFixed(0)}%</span>
        </span>
      </div>
    </div>
  )
}

export function Spinner({ size = 36, text = '' }) {
  return (
    <div className="loading-container">
      <div className="spinner" style={{ width: size, height: size }} />
      {text && <span>{text}</span>}
    </div>
  )
}

export function EmptyState({ icon: Icon, title, description }) {
  return (
    <div className="empty-state">
      {Icon && <Icon />}
      <div className="empty-state-title">{title}</div>
      <p>{description}</p>
    </div>
  )
}

export function Modal({ title, onClose, children }) {
  return (
    <div className="modal-overlay" onClick={e => e.target === e.currentTarget && onClose()}>
      <div className="modal">
        <div className="modal-header">
          <h3 className="modal-title">{title}</h3>
          <button
            onClick={onClose}
            className="btn btn-secondary btn-icon"
            style={{ width: 32, height: 32 }}
          >✕</button>
        </div>
        {children}
      </div>
    </div>
  )
}
