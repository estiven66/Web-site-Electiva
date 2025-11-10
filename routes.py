# routes.py
from flask import Blueprint, render_template, abort
import os

main = Blueprint('main', __name__)

# Lista de páginas válidas (evita errores 404)
VALID_PAGES = {
    'index', 'planteamiento', 'objetivos', 'justificacion',
    'marco_teorico', 'marco_conceptual', 'marco_contextual', 'marco_legal',
    'diseno_metodologico', 'resultados', 'cronograma', 'conclusiones', 'bibliografia'
}

@main.route('/')
def index():
    return render_template('index.html')

@main.route('/<page>')
def show_page(page):
    if page in VALID_PAGES:
        return render_template(f'{page}.html')
    else:
        abort(404)

@main.errorhandler(404)
def page_not_found(e):
    return render_template('404.html'), 404