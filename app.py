from flask import Flask, request, jsonify
from database import crear_tabla, obtener_todas, obtener_una, crear, actualizar, eliminar
from flask import Flask, request, jsonify, render_template

app = Flask(__name__)
crear_tabla()

# GET /tareas — obtener todas las tareas
@app.route("/tareas", methods=["GET"])
def get_tareas():
    tareas = obtener_todas()
    return jsonify(tareas), 200

# GET /tareas/<id> — obtener una tarea específica
@app.route("/tareas/<int:id>", methods=["GET"])
def get_tarea(id):
    tarea = obtener_una(id)
    if not tarea:
        # 404 — recurso no encontrado
        return jsonify({"error": "Tarea no encontrada"}), 404
    return jsonify(tarea), 200

# POST /tareas — crear una tarea nueva
@app.route("/tareas", methods=["POST"])
def post_tarea():
    datos = request.json
    # Validamos que venga el campo obligatorio
    if not datos or "titulo" not in datos:
        return jsonify({"error": "El título es obligatorio"}), 400
    tarea = crear(
        titulo=datos["titulo"],
        descripcion=datos.get("descripcion", "")
    )
    # 201 — recurso creado exitosamente
    return jsonify(tarea), 201

# PUT /tareas/<id> — actualizar una tarea
@app.route("/tareas/<int:id>", methods=["PUT"])
def put_tarea(id):
    datos = request.json
    if not datos or "completada" not in datos:
        return jsonify({"error": "El campo completada es obligatorio"}), 400
    tarea = actualizar(id, datos["completada"])
    if not tarea:
        return jsonify({"error": "Tarea no encontrada"}), 404
    return jsonify(tarea), 200

# DELETE /tareas/<id> — eliminar una tarea
@app.route("/tareas/<int:id>", methods=["DELETE"])
def delete_tarea(id):
    tarea = obtener_una(id)
    if not tarea:
        return jsonify({"error": "Tarea no encontrada"}), 404
    eliminar(id)
    # 200 — operación exitosa
    return jsonify({"mensaje": "Tarea eliminada"}), 200

# Sirve el frontend
@app.route("/")
def inicio():
    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)