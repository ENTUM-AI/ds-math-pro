"""
DS Math Pro — Learning Management System
Запуск: python app.py
Откроется в браузере: http://localhost:5000
"""

import os
import sqlite3
from datetime import datetime
from flask import Flask, render_template, jsonify, request, redirect, url_for, send_from_directory, abort
from course_config import (
    MODULES, COURSE_TITLE, COURSE_DESCRIPTION, get_course_stats,
    CAREER_TRACKS, get_track_by_id, get_module_by_id, get_tracks_for_module,
)

app = Flask(__name__)
app.secret_key = "ds-math-pro-2024"

COURSE_PATH = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "progress.db")
GITHUB_REPO = "ENTUM-AI/ds-math-pro"  # For Google Colab links


@app.context_processor
def inject_globals():
    return {"career_tracks": CAREER_TRACKS, "get_tracks_for_module": get_tracks_for_module}

# Map Russian lesson types to English for template badges
TYPE_MAP = {
    "лекция": "lecture",
    "практика": "practice",
    "дз": "homework",
    "проект": "project",
    "старт": "start",
}


def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_db()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS progress (
            lesson_id TEXT PRIMARY KEY,
            module_id TEXT NOT NULL,
            status TEXT DEFAULT 'not_started',
            started_at TEXT,
            completed_at TEXT,
            difficulty INTEGER DEFAULT 0,
            notes TEXT DEFAULT ''
        )
    """)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS study_sessions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            lesson_id TEXT NOT NULL,
            started_at TEXT NOT NULL,
            duration_minutes INTEGER DEFAULT 0,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        )
    """)
    conn.commit()
    conn.close()


def get_progress():
    conn = get_db()
    rows = conn.execute("SELECT * FROM progress").fetchall()
    conn.close()
    return {row["lesson_id"]: dict(row) for row in rows}


def get_all_module_progress(progress=None):
    """Get progress for all modules as a dict keyed by module id."""
    if progress is None:
        progress = get_progress()
    result = {}
    for module in MODULES:
        total = len(module["lessons"])
        completed = 0
        in_prog = 0
        for lesson in module["lessons"]:
            p = progress.get(lesson["id"])
            if p:
                if p["status"] == "completed":
                    completed += 1
                elif p["status"] == "in_progress":
                    in_prog += 1
        percent = round(completed / total * 100) if total > 0 else 0
        result[module["id"]] = {
            "total": total, "completed": completed,
            "in_progress": in_prog, "percent": percent
        }
    return result


def enrich_lessons(module, progress):
    """Add status, type_en, is_current, notebook_path, difficulty, notes to each lesson."""
    lessons = []
    found_current = False
    for lesson in module["lessons"]:
        p = progress.get(lesson["id"], {})
        status = p.get("status", "not_started")
        is_current = False
        if not found_current and status != "completed":
            is_current = True
            found_current = True
        lessons.append({
            **lesson,
            "status": status,
            "type_en": TYPE_MAP.get(lesson["type"], lesson["type"]),
            "is_current": is_current,
            "notebook_path": lesson.get("file", ""),
            "difficulty": p.get("difficulty", 0),
            "notes": p.get("notes", ""),
            "module_id": module["id"],
        })
    return lessons


def get_recent_activity(progress):
    """Get recently completed lessons for the activity feed."""
    activities = []
    for module in MODULES:
        for lesson in module["lessons"]:
            p = progress.get(lesson["id"])
            if p and p["status"] == "completed" and p.get("completed_at"):
                activities.append({
                    "lesson_title": lesson["title"],
                    "module_title": module["title"],
                    "completed_at": p["completed_at"][:10],  # just date
                })
    activities.sort(key=lambda x: x["completed_at"], reverse=True)
    return activities[:5]


def get_track_progress(track, module_progress):
    """Compute aggregate progress for a career track from its modules."""
    track_modules = [m for m in MODULES if m["id"] in track["modules"]]
    total = sum(len(m["lessons"]) for m in track_modules)
    completed = sum(module_progress.get(m["id"], {}).get("completed", 0) for m in track_modules)
    percent = round(completed / total * 100) if total > 0 else 0
    modules_completed = sum(
        1 for m in track_modules
        if module_progress.get(m["id"], {}).get("percent", 0) == 100
    )
    return {
        "total": total,
        "completed": completed,
        "percent": percent,
        "modules_total": len(track_modules),
        "modules_completed": modules_completed,
    }


@app.route("/")
def dashboard():
    progress = get_progress()
    stats = get_course_stats()
    module_progress = get_all_module_progress(progress)

    total_completed = sum(1 for p in progress.values() if p["status"] == "completed")
    total_in_progress = sum(1 for p in progress.values() if p["status"] == "in_progress")
    overall_percent = round(total_completed / stats["total_lessons"] * 100) if stats["total_lessons"] > 0 else 0

    # Completed modules count
    completed_modules = sum(1 for mp in module_progress.values() if mp["percent"] == 100)
    stats["completed_modules"] = completed_modules

    # Find next lesson
    next_lesson = None
    for module in MODULES:
        for lesson in module["lessons"]:
            if lesson["id"] not in progress or progress[lesson["id"]]["status"] != "completed":
                next_lesson = {**lesson, "module_id": module["id"]}
                break
        if next_lesson:
            break

    # Check which modules are locked (prerequisites not all completed)
    modules_with_lock = []
    for module in MODULES:
        locked = False
        for prereq_id in module.get("prerequisites", []):
            mp = module_progress.get(prereq_id, {})
            if mp.get("percent", 0) < 100:
                locked = True
                break
        modules_with_lock.append({**module, "locked": locked})

    recent_activity = get_recent_activity(progress)

    # Build track progress for dashboard
    tracks_with_progress = []
    for track in CAREER_TRACKS:
        tp = get_track_progress(track, module_progress)
        tracks_with_progress.append({**track, "progress": tp})

    return render_template("dashboard.html",
        course_title=COURSE_TITLE,
        course_description=COURSE_DESCRIPTION,
        modules=modules_with_lock,
        stats=stats,
        progress=progress,
        module_progress=module_progress,
        total_completed=total_completed,
        total_in_progress=total_in_progress,
        overall_percent=overall_percent,
        overall_progress=overall_percent,
        next_lesson=next_lesson,
        recent_activity=recent_activity,
        tracks=tracks_with_progress,
    )


@app.route("/module/<module_id>")
def module_detail(module_id):
    module = None
    for m in MODULES:
        if m["id"] == module_id:
            module = m
            break
    if not module:
        return redirect(url_for("dashboard"))

    progress = get_progress()
    module_progress_all = get_all_module_progress(progress)
    mp = module_progress_all[module_id]
    lessons = enrich_lessons(module, progress)

    return render_template("module.html",
        course_title=COURSE_TITLE,
        module=module,
        modules=MODULES,
        progress=progress,
        module_progress=mp,
        module_progress_all=module_progress_all,
        lessons=lessons,
        active_module=module,
        github_repo=GITHUB_REPO,
    )


@app.route("/track/<track_id>")
def track_detail(track_id):
    track = get_track_by_id(track_id)
    if not track:
        return redirect(url_for("dashboard"))

    progress = get_progress()
    module_progress_all = get_all_module_progress(progress)
    track_prog = get_track_progress(track, module_progress_all)

    # Build ordered module list with sequential lock logic within track
    track_modules = []
    for i, mod_id in enumerate(track["modules"]):
        module = get_module_by_id(mod_id)
        if not module:
            continue
        locked = False
        if i > 0:
            prev_id = track["modules"][i - 1]
            if module_progress_all.get(prev_id, {}).get("percent", 0) < 100:
                locked = True
        focus = track.get("module_focus", {}).get(mod_id, "")
        mp = module_progress_all.get(mod_id, {"total": 0, "completed": 0, "percent": 0})
        track_modules.append({**module, "locked": locked, "focus": focus, "mp": mp})

    # Overall progress for sidebar
    stats = get_course_stats()
    total_completed = sum(1 for p in progress.values() if p["status"] == "completed")
    overall_percent = round(total_completed / stats["total_lessons"] * 100) if stats["total_lessons"] > 0 else 0

    # All tracks with progress for evolution bar
    tracks_with_progress = []
    for t in CAREER_TRACKS:
        tp = get_track_progress(t, module_progress_all)
        tracks_with_progress.append({**t, "progress": tp})

    return render_template("track.html",
        course_title=COURSE_TITLE,
        track=track,
        tracks=tracks_with_progress,
        modules=MODULES,
        track_modules=track_modules,
        track_progress=track_prog,
        module_progress_all=module_progress_all,
        overall_progress=overall_percent,
    )


@app.route("/api/progress", methods=["POST"])
def update_progress():
    data = request.get_json()
    lesson_id = data.get("lesson_id")
    module_id = data.get("module_id")
    status = data.get("status", "not_started")
    difficulty = data.get("difficulty", 0)
    notes = data.get("notes", "")

    conn = get_db()
    now = datetime.now().isoformat()

    existing = conn.execute(
        "SELECT * FROM progress WHERE lesson_id = ?", (lesson_id,)
    ).fetchone()

    if existing:
        started_at = now if status == "in_progress" and not existing["started_at"] else None
        completed_at = now if status == "completed" and existing["status"] != "completed" else None
        conn.execute("""
            UPDATE progress
            SET status=?, difficulty=?, notes=?,
                completed_at=COALESCE(?, completed_at),
                started_at=COALESCE(?, started_at)
            WHERE lesson_id=?
        """, (status, difficulty, notes, completed_at, started_at, lesson_id))
    else:
        started = now if status in ("in_progress", "completed") else None
        completed = now if status == "completed" else None
        conn.execute("""
            INSERT INTO progress (lesson_id, module_id, status, started_at, completed_at, difficulty, notes)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (lesson_id, module_id, status, started, completed, difficulty, notes))

    conn.commit()
    conn.close()
    return jsonify({"success": True})


@app.route("/api/progress/reset", methods=["POST"])
def reset_progress():
    conn = get_db()
    conn.execute("DELETE FROM progress")
    conn.execute("DELETE FROM study_sessions")
    conn.commit()
    conn.close()
    return jsonify({"success": True})


@app.route("/material/<path:filepath>")
def serve_material(filepath):
    """Serve PDF/PPTX materials from the course directory."""
    full_path = os.path.join(COURSE_PATH, filepath)
    if not os.path.isfile(full_path):
        abort(404)
    directory = os.path.dirname(full_path)
    filename = os.path.basename(full_path)
    return send_from_directory(directory, filename)


@app.route("/api/stats")
def get_stats_api():
    progress = get_progress()
    stats = get_course_stats()
    module_progress = get_all_module_progress(progress)

    completed = sum(1 for p in progress.values() if p["status"] == "completed")

    return jsonify({
        "total_lessons": stats["total_lessons"],
        "completed": completed,
        "percent": round(completed / stats["total_lessons"] * 100) if stats["total_lessons"] > 0 else 0,
        "module_stats": [
            {"id": m["id"], "title": m["title"], "icon": m["icon"],
             "color": m["color"], **module_progress[m["id"]]}
            for m in MODULES
        ],
    })


if __name__ == "__main__":
    init_db()
    print(f"\n{'='*50}")
    print(f"  DS Math Pro — Learning Management System")
    print(f"  Открой в браузере: http://localhost:5000")
    print(f"{'='*50}\n")
    port = int(os.environ.get("PORT", 5000))
    app.run(debug=True, port=port)
