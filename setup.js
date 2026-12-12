import '@testing-library/jest-dom/vitest'
import { afterEach } from 'vitest'
import { cleanup } from '@testing-library/react'

// Bersihkan DOM dan localStorage setiap selesai test
afterEach(() => {
  cleanup()
  localStorage.clear()
})
