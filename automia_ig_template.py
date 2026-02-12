#!/usr/bin/env python3
"""
AUTOMIA INSTAGRAM POST GENERATOR
Template reutilizable para crear posts cuadrados (1080x1080)

INSTRUCCIONES:
1. Editá las variables en la sección CONFIG
2. Ejecutá: python3 automia_ig_template.py
3. Los archivos se guardan en ./output/
"""

from PIL import Image, ImageDraw, ImageFont
import os

# ============================================
# ⚙️ CONFIGURACIÓN - EDITÁ ESTO
# ============================================

CONFIG = {
    # Paths
    'logo_path': './logo_con_luces.png',  # Tu logo
    'output_dir': './output',
    
    # Colores de marca (RGB)
    'navy': (30, 41, 59),
    'white': (255, 255, 255),
    'bg_color': (224, 242, 254),
    
    # Textos del post (editá según necesidad)
    'title': 'Ya estamos\nen Instagram',
    'subtitle': 'Automatizamos\ntu negocio con IA',
    
    # Para posts con lista (dejá vacío si no usás)
    'list_title': 'Que hacemos',
    'list_items': [
        'Bots de IA para WhatsApp',
        'Desarrollo web a medida',
        'Sistemas SaaS personalizados',
        'Automatizacion de procesos',
        'Soluciones digitales completas'
    ],
    
    # Tamaños de fuente
    'font_huge': 70,
    'font_big': 58,
    'font_medium': 40,
    'font_small': 36,
}

# ============================================
# 🎨 FUNCIONES (NO TOCAR)
# ============================================

def load_resources():
    """Carga logo y patrón de fondo"""
    logo = Image.open(CONFIG['logo_path']).convert('RGBA')
    
    # Hacer fondo transparente
    import numpy as np
    logo_array = np.array(logo)
    mask = (logo_array[:,:,0] > 200) & (logo_array[:,:,1] > 200) & (logo_array[:,:,2] > 200)
    logo_array[mask, 3] = 0
    logo_clean = Image.fromarray(logo_array, 'RGBA')
    
    # Patrón de fondo
    fondo_muestra = Image.open(CONFIG['logo_path']).convert('RGB')
    patron = fondo_muestra.crop((0, 0, 300, 300))
    
    return logo_clean, patron

def create_background(patron):
    """Crea fondo con patrón repetido"""
    bg = Image.new('RGB', (1080, 1080), CONFIG['bg_color'])
    for y in range(0, 1080, 300):
        for x in range(0, 1080, 300):
            bg.paste(patron, (x, y))
    return bg

def get_fonts():
    """Carga fuentes del sistema"""
    try:
        return {
            'huge': ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", CONFIG['font_huge']),
            'big': ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", CONFIG['font_big']),
            'medium': ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", CONFIG['font_medium']),
            'small': ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", CONFIG['font_small']),
        }
    except:
        default = ImageFont.load_default()
        return {'huge': default, 'big': default, 'medium': default, 'small': default}

def draw_centered_text(draw, y, text, font, color):
    """Dibuja texto centrado horizontalmente"""
    bbox = draw.textbbox((0, 0), text, font=font)
    w = bbox[2] - bbox[0]
    x = (1080 - w) // 2
    draw.text((x, y), text, fill=color, font=font)
    return y + (bbox[3] - bbox[1])

def draw_line(draw, y):
    """Dibuja línea horizontal decorativa"""
    draw.rectangle([340, y, 740, y + 5], fill=CONFIG['navy'])

# ============================================
# 📸 GENERADORES DE POSTS
# ============================================

def create_welcome_post(logo, patron, fonts):
    """Post de bienvenida con logo"""
    bg = create_background(patron)
    draw = ImageDraw.Draw(bg)
    
    # Logo
    logo_w = 300
    logo_h = int(logo_w * logo.height / logo.width)
    logo_resized = logo.resize((logo_w, logo_h), Image.Resampling.LANCZOS)
    logo_x = (1080 - logo_w) // 2
    logo_y = 220
    bg.paste(logo_resized, (logo_x, logo_y), logo_resized)
    
    # Textos
    y = logo_y + logo_h + 80
    for line in CONFIG['title'].split('\n'):
        y = draw_centered_text(draw, y, line, fonts['big'], CONFIG['navy'])
        y += 5
    
    y += 15
    draw_line(draw, y)
    
    y += 55
    for line in CONFIG['subtitle'].split('\n'):
        y = draw_centered_text(draw, y, line, fonts['medium'], CONFIG['navy'])
        y += 5
    
    return bg

def create_list_post(patron, fonts):
    """Post con lista de items"""
    bg = create_background(patron)
    draw = ImageDraw.Draw(bg, 'RGBA')
    
    # Título
    y = 150
    y = draw_centered_text(draw, y, CONFIG['list_title'], fonts['big'], CONFIG['navy'])
    
    y += 15
    draw_line(draw, y)
    
    # Items
    y += 80
    for item in CONFIG['list_items']:
        # Sombra
        draw.rounded_rectangle([94, y + 4, 994, y + 94], radius=15, fill=(0, 0, 0, 60))
        # Caja
        draw.rounded_rectangle([90, y, 990, y + 90], radius=15, fill=CONFIG['white'], outline=CONFIG['navy'], width=3)
        # Texto centrado
        bbox = draw.textbbox((0, 0), item, font=fonts['medium'])
        w = bbox[2] - bbox[0]
        x_text = (1080 - w) // 2
        draw.text((x_text, y + 27), item, fill=CONFIG['navy'], font=fonts['medium'])
        y += 110
    
    return bg

def create_cta_post(logo, patron, fonts, cta_text, url):
    """Post con call-to-action"""
    bg = create_background(patron)
    draw = ImageDraw.Draw(bg, 'RGBA')
    
    # Logo pequeño
    logo_w = 180
    logo_h = int(logo_w * logo.height / logo.width)
    logo_resized = logo.resize((logo_w, logo_h), Image.Resampling.LANCZOS)
    logo_x = (1080 - logo_w) // 2
    logo_y = 200
    bg.paste(logo_resized, (logo_x, logo_y), logo_resized)
    
    # CTA
    y = logo_y + logo_h + 70
    for line in cta_text.split('\n'):
        y = draw_centered_text(draw, y, line, fonts['big'], CONFIG['navy'])
        y += 5
    
    y += 15
    draw_line(draw, y)
    
    # URL
    y += 60
    shadow_offset = 4
    draw.rounded_rectangle([154, y + shadow_offset, 934, y + 75 + shadow_offset], radius=18, fill=(0, 0, 0, 60))
    draw.rounded_rectangle([150, y, 930, y + 75], radius=18, fill=CONFIG['white'], outline=CONFIG['navy'], width=3)
    
    bbox = draw.textbbox((0, 0), url, font=fonts['medium'])
    w = bbox[2] - bbox[0]
    x_text = (1080 - w) // 2
    draw.text((x_text, y + 20), url, fill=CONFIG['navy'], font=fonts['medium'])
    
    return bg

# ============================================
# 🚀 MAIN
# ============================================

def main():
    """Genera todos los posts"""
    
    # Crear directorio output
    os.makedirs(CONFIG['output_dir'], exist_ok=True)
    
    # Cargar recursos
    print("📦 Cargando recursos...")
    logo, patron = load_resources()
    fonts = get_fonts()
    
    # Generar posts
    print("🎨 Generando posts...")
    
    # Post 1: Bienvenida
    post1 = create_welcome_post(logo, patron, fonts)
    post1.save(f"{CONFIG['output_dir']}/post1_welcome.png", quality=100)
    print("✅ Post 1 guardado")
    
    # Post 2: Lista de servicios
    post2 = create_list_post(patron, fonts)
    post2.save(f"{CONFIG['output_dir']}/post2_services.png", quality=100)
    print("✅ Post 2 guardado")
    
    # Post 3: CTA
    post3 = create_cta_post(logo, patron, fonts, "Probá\nlos demos", "automia.com.py/demo")
    post3.save(f"{CONFIG['output_dir']}/post3_cta.png", quality=100)
    print("✅ Post 3 guardado")
    
    print(f"\n🎉 Listo! Archivos en: {CONFIG['output_dir']}/")

if __name__ == "__main__":
    main()