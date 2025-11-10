# app.py - Versión simplificada y sin errores de importación
from flask import Flask, render_template, abort
import os

# Crear la app Flask
app = Flask(__name__, 
            template_folder='templates',
            static_folder='static')

# Configuración básica
app.config['SECRET_KEY'] = 'utcho2025_citas_hospitalarias_secret'
app.config['DEBUG'] = True

# Lista de páginas válidas para evitar 404
VALID_PAGES = {
    'index', 'planteamiento', 'objetivos', 'justificacion',
    'marco_teorico', 'marco_conceptual', 'marco_contextual', 'marco_legal',
    'diseno_metodologico', 'resultados', 'cronograma', 'conclusiones', 'bibliografia'
}

# Ruta principal (Inicio)
@app.route('/')
def index():
    return render_template('index.html')

# Ruta dinámica para todas las páginas del proyecto
@app.route('/<page>')
def show_page(page):
    if page in VALID_PAGES:
        return render_template(f'{page}.html')
    else:
        # Si no existe, muestra 404
        return render_template('404.html'), 404

# Manejo de errores 404
@app.errorhandler(404)
def page_not_found(e):
    return render_template('404.html'), 404

# Función auxiliar para cronograma (opcional, para cargar imágenes dinámicamente)
def get_cronograma_images():
    """Carga imágenes del cronograma automáticamente"""
    img_dir = os.path.join(app.static_folder, 'img')
    images = []
    if os.path.exists(img_dir):
        for file in sorted(os.listdir(img_dir)):
            if file.startswith('cronograma') and file.lower().endswith(('.png', '.jpg', '.jpeg')):
                images.append(file)
    return images

# Hacer la función disponible en templates (si la usas en cronograma.html)
app.jinja_env.globals['get_cronograma_images'] = get_cronograma_images

# Ejecutar la app
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)