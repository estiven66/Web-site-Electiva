# utils.py
import os
from flask import current_app

def get_cronograma_images():
    """Devuelve lista de imágenes del cronograma en orden"""
    img_dir = os.path.join(current_app.static_folder, 'img')
    images = []
    for file in sorted(os.listdir(img_dir)):
        if file.startswith('cronograma') and file.endswith(('.png', '.jpg', '.jpeg')):
            images.append(file)
    return images

def format_date(date_str):
    """Formatea fechas si necesitas en el futuro"""
    from datetime import datetime
    try:
        date = datetime.strptime(date_str, '%Y-%m-%d')
        return date.strftime('%d de %B de %Y')
    except:
        return date_str