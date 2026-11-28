
from flask import render_template, redirect, url_for
from flask_login import current_user

from app.blueprints.main import bp


@bp.route("/")
def home():

    # Si el administrador accede al inicio,
    # se redirige directamente al panel administrativo.
    if current_user.is_authenticated and current_user.rol == "administrador":
        return redirect(url_for("admin.dashboard"))

    # Los visitantes y usuarios normales ven la portada.
    return render_template("main/home.html")
