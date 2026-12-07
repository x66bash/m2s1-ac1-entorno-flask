
import os
import unittest

# Las pruebas usan una base de datos temporal en memoria.
os.environ["DATABASE_URL"] = "sqlite:///:memory:"

from app import app, db  # noqa: E402
from models import Tarea  # noqa: E402


class PruebasCRUD(unittest.TestCase):
    def setUp(self):
        app.config["WTF_CSRF_ENABLED"] = False
        self.cliente = app.test_client()
        with app.app_context():
            db.drop_all()
            db.create_all()

    def crear_tarea(self, titulo="Estudiar", fecha_limite=None):
        """Guarda una tarea y regresa su id."""
        with app.app_context():
            tarea = Tarea(titulo=titulo, fecha_limite=fecha_limite)
            db.session.add(tarea)
            db.session.commit()
            return tarea.id

    def test_crear_tarea(self):
        respuesta = self.cliente.post(
            "/tareas/nueva", data={"titulo": "Estudiar"}
        )
        self.assertEqual(respuesta.status_code, 302)
        with app.app_context():
            self.assertEqual(Tarea.query.count(), 1)

    def test_eliminar_tarea(self):
        tarea_id = self.crear_tarea()
        respuesta = self.cliente.post(f"/tareas/{tarea_id}/eliminar")
        self.assertEqual(respuesta.status_code, 302)
        with app.app_context():
            self.assertEqual(Tarea.query.count(), 0)

    def test_completar_sin_fecha(self):
        tarea_id = self.crear_tarea("Sin fecha")
        respuesta = self.cliente.post(
            f"/tareas/{tarea_id}/completar", follow_redirects=True
        )
        self.assertIn(
            "necesita una fecha límite",
            respuesta.get_data(as_text=True)
        )
        with app.app_context():
            self.assertFalse(
                db.session.get(Tarea, tarea_id).completada
            )


if __name__ == "__main__":
    unittest.main()
