import { createContext, useContext, useCallback, useMemo } from 'react'
import PropTypes from 'prop-types'
import useLocalStorage from '../hooks/useLocalStorage'

const BookContext = createContext(null)

/**
 * Provider Context API: menyimpan daftar buku, filter status, dan kata kunci
 * pencarian, lalu menyediakan fungsi CRUD ke seluruh aplikasi.
 */
export function BookProvider({ children }) {
  const [books, setBooks] = useLocalStorage('books', [])
  const [filterStatus, setFilterStatus] = useLocalStorage('filterStatus', 'semua')
  const [searchQuery, setSearchQuery] = useLocalStorage('searchQuery', '')

  const addBook = useCallback(
    (book) => {
      setBooks((prev) => [...prev, { ...book, id: crypto.randomUUID() }])
    },
    [setBooks],
  )

  const updateBook = useCallback(
    (id, changes) => {
      setBooks((prev) => prev.map((b) => (b.id === id ? { ...b, ...changes } : b)))
    },
    [setBooks],
  )

  const deleteBook = useCallback(
    (id) => {
      setBooks((prev) => prev.filter((b) => b.id !== id))
    },
    [setBooks],
  )

  // Buku hasil filter status + pencarian judul/penulis
  const filteredBooks = useMemo(() => {
    const q = searchQuery.trim().toLowerCase()
    return books.filter((b) => {
      const matchStatus = filterStatus === 'semua' || b.status === filterStatus
      const matchSearch =
        q === '' ||
        b.title.toLowerCase().includes(q) ||
        b.author.toLowerCase().includes(q)
      return matchStatus && matchSearch
    })
  }, [books, filterStatus, searchQuery])

  const value = {
    books,
    filteredBooks,
    filterStatus,
    setFilterStatus,
    searchQuery,
    setSearchQuery,
    addBook,
    updateBook,
    deleteBook,
  }

  return <BookContext.Provider value={value}>{children}</BookContext.Provider>
}

BookProvider.propTypes = { children: PropTypes.node.isRequired }

// eslint-disable-next-line react-refresh/only-export-components
export function useBooks() {
  const ctx = useContext(BookContext)
  if (!ctx) throw new Error('useBooks harus dipakai di dalam BookProvider')
  return ctx
}
