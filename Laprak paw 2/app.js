const STORAGE_KEY = 'ruangStudi.tasks.v1';
const PRIORITY_LABELS = { low: 'Santai', medium: 'Sedang', high: 'Penting' };
const DEFAULT_QUOTE = 'Satu langkah kecil hari ini lebih berarti daripada rencana besar yang tertunda.';

const escapeHtml = (value = '') => String(value).replace(/[&<>"']/g, (character) => ({
  '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;'
}[character]));

const dateOffset = (days) => {
  const date = new Date();
  date.setDate(date.getDate() + days);
  return `${date.getFullYear()}-${String(date.getMonth() + 1).padStart(2, '0')}-${String(date.getDate()).padStart(2, '0')}`;
};

class TaskItem {
  constructor({ id = crypto.randomUUID?.() ?? `${Date.now()}-${Math.random()}`, title, course = '', dueDate = '', priority = 'medium', completed = false, createdAt = new Date().toISOString() }) {
    this.id = id;
    this.title = title;
    this.course = course;
    this.dueDate = dueDate;
    this.priority = priority;
    this.completed = completed;
    this.createdAt = createdAt;
  }
}

class DashboardApp {
  constructor() {
    this.tasks = this.loadTasks();
    this.activeFilter = 'all';
    this.searchQuery = '';
    this.editingTaskId = null;
    this.toastTimer = null;
    this.dialog = document.querySelector('#task-dialog');
    this.form = document.querySelector('#task-form');
    this.bindEvents();
    this.render();
    this.renderDate();
    this.loadQuote();
  }

  loadTasks() {
    try {
      const savedTasks = JSON.parse(localStorage.getItem(STORAGE_KEY));
      if (Array.isArray(savedTasks)) return savedTasks.map((task) => new TaskItem(task));
    } catch (error) {
      console.warn('Data tugas lokal tidak dapat dibaca.', error);
    }

    return [
      new TaskItem({ id: 'sample-1', title: 'Menyelesaikan laporan praktikum', course: 'Pemrograman Web', dueDate: dateOffset(1), priority: 'high' }),
      new TaskItem({ id: 'sample-2', title: 'Membaca materi minggu ke-5', course: 'Basis Data', dueDate: dateOffset(3), priority: 'medium' }),
      new TaskItem({ id: 'sample-3', title: 'Merapikan catatan perkuliahan', course: 'Kalkulus', dueDate: dateOffset(5), priority: 'low', completed: true })
    ];
  }

  bindEvents() {
    document.querySelector('#add-task-button').addEventListener('click', () => this.openDialog());
    document.querySelector('#close-dialog').addEventListener('click', () => this.dialog.close());
    document.querySelector('#cancel-dialog').addEventListener('click', () => this.dialog.close());
    this.form.addEventListener('submit', (event) => this.saveTask(event));
    document.querySelector('#task-list').addEventListener('click', (event) => this.handleTaskAction(event));
    document.querySelector('.filter-row').addEventListener('click', (event) => this.setFilter(event));
    document.querySelector('#search-input').addEventListener('input', (event) => {
      this.searchQuery = event.target.value.trim().toLocaleLowerCase('id');
      this.renderTasks();
    });
    document.querySelector('#quote-refresh').addEventListener('click', () => this.loadQuote());
    this.dialog.addEventListener('click', (event) => {
      if (event.target === this.dialog) this.dialog.close();
    });
  }

  openDialog(task = null) {
    this.editingTaskId = task?.id ?? null;
    this.form.reset();
    document.querySelector('#dialog-title').textContent = task ? 'Edit tugas' : 'Tambah tugas';
    document.querySelector('#save-task-button').textContent = task ? 'Simpan perubahan' : 'Simpan tugas';
    if (task) {
      this.form.elements.title.value = task.title;
      this.form.elements.course.value = task.course;
      this.form.elements.dueDate.value = task.dueDate;
      this.form.elements.priority.value = task.priority;
    } else {
      this.form.elements.priority.value = 'medium';
    }
    this.dialog.showModal();
    this.form.elements.title.focus();
  }

  saveTask(event) {
    event.preventDefault();
    const { title, course, dueDate, priority } = Object.fromEntries(new FormData(this.form));
    const taskData = { title: title.trim(), course: course.trim(), dueDate, priority };

    if (this.editingTaskId) {
      this.tasks = this.tasks.map((task) => task.id === this.editingTaskId ? new TaskItem({ ...task, ...taskData }) : task);
      this.showToast('Perubahan tugas disimpan.');
    } else {
      this.tasks = [new TaskItem(taskData), ...this.tasks];
      this.showToast('Tugas baru ditambahkan.');
    }

    this.persist();
    this.render();
    this.dialog.close();
  }

  handleTaskAction(event) {
    const button = event.target.closest('button[data-action]');
    if (!button) return;
    const { action, id } = button.dataset;
    const task = this.tasks.find((item) => item.id === id);
    if (!task) return;

    if (action === 'toggle') {
      this.tasks = this.tasks.map((item) => item.id === id ? new TaskItem({ ...item, completed: !item.completed }) : item);
      this.showToast(task.completed ? 'Tugas dipindahkan ke daftar berjalan.' : 'Satu tugas selesai. Bagus!');
    } else if (action === 'edit') {
      this.openDialog(task);
      return;
    } else if (action === 'delete') {
      this.tasks = this.tasks.filter((item) => item.id !== id);
      this.showToast('Tugas dihapus.');
    }

    this.persist();
    this.render();
  }

  setFilter(event) {
    const button = event.target.closest('button[data-filter]');
    if (!button) return;
    this.activeFilter = button.dataset.filter;
    document.querySelectorAll('.filter-button').forEach((filterButton) => {
      const isSelected = filterButton === button;
      filterButton.classList.toggle('is-selected', isSelected);
      filterButton.setAttribute('aria-pressed', String(isSelected));
    });
    this.renderTasks();
  }

  getVisibleTasks() {
    return this.tasks.filter((task) => {
      const matchesFilter = this.activeFilter === 'all' || (this.activeFilter === 'done' ? task.completed : !task.completed);
      const matchesSearch = `${task.title} ${task.course}`.toLocaleLowerCase('id').includes(this.searchQuery);
      return matchesFilter && matchesSearch;
    }).sort((first, second) => Number(first.completed) - Number(second.completed) || (first.dueDate || '9999').localeCompare(second.dueDate || '9999'));
  }

  render() {
    const completedCount = this.tasks.filter(({ completed }) => completed).length;
    const totalCount = this.tasks.length;
    const progress = totalCount ? Math.round((completedCount / totalCount) * 100) : 0;
    document.querySelector('#total-count').textContent = totalCount;
    document.querySelector('#active-count').textContent = totalCount - completedCount;
    document.querySelector('#done-count').textContent = completedCount;
    document.querySelector('#completion-copy').textContent = totalCount ? `${progress}% dari semua tugas` : 'Awal yang baik';
    document.querySelector('#progress-bar').style.width = `${progress}%`;
    document.querySelector('#focus-percent').textContent = `${progress}%`;
    document.querySelector('#focus-bar').style.width = `${progress}%`;
    document.querySelector('.focus-track').setAttribute('aria-valuenow', progress);
    document.querySelector('#focus-caption').textContent = totalCount ? `${completedCount} dari ${totalCount} tugas sudah selesai.` : 'Mulai dari satu tugas pertama.';
    this.renderTasks();
  }

  renderTasks() {
    const visibleTasks = this.getVisibleTasks();
    document.querySelector('#visible-count').textContent = `${visibleTasks.length} tugas`;
    const list = document.querySelector('#task-list');
    if (!visibleTasks.length) {
      const hasTasks = this.tasks.length > 0;
      list.innerHTML = `<div class="empty-state"><span>${hasTasks ? 'Tidak ditemukan' : 'Ruang untuk mulai'}</span><p>${hasTasks ? 'Coba kata kunci atau filter yang berbeda.' : 'Tambahkan tugas kuliah pertamamu di sini.'}</p></div>`;
      return;
    }

    list.innerHTML = visibleTasks.map((task) => {
      const dueLabel = task.dueDate ? this.formatDueDate(task.dueDate) : 'Tanpa tenggat';
      const isOverdue = task.dueDate && task.dueDate < dateOffset(0) && !task.completed;
      return `<article class="task-card ${task.completed ? 'is-done' : ''}">
        <button class="task-check ${task.completed ? 'is-done' : ''}" type="button" data-action="toggle" data-id="${escapeHtml(task.id)}" aria-label="${task.completed ? 'Tandai belum selesai' : 'Tandai selesai'}: ${escapeHtml(task.title)}">✓</button>
        <div class="task-body"><h3 class="task-title">${escapeHtml(task.title)}</h3><div class="task-meta">
          ${task.course ? `<span class="course-label">${escapeHtml(task.course)}</span><span class="meta-divider">·</span>` : ''}
          <span class="due-date ${isOverdue ? 'is-overdue' : ''}">${escapeHtml(dueLabel)}</span><span class="meta-divider">·</span>
          <span><i class="priority-dot ${escapeHtml(task.priority)}"></i>${escapeHtml(PRIORITY_LABELS[task.priority] ?? PRIORITY_LABELS.medium)}</span>
        </div></div>
        <div class="task-actions"><button type="button" data-action="edit" data-id="${escapeHtml(task.id)}" aria-label="Edit ${escapeHtml(task.title)}" title="Edit">✎</button><button class="delete-task" type="button" data-action="delete" data-id="${escapeHtml(task.id)}" aria-label="Hapus ${escapeHtml(task.title)}" title="Hapus">×</button></div>
      </article>`;
    }).join('');
  }

  formatDueDate(dateString) {
    const dueDate = new Date(`${dateString}T00:00:00`);
    const today = new Date(`${dateOffset(0)}T00:00:00`);
    const tomorrow = new Date(today);
    tomorrow.setDate(tomorrow.getDate() + 1);
    let label = new Intl.DateTimeFormat('id-ID', { day: 'numeric', month: 'short' }).format(dueDate);
    if (dueDate.getTime() === today.getTime()) label = 'Hari ini';
    else if (dueDate.getTime() === tomorrow.getTime()) label = 'Besok';
    return label;
  }

  renderDate() {
    const now = new Date();
    document.querySelector('#today-date').textContent = new Intl.DateTimeFormat('id-ID', { weekday: 'long', day: 'numeric', month: 'long', year: 'numeric' }).format(now);
    document.querySelector('#footer-year').textContent = now.getFullYear();
  }

  async loadQuote() {
    const quoteTitle = document.querySelector('#quote-title');
    const quoteAuthor = document.querySelector('#quote-author');
    quoteTitle.textContent = DEFAULT_QUOTE;
    quoteAuthor.textContent = '— Pengingat untuk diri sendiri';
    try {
      const response = await fetch('https://dummyjson.com/quotes/random', { signal: AbortSignal.timeout(5000) });
      if (!response.ok) throw new Error(`HTTP ${response.status}`);
      const { quote, author } = await response.json();
      quoteTitle.textContent = quote;
      quoteAuthor.textContent = `— ${author}`;
    } catch (error) {
      console.info('Kutipan online tidak tersedia; menampilkan pengingat lokal.', error);
    }
  }

  persist() {
    try {
      localStorage.setItem(STORAGE_KEY, JSON.stringify(this.tasks));
    } catch (error) {
      this.showToast('Penyimpanan lokal penuh atau tidak tersedia.');
      console.error('Data tugas tidak dapat disimpan.', error);
    }
  }

  showToast(message) {
    const toast = document.querySelector('#toast');
    toast.textContent = message;
    toast.classList.add('is-visible');
    clearTimeout(this.toastTimer);
    this.toastTimer = setTimeout(() => toast.classList.remove('is-visible'), 2400);
  }
}

new DashboardApp();