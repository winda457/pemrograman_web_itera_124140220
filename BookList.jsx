import PropTypes from 'prop-types'
import { STATUS, STATUS_LABEL } from '../../constants'
import './BookList.css'

/** Satu kartu buku (komponen reusable). */
export function BookItem({ book, onEdit, onDelete }) {
  return (
    <li className="book-item">
      <div className="book-info">
        <h3>{book.title}</h3>
        <p>oleh {book.author}</p>
        <span className={`badge badge-${book.status}`}>{STATUS_LABEL[book.status]}</span>
      </div>
      <div className="book-actions">
        <button type="button" className="btn btn-secondary" onClick={() => onEdit(book)} aria-label={`Edit ${book.title}`}>Edit</button>
        <button type="button" className="btn btn-danger" onClick={() => onDelete(book.id)} aria-label={`Hapus ${book.title}`}>Hapus</button>
      </div>
    </li>
  )
}

const bookShape = PropTypes.shape({
  id: PropTypes.string.isRequired,
  title: PropTypes.string.isRequired,
  author: PropTypes.string.isRequired,
  status: PropTypes.oneOf(Object.values(STATUS)).isRequired,
})

BookItem.propTypes = {
  book: bookShape.isRequired,
  onEdit: PropTypes.func.isRequired,
  onDelete: PropTypes.func.isRequired,
}

/** Daftar buku; menampilkan pesan kosong bila tidak ada hasil. */
export default function BookList({ books, onEdit, onDelete }) {
  if (books.length === 0) {
    return <p className="empty-state">Belum ada buku yang cocok.</p>
  }
  return (
    <ul className="book-list">
      {books.map((b) => (
        <BookItem key={b.id} book={b} onEdit={onEdit} onDelete={onDelete} />
      ))}
    </ul>
  )
}

BookList.propTypes = {
  books: PropTypes.arrayOf(bookShape).isRequired,
  onEdit: PropTypes.func.isRequired,
  onDelete: PropTypes.func.isRequired,
}
