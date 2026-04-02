/**
 * DS Math Pro LMS — Client-side JavaScript
 */

// Toggle lesson completion
async function toggleLesson(lessonId, moduleId, currentStatus) {
    const newStatus = currentStatus === 'completed' ? 'not_started' : 'completed';

    try {
        const resp = await fetch('/api/progress', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({
                lesson_id: lessonId,
                module_id: moduleId,
                status: newStatus
            })
        });

        if (resp.ok) {
            showToast(newStatus === 'completed' ? '✅ Урок отмечен как пройденный!' : '↩️ Отметка снята');
            setTimeout(() => location.reload(), 500);
        }
    } catch (err) {
        showToast('❌ Ошибка сохранения', 'error');
    }
}

// Start lesson (mark as in_progress)
async function startLesson(lessonId, moduleId) {
    try {
        await fetch('/api/progress', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({
                lesson_id: lessonId,
                module_id: moduleId,
                status: 'in_progress'
            })
        });
    } catch (err) {
        console.error('Error starting lesson:', err);
    }
}

// Update difficulty rating
async function setDifficulty(lessonId, moduleId, difficulty) {
    try {
        await fetch('/api/progress', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({
                lesson_id: lessonId,
                module_id: moduleId,
                status: 'completed',
                difficulty: difficulty
            })
        });
        showToast(`⭐ Сложность: ${difficulty}/5`);
        // Update stars visually
        const stars = document.querySelectorAll(`[data-lesson="${lessonId}"] .star`);
        stars.forEach((star, idx) => {
            star.classList.toggle('active', idx < difficulty);
        });
    } catch (err) {
        console.error('Error setting difficulty:', err);
    }
}

// Save notes
async function saveNotes(lessonId, moduleId, notes) {
    try {
        await fetch('/api/progress', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({
                lesson_id: lessonId,
                module_id: moduleId,
                notes: notes
            })
        });
        showToast('💾 Заметка сохранена');
    } catch (err) {
        console.error('Error saving notes:', err);
    }
}

// Open notebook in Colab (for Google Drive integration)
function openInColab(filePath) {
    // For local files — we just inform the user
    // For Google Drive — would construct a Colab link
    showToast('📂 Открой этот файл на Google Drive для работы в Colab');

    // Alternative: open local file viewer
    // window.open(`/view/${encodeURIComponent(filePath)}`);
}

// Reset all progress
async function resetProgress() {
    if (!confirm('Вы уверены? Весь прогресс будет сброшен!')) return;

    try {
        await fetch('/api/progress/reset', { method: 'POST' });
        showToast('🔄 Прогресс сброшен');
        setTimeout(() => location.reload(), 500);
    } catch (err) {
        showToast('❌ Ошибка', 'error');
    }
}

// Toast notification
function showToast(message, type = 'success') {
    const toast = document.createElement('div');
    toast.className = 'toast';
    toast.textContent = message;
    document.body.appendChild(toast);

    setTimeout(() => {
        toast.style.opacity = '0';
        toast.style.transform = 'translateY(20px)';
        toast.style.transition = 'all 0.3s ease';
        setTimeout(() => toast.remove(), 300);
    }, 2500);
}

// Sidebar toggle for mobile
function toggleSidebar() {
    document.getElementById('sidebar').classList.toggle('open');
    document.getElementById('overlay').classList.toggle('hidden');
}

// Search functionality
function searchLessons(query) {
    query = query.toLowerCase();
    const items = document.querySelectorAll('.lesson-item, .module-card');
    items.forEach(item => {
        const text = item.textContent.toLowerCase();
        item.style.display = text.includes(query) ? '' : 'none';
    });
}

// Circular progress SVG helper
function createCircularProgress(percent, size = 60, strokeWidth = 6) {
    const radius = (size - strokeWidth) / 2;
    const circumference = 2 * Math.PI * radius;
    const offset = circumference - (percent / 100) * circumference;

    return `
        <svg width="${size}" height="${size}">
            <circle cx="${size/2}" cy="${size/2}" r="${radius}" fill="none" stroke="#E2E8F0" stroke-width="${strokeWidth}"/>
            <circle cx="${size/2}" cy="${size/2}" r="${radius}" fill="none" stroke="#3B82F6" stroke-width="${strokeWidth}"
                stroke-dasharray="${circumference}" stroke-dashoffset="${offset}"
                stroke-linecap="round" style="transition: stroke-dashoffset 1s ease"/>
        </svg>
    `;
}

// Initialize circular progress elements
document.addEventListener('DOMContentLoaded', () => {
    document.querySelectorAll('[data-progress]').forEach(el => {
        const percent = parseInt(el.dataset.progress);
        el.innerHTML = createCircularProgress(percent) +
            `<span class="progress-text">${percent}%</span>`;
    });
});
