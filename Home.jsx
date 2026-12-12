import { useState } from 'react'
import BookForm from '../../components/BookForm/BookForm'
import BookList from '../../components/BookList/BookList'
import BookFilter from '../../components/BookFilter/BookFilter'
import { useBooks } from '../../context/BookContext'
import './Home.css'

/** Halaman utama: form, filter/pencarian, dan daftar buku. */
export default function Home() {
  const {
    filteredBooks, filterStatus, setFilterStatus, searchQuery, setSearchQuery,
    addBook, updateBook, deleteBook,
  } = useBooks()
  const [editingBook, setEditingBook] = useState(null)

  const handleSubmit = (data) => {
    if (editingBook) {
      updateBook(editingBook.id, data)
      setEditingBook(null)
    } else {
      addBook(data)
    }
  }

  const handleDelete = (id) => {
    if (window.confirm('Yakin ingin menghapus buku ini?')) {
      deleteBook(id)
      if (editingBook?.id === id) setEditingBook(null)
    }
  }

  return (
    <main className="home">
      <section className="home-form">
        <BookForm
          initialData={editingBook}
          onSubmit={handleSubmit}
          onCancel={editingBook ? () => setEditingBook(null) : null}
        />
      </section>
      <section className="home-list">
        <BookFilter
          filterStatus={filterStatus}
          onFilterChange={setFilterStatus}
          searchQuery={searchQuery}
          onSearchChange={setSearchQuery}
        />
        <BookList books={filteredBooks} onEdit={setEditingBook} onDelete={handleDelete} />
      </section>
    </main>
  )
}
