import { NavLink } from 'react-router-dom'
import './Navbar.css'

/** Navigasi antar halaman (React Router). */
export default function Navbar() {
  return (
    <header className="navbar">
      <h1>📚 Buku Saya</h1>
      <nav>
        <NavLink to="/" end>Beranda</NavLink>
        <NavLink to="/stats">Statistik</NavLink>
      </nav>
    </header>
  )
}
