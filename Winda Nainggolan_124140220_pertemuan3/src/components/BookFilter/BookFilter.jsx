import PropTypes from 'prop-types'
import { STATUS, STATUS_LABEL } from '../../constants'
import './BookFilter.css'

/** Kolom pencarian + tombol filter status (komponen reusable). */
export default function BookFilter({ filterStatus, onFilterChange, searchQuery, onSearchChange }) {
  const options = ['semua', ...Object.values(STATUS)]
  return (
    <div className="book-filter">
      <input
        type="search"
        className="search-input"
        placeholder="Cari judul atau penulis..."
        aria-label="Cari buku"
        value={searchQuery}
        onChange={(e) => onSearchChange(e.target.value)}
      />
      <div className="filter-buttons" role="group" aria-label="Filter status">
        {options.map((opt) => (
          <button
            key={opt}
            type="button"
            className={`chip ${filterStatus === opt ? 'chip-active' : ''}`}
            aria-pressed={filterStatus === opt}
            onClick={() => onFilterChange(opt)}
          >
            {opt === 'semua' ? 'Semua' : STATUS_LABEL[opt]}
          </button>
        ))}
      </div>
    </div>
  )
}

BookFilter.propTypes = {
  filterStatus: PropTypes.string.isRequired,
  onFilterChange: PropTypes.func.isRequired,
  searchQuery: PropTypes.string.isRequired,
  onSearchChange: PropTypes.func.isRequired,
}
