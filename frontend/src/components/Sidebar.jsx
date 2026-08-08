import React from 'react'
import { NavLink, useLocation } from 'react-router-dom'
import {
  LayoutDashboard, FileText, BookOpen, ClipboardList,
  Upload, Settings, Activity, ChevronRight
} from 'lucide-react'

const navItems = [
  { label: 'Dashboard', icon: LayoutDashboard, path: '/' },
  { label: 'Evaluate', icon: Activity, path: '/evaluate' },
  { label: 'Submissions', icon: ClipboardList, path: '/submissions' },
  { label: 'Upload File', icon: Upload, path: '/upload' },
]

const libraryItems = [
  { label: 'Questions', icon: FileText, path: '/questions' },
  { label: 'Rubrics', icon: BookOpen, path: '/rubrics' },
]

export function Sidebar({ systemStatus }) {
  return (
    <aside className="sidebar">
      {/* Logo */}
      <div className="sidebar-logo">
        <div className="sidebar-logo-text">AMYPO AI</div>
        <div className="sidebar-logo-sub">Assessment Intelligence</div>
      </div>

      {/* Navigation */}
      <nav className="sidebar-nav">
        <div className="nav-section-label">Main</div>
        {navItems.map(item => (
          <NavLink
            key={item.path}
            to={item.path}
            end={item.path === '/'}
            className={({ isActive }) => `nav-item ${isActive ? 'active' : ''}`}
          >
            <item.icon size={18} />
            <span>{item.label}</span>
          </NavLink>
        ))}

        <div className="nav-section-label">Library</div>
        {libraryItems.map(item => (
          <NavLink
            key={item.path}
            to={item.path}
            className={({ isActive }) => `nav-item ${isActive ? 'active' : ''}`}
          >
            <item.icon size={18} />
            <span>{item.label}</span>
          </NavLink>
        ))}
      </nav>

      {/* Footer */}
      <div className="sidebar-footer">
        <div className="status-indicator">
          <div className="status-dot" />
          <span>
            {systemStatus?.model_loaded ? 'AI Model Ready' : 'Loading Model...'}
          </span>
        </div>
        <div style={{ marginTop: 8, fontSize: 11, color: 'var(--text-muted)' }}>
          v1.0.0 · No paid APIs · ≤8GB RAM
        </div>
      </div>
    </aside>
  )
}
