from app import app
from models import Tarea

with app.app_context():
    for t in Tarea.query.order_by(Tarea.id).all():
        print(t.id, t.titulo, t.fecha_limite, t.completada)

    print("Total de tareas:", Tarea.query.count())