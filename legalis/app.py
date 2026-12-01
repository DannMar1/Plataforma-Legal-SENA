import logging
from flask import Flask, render_template
from config import Config
import database


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    app.logger.setLevel(logging.INFO)
    database.init_app(app)

    @app.template_filter("precio_cop")
    def formato_precio_cop(valor):
        try:
            numero = int(valor)
        except (TypeError, ValueError):
            return "$0 COP"
        return f"${numero:,}".replace(",", ".") + " COP"

    @app.route("/")
    def index():
        plantillas = database.obtener_plantillas_activas()
        app.logger.info("Plantillas activas cargadas: %d", len(plantillas))
        for plantilla in plantillas:
            app.logger.info(
                " - [%d] %s | %s | %d COP | %s",
                plantilla["id"],
                plantilla["nombre"],
                plantilla["categoria"],
                plantilla["precio"],
                plantilla["imagen"],
            )
        return render_template("index.html", pagina_activa="tienda", plantillas=plantillas)

    return app


app = create_app()

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    app.run(debug=True)
