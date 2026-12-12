import { renderHook, act } from '@testing-library/react'
import useLocalStorage from '../hooks/useLocalStorage'
import useBookStats from '../hooks/useBookStats'

describe('useLocalStorage', () => {
  it('menyimpan nilai ke localStorage', () => {
    const { result } = renderHook(() => useLocalStorage('k', []))
    act(() => result.current[1](['a']))
    expect(JSON.parse(localStorage.getItem('k'))).toEqual(['a'])
  })

  it('membaca nilai yang sudah tersimpan', () => {
    localStorage.setItem('k2', JSON.stringify('halo'))
    const { result } = renderHook(() => useLocalStorage('k2', 'default'))
    expect(result.current[0]).toBe('halo')
  })
})

describe('useBookStats', () => {
  it('menghitung total dan persentase per status', () => {
    const books = [
      { id: '1', status: 'milik' }, { id: '2', status: 'milik' },
      { id: '3', status: 'baca' }, { id: '4', status: 'beli' },
    ]
    const { result } = renderHook(() => useBookStats(books))
    expect(result.current).toMatchObject({ total: 4, milik: 2, baca: 1, beli: 1, percentMilik: 50 })
  })

  it('aman untuk daftar kosong', () => {
    const { result } = renderHook(() => useBookStats([]))
    expect(result.current.total).toBe(0)
    expect(result.current.percentMilik).toBe(0)
  })
})
