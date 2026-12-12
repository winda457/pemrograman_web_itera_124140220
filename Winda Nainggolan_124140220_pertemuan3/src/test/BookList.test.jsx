import { render, screen } from '@testing-library/react'
import userEvent from '@testing-library/user-event'
import { vi } from 'vitest'
import BookList from '../components/BookList/BookList'

const books = [
  { id: '1', title: 'Bumi', author: 'Tere Liye', status: 'milik' },
  { id: '2', title: 'Dilan', author: 'Pidi Baiq', status: 'beli' },
]

describe('BookList', () => {
  it('merender semua buku', () => {
    render(<BookList books={books} onEdit={() => {}} onDelete={() => {}} />)
    expect(screen.getByText('Bumi')).toBeInTheDocument()
    expect(screen.getByText('Dilan')).toBeInTheDocument()
  })

  it('menampilkan pesan kosong bila tidak ada buku', () => {
    render(<BookList books={[]} onEdit={() => {}} onDelete={() => {}} />)
    expect(screen.getByText(/belum ada buku/i)).toBeInTheDocument()
  })

  it('memanggil onDelete dan onEdit', async () => {
    const onDelete = vi.fn()
    const onEdit = vi.fn()
    render(<BookList books={books} onEdit={onEdit} onDelete={onDelete} />)
    await userEvent.click(screen.getByLabelText('Hapus Bumi'))
    expect(onDelete).toHaveBeenCalledWith('1')
    await userEvent.click(screen.getByLabelText('Edit Dilan'))
    expect(onEdit).toHaveBeenCalledWith(books[1])
  })
})
