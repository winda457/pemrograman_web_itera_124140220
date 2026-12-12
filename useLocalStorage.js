import { useState, useEffect } from 'react'

/**
 * Custom hook #1: state yang otomatis tersimpan di localStorage.
 * @param {string} key - kunci penyimpanan
 * @param {*} initialValue - nilai awal bila belum ada data tersimpan
 */
export default function useLocalStorage(key, initialValue) {
  const [value, setValue] = useState(() => {
    try {
      const stored = localStorage.getItem(key)
      return stored !== null ? JSON.parse(stored) : initialValue
    } catch {
      // Data rusak / localStorage tidak tersedia -> pakai nilai awal
      return initialValue
    }
  })

  // useEffect: sinkronkan ke localStorage setiap nilai berubah
  useEffect(() => {
    try {
      localStorage.setItem(key, JSON.stringify(value))
    } catch {
      // abaikan error kuota / mode privat
    }
  }, [key, value])

  return [value, setValue]
}
