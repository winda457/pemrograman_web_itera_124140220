import { render, screen } from '@testing-library/react'
import userEvent from '@testing-library/user-event'
import { vi } from 'vitest'
import BookForm from '../components/BookForm/BookForm'

describe('BookForm', () => {
  it('menampilkan error dan tidak submit saat kolom kosong', async () => {
    const onSubmit = vi.fn()
    render(<BookForm onSubmit={onSubmit} />)
    await userEvent.click(screen.getByRole('button', { name: /tambah buku/i }))
    expect(screen.getByText('Judul buku wajib diisi')).toBeInTheDocument()
    expect(screen.getByText('Nama penulis wajib diisi')).toBeInTheDocument()
    expect(screen.getByLabelText('Judul')).toHaveClass('input-error')
    expect(onSubmit).not.toHaveBeenCalled()
  })

  it('memanggil onSubmit dengan data valid', async () => {
    const onSubmit = vi.fn()
    render(<BookForm onSubmit={onSubmit} />)
    await userEvent.type(screen.getByLabelText('Judul'), 'Laskar Pelangi')
    await userEvent.type(screen.getByLabelText('Penulis'), 'Andrea Hirata')
    await userEvent.selectOptions(screen.getByLabelText('Status'), 'baca')
    await userEvent.click(screen.getByRole('button', { name: /tambah buku/i }))
    expect(onSubmit).toHaveBeenCalledWith({
      title: 'Laskar Pelangi', author: 'Andrea Hirata', status: 'baca',
    })
  })
})
