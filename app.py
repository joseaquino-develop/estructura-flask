from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)


# --------------------------------
# DATOS TEMPORALES
# --------------------------------

clientes = [
    {
        "id": 1,
        "nombre": "Juan",
        "apellido": "Perez",
        "correo": "juan@gmail.com"
    },
    {
        "id": 2,
        "nombre": "Maria",
        "apellido": "Lopez",
        "correo": "maria@gmail.com"
    }
]


# --------------------------------
# RUTA 1 - INICIO
# --------------------------------

@app.route("/")
def inicio():
    return render_template("index.html")


# --------------------------------
# RUTA 2 - CONTACTO
# --------------------------------

@app.route("/contacto")
def contacto():
    return render_template("contacto.html")


# --------------------------------
# CRUD - LISTAR
# --------------------------------

@app.route("/clientes")
def listar_clientes():
    return render_template(
        "clientes/listar.html",
        clientes=clientes
    )


# --------------------------------
# CRUD - CREAR
# --------------------------------

@app.route("/clientes/nuevo", methods=["GET", "POST"])
def crear_cliente():

    if request.method == "POST":

        nuevo_cliente = {
            "id": len(clientes) + 1,
            "nombre": request.form["nombre"],
            "apellido": request.form["apellido"],
            "correo": request.form["correo"]
        }

        clientes.append(nuevo_cliente)

        return redirect(url_for("listar_clientes"))

    return render_template("clientes/formulario.html")


# --------------------------------
# CRUD - ACTUALIZAR
# --------------------------------

@app.route("/clientes/editar/<int:id>", methods=["GET", "POST"])
def editar_cliente(id):

    cliente = next(
        (c for c in clientes if c["id"] == id),
        None
    )

    if cliente is None:
        return "Cliente no encontrado", 404

    if request.method == "POST":

        cliente["nombre"] = request.form["nombre"]
        cliente["apellido"] = request.form["apellido"]
        cliente["correo"] = request.form["correo"]

        return redirect(url_for("listar_clientes"))

    return render_template(
        "clientes/formulario.html",
        cliente=cliente
    )


# --------------------------------
# CRUD - ELIMINAR
# --------------------------------

@app.route("/clientes/eliminar/<int:id>")
def eliminar_cliente(id):

    global clientes

    clientes = [
        cliente
        for cliente in clientes
        if cliente["id"] != id
    ]

    return redirect(url_for("listar_clientes"))


# --------------------------------
# EJECUTAR FLASK
# --------------------------------

if __name__ == "__main__":
    app.run(debug=True)