import { NavLink } from 'react-router-dom'
import './Navbar.css'

/**
 * Navigasi antar halaman memakai NavLink (otomatis memberi class "active" pada halaman aktif).
 */
export default function Navbar() {
  const linkClass = ({ isActive }) => (isActive ? 'nav-link nav-link--active' : 'nav-link')

  return (
    <header className="navbar">
      <div className="navbar__inner">
        <div className="navbar__brand">
          <span className="navbar__logo" aria-hidden="true">📖</span>
          <span>Rak Bukuku</span>
        </div>
        <nav className="navbar__links" aria-label="Navigasi utama">
          <NavLink to="/" end className={linkClass}>
            Beranda
          </NavLink>
          <NavLink to="/stats" className={linkClass}>
            Statistik
          </NavLink>
        </nav>
      </div>
    </header>
  )
}
