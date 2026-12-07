
import os

from dotenv import load_dotenv
from flask import Flask, flash, redirect, render_template, url_for, request
from flask_bootstrap import Bootstrap5
from models import Tarea, Usuario, db
from flask_login import (
    LoginManager,
    UserMixin,
    login_user,
    login_required,
    logout_user,
    current_user
)

from forms import ContactoForm, TareaForm
from flask_wtf.csrf import CSRFProtect

# Configuración inicial
load_dotenv()

app = Flask(__name__)
app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY")
app.config["SQLALCHEMY_DATABASE_URI"] = os.environ.get(
    "DATABASE_URL", "sqlite:///proyecto.db"
)

# Inicializar extensiones
bootstrap = Bootstrap5(app)
csrf = CSRFProtect(app)
db.init_app(app)

# Configurar Flask-Login
login_manager = LoginManager(app)
login_manager.login_view = "login"





# Cargar usuario para Flask-Login
@login_manager.user_loader
def cargar_usuario(usuario_id):
    return db.session.get(Usuario, int(usuario_id))


# Crear las tablas de la base de datos
with app.app_context():
    db.create_all()


# Página de inicio
@app.route("/")
def index():
    return render_template("index.html")


# Página Acerca de
@app.route("/about")
def about():
    return render_template("about.html", proyecto="Mi primera app Flask")


# Formulario de contacto y registro de usuarios
@app.route("/contacto", methods=["GET", "POST"])
def contacto():
    form = ContactoForm()

    if form.validate_on_submit():
        existente = Usuario.query.filter_by(
            correo=form.correo.data
        ).first()

        if existente:
            flash("Ese correo ya está registrado. Prueba con otro.", "warning")
        else:
            nuevo = Usuario(
                nombre=form.nombre.data,
                correo=form.correo.data
            )

            db.session.add(nuevo)
            db.session.commit()

            flash(
                f"¡Registro guardado con éxito, {nuevo.nombre}!",
                "success"
            )

        return redirect(url_for("contacto"))

    return render_template("contacto.html", form=form)


# Página para mostrar los usuarios registrados
@app.route("/usuarios")
def usuarios():
    lista = Usuario.query.order_by(Usuario.id).all()
    return render_template("usuarios.html", usuarios=lista)


# Inicio de sesión con correo
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        correo = request.form.get("correo", "").strip()

        usuario = Usuario.query.filter_by(correo=correo).first()

        if usuario:
            login_user(usuario)
            flash("Has iniciado sesión correctamente.", "success")
            return redirect(url_for("perfil"))

        flash("No existe un usuario con ese correo.", "warning")

    return render_template("login.html")


# Perfil protegido
@app.route("/perfil")
@login_required
def perfil():
    return render_template("perfil.html", usuario=current_user)


# Cerrar sesión
@app.route("/logout")
@login_required
def logout():
    logout_user()
    flash("Has cerrado sesión.", "info")
    return redirect(url_for("index"))

@app.route("/tareas/nueva", methods=["GET", "POST"])
def nueva_tarea():
    form = TareaForm()
    if form.validate_on_submit():
        tarea = Tarea(titulo=form.titulo.data, fecha_limite=form.fecha_limite.data)
        db.session.add(tarea)
        db.session.commit()
        flash(f"Tarea “{tarea.titulo}” guardada.", "success")
        return redirect(url_for("lista_tareas"))
    return render_template("nueva_tarea.html", form=form)

@app.route("/tareas")
def lista_tareas():
    tareas = Tarea.query.order_by(Tarea.id).all()
    return render_template("lista_tareas.html", tareas=tareas)

@app.route("/tareas/<int:id>")
def detalle_tarea(id):
    tarea = db.get_or_404(Tarea, id)
    return render_template("detalle_tarea.html", tarea=tarea)


@app.route("/tareas/<int:id>/editar", methods=["GET", "POST"])
def editar_tarea(id):
    tarea = db.get_or_404(Tarea, id)
    form = TareaForm(obj=tarea)

    if form.validate_on_submit():
        tarea.titulo = form.titulo.data
        tarea.fecha_limite = form.fecha_limite.data
        db.session.commit()
        flash("Cambios guardados.", "success")
        return redirect(url_for("lista_tareas"))

    return render_template("editar_tarea.html", form=form, tarea=tarea)

@app.route("/tareas/<int:id>/eliminar", methods=["POST"])
def eliminar_tarea(id):
    tarea = db.get_or_404(Tarea, id)
    db.session.delete(tarea)
    db.session.commit()
    flash("Tarea eliminada.", "success")
    return redirect(url_for("lista_tareas"))

@app.route("/tareas/<int:id>/completar", methods=["POST"])
def completar_tarea(id):
    """Marca una tarea como completada, siempre que ya tenga una fecha límite."""
    tarea = db.get_or_404(Tarea, id)

    if tarea.fecha_limite is None:
        flash("Esta tarea necesita una fecha límite antes de completarse.", "warning")
        return redirect(url_for("detalle_tarea", id=id))

    tarea.completada = True
    db.session.commit()
    flash("¡Tarea completada!", "success")
    return redirect(url_for("lista_tareas"))

# Ejecutar la aplicación
@app.errorhandler(404)
def pagina_no_encontrada(error):
    return render_template("404.html"), 404

if __name__ == "__main__":
    app.run(debug=True)
