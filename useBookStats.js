import { useMemo } from 'react'
import { STATUS } from '../constants'

/**
 * Custom hook #2: menghitung statistik koleksi buku.
 * @param {Array} books - daftar buku
 */
export default function useBookStats(books) {
  return useMemo(() => {
    const total = books.length
    const milik = books.filter((b) => b.status === STATUS.MILIK).length
    const baca = books.filter((b) => b.status === STATUS.BACA).length
    const beli = books.filter((b) => b.status === STATUS.BELI).length
    const percent = (n) => (total === 0 ? 0 : Math.round((n / total) * 100))
    return {
      total,
      milik,
      baca,
      beli,
      percentMilik: percent(milik),
      percentBaca: percent(baca),
      percentBeli: percent(beli),
    }
  }, [books])
}
