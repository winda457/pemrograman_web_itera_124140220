import PropTypes from 'prop-types'
import { useBooks } from '../../context/BookContext'
import useBookStats from '../../hooks/useBookStats'
import { STATUS_LABEL } from '../../constants'
import './Stats.css'

function StatCard({ label, value, percent, className }) {
  return (
    <div className={`stat-card ${className}`}>
      <span className="stat-value">{value}</span>
      <span className="stat-label">{label}</span>
      {percent !== undefined && (
        <div className="stat-bar" aria-hidden="true"><div style={{ width: `${percent}%` }} /></div>
      )}
    </div>
  )
}
StatCard.propTypes = {
  label: PropTypes.string.isRequired,
  value: PropTypes.number.isRequired,
  percent: PropTypes.number,
  className: PropTypes.string,
}
StatCard.defaultProps = { percent: undefined, className: '' }

/** Halaman statistik koleksi buku. */
export default function Stats() {
  const { books } = useBooks()
  const s = useBookStats(books)
  return (
    <main className="stats">
      <h2>Statistik Koleksi</h2>
      <div className="stats-grid">
        <StatCard label="Total Buku" value={s.total} className="stat-total" />
        <StatCard label={STATUS_LABEL.milik} value={s.milik} percent={s.percentMilik} className="stat-milik" />
        <StatCard label={STATUS_LABEL.baca} value={s.baca} percent={s.percentBaca} className="stat-baca" />
        <StatCard label={STATUS_LABEL.beli} value={s.beli} percent={s.percentBeli} className="stat-beli" />
      </div>
    </main>
  )
}
