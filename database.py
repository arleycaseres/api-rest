import sqlite3

def conectar():
    conn = sqlite3.connect("tareas.db")
    conn.row_factory = sqlite3.Row
    return conn

def crear_tabla():
    conn = conectar()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS tareas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            titulo TEXT NOT NULL,
            descripcion TEXT,
            completada BOOLEAN DEFAULT 0,
            fecha TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    conn.commit()
    conn.close()

def obtener_todas():
    conn = conectar()
    tareas = conn.execute("SELECT * FROM tareas").fetchall()
    conn.close()
    return [dict(t) for t in tareas]

def obtener_una(id):
    conn = conectar()
    tarea = conn.execute("SELECT * FROM tareas WHERE id = ?", (id,)).fetchone()
    conn.close()
    return dict(tarea) if tarea else None

def crear(titulo, descripcion):
    conn = conectar()
    cursor = conn.execute(
        "INSERT INTO tareas (titulo, descripcion) VALUES (?, ?)",
        (titulo, descripcion)
    )
    conn.commit()
    id_nueva = cursor.lastrowid
    conn.close()
    return obtener_una(id_nueva)

def actualizar(id, completada):
    conn = conectar()
    conn.execute(
        "UPDATE tareas SET completada = ? WHERE id = ?",
        (completada, id)
    )
    conn.commit()
    conn.close()
    return obtener_una(id)

def eliminar(id):
    conn = conectar()
    conn.execute("DELETE FROM tareas WHERE id = ?", (id,))
    conn.commit()
    conn.close()