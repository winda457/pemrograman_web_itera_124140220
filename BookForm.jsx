import { useState, useEffect } from 'react'
import PropTypes from 'prop-types'
import { STATUS, STATUS_LABEL } from '../../constants'
import './BookForm.css'

const EMPTY = { title: '', author: '', status: STATUS.MILIK }

/**
 * Form tambah / edit buku (komponen reusable).
 * Validasi: judul dan penulis wajib diisi, dengan feedback visual.
 */
export default function BookForm({ initialData, onSubmit, onCancel }) {
  const [form, setForm] = useState(initialData || EMPTY)
  const [errors, setErrors] = useState({})

  // Saat masuk mode edit, isi form dengan data buku yang dipilih
  useEffect(() => {
    setForm(initialData || EMPTY)
    setErrors({})
  }, [initialData])

  const validate = () => {
    const next = {}
    if (!form.title.trim()) next.title = 'Judul buku wajib diisi'
    if (!form.author.trim()) next.author = 'Nama penulis wajib diisi'
    return next
  }

  const handleChange = (e) => {
    const { name, value } = e.target
    setForm((prev) => ({ ...prev, [name]: value }))
    // Hapus pesan error begitu pengguna mulai mengetik
    if (errors[name]) setErrors((prev) => ({ ...prev, [name]: undefined }))
  }

  const handleSubmit = (e) => {
    e.preventDefault()
    const found = validate()
    setErrors(found)
    if (Object.keys(found).length > 0) return
    onSubmit({
      title: form.title.trim(),
      author: form.author.trim(),
      status: form.status,
    })
    if (!initialData) setForm(EMPTY)
  }

  return (
    <form className="book-form" onSubmit={handleSubmit} noValidate>
      <h2>{initialData ? 'Edit Buku' : 'Tambah Buku Baru'}</h2>

      <div className="form-group">
        <label htmlFor="title">Judul</label>
        <input
          id="title"
          name="title"
          type="text"
          value={form.title}
          onChange={handleChange}
          className={errors.title ? 'input-error' : ''}
          aria-invalid={Boolean(errors.title)}
          placeholder="Contoh: Laskar Pelangi"
        />
        {errors.title && <span className="error-text" role="alert">{errors.title}</span>}
      </div>

      <div className="form-group">
        <label htmlFor="author">Penulis</label>
        <input
          id="author"
          name="author"
          type="text"
          value={form.author}
          onChange={handleChange}
          className={errors.author ? 'input-error' : ''}
          aria-invalid={Boolean(errors.author)}
          placeholder="Contoh: Andrea Hirata"
        />
        {errors.author && <span className="error-text" role="alert">{errors.author}</span>}
      </div>

      <div className="form-group">
        <label htmlFor="status">Status</label>
        <select id="status" name="status" value={form.status} onChange={handleChange}>
          {Object.values(STATUS).map((s) => (
            <option key={s} value={s}>{STATUS_LABEL[s]}</option>
          ))}
        </select>
      </div>

      <div className="form-actions">
        <button type="submit" className="btn btn-primary">
          {initialData ? 'Simpan Perubahan' : 'Tambah Buku'}
        </button>
        {onCancel && (
          <button type="button" className="btn btn-secondary" onClick={onCancel}>
            Batal
          </button>
        )}
      </div>
    </form>
  )
}

BookForm.propTypes = {
  initialData: PropTypes.shape({
    id: PropTypes.string,
    title: PropTypes.string,
    author: PropTypes.string,
    status: PropTypes.oneOf(Object.values(STATUS)),
  }),
  onSubmit: PropTypes.func.isRequired,
  onCancel: PropTypes.func,
}
BookForm.defaultProps = { initialData: null, onCancel: null }
