# 🎨 Automia Instagram Template

Template reutilizable para crear posts cuadrados de Instagram (1080x1080) con la identidad visual de Automia.

## 📁 Estructura

```
automia-instagram/
├── automia_ig_template.py  # Script principal
├── logo_con_luces.png      # Logo de Automia
├── output/                 # Posts generados
└── README.md              # Este archivo
```

## 🚀 Uso Rápido

### 1. Instalá dependencias

```bash
pip install Pillow numpy
```

### 2. Ejecutá el script

```bash
python3 automia_ig_template.py
```

### 3. Los archivos se guardan en `./output/`

## ⚙️ Personalización

Abrí `automia_ig_template.py` y editá la sección `CONFIG`:

```python
CONFIG = {
    # Cambiar textos
    'title': 'Tu título aquí',
    'subtitle': 'Tu subtítulo',
    
    # Cambiar lista de items
    'list_items': [
        'Item 1',
        'Item 2',
        'Item 3',
    ],
    
    # Cambiar colores (RGB)
    'navy': (30, 41, 59),
    'white': (255, 255, 255),
}
```

## 📝 Ejemplos de Uso

### Post de anuncio

```python
CONFIG = {
    'title': 'Nuevo servicio\ndisponible',
    'subtitle': 'Consultá sin compromiso',
}
```

### Post de tips

```python
CONFIG = {
    'list_title': '5 señales de que\nnecesitás automatización',
    'list_items': [
        'Perdés ventas por responder tarde',
        'Consultas repetitivas te consumen',
        'No atendés fuera de horario',
        'El equipo está saturado',
        'Querés escalar sin más personal'
    ],
}
```

### Post con CTA

```python
# En la función main():
post3 = create_cta_post(
    logo, patron, fonts, 
    "Probá gratis\ntu bot", 
    "automia.com.py"
)
```

## 🎨 Variaciones

El template incluye 3 tipos de posts:

1. **Welcome Post**: Logo + título + subtítulo
2. **List Post**: Título + lista de items con cajas
3. **CTA Post**: Logo + mensaje + botón con URL

Podés crear más funciones siguiendo el mismo patrón.

## 💡 Tips

- Usá `\n` para separar líneas en títulos
- Las fuentes se ajustan automáticamente
- Los colores se definen en CONFIG
- Todo se centra automáticamente

## 📦 GitHub

Para versionarlo:

```bash
git init
git add .
git commit -m "Initial commit: Automia IG template"
git remote add origin [tu-repo]
git push -u origin main
```

## 🔄 Actualizar

Simplemente editá CONFIG y volvé a ejecutar el script.
Los posts nuevos se guardan en `./output/`