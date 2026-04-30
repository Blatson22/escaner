# Escáner Inteligente de Escritura a Mano

Un sistema web que convierte imágenes de escritura a mano en texto digital usando inteligencia artificial.

## Características

- **Reconocimiento OCR avanzado**: Usa EasyOCR con modelos de machine learning
- **Preprocesamiento inteligente**: Mejora de imágenes para mejor precisión
- **Análisis letra por letra**: Procesamiento detallado de cada carácter
- **Interfaz web intuitiva**: Arrastrar y soltar imágenes
- **Exportación a PDF**: Resultados formateados en PDF
- **Soporte múltiple**: PNG, JPG, JPEG, BMP, TIFF

## Requisitos

- Python 3.7+
- Las dependencias listadas en requirements.txt

## Instalación

1. Clona o descarga el proyecto
2. Instala las dependencias:
   ```bash
   pip install -r requirements.txt
   ```

## Uso

1. Ejecuta la aplicación:
   ```bash
   python app/main.py
   ```

2. Abre tu navegador y ve a `http://localhost:5000`

3. Sube una imagen con escritura a mano

4. El sistema procesará la imagen y descargará un PDF con el texto reconocido

## Estructura del Proyecto

```
newpt/
├── app/
│   ├── __init__.py
│   ├── main.py          # Aplicación Flask principal
│   └── ocr_engine.py    # Motor OCR con preprocesamiento
├── static/
│   ├── css/
│   └── js/
├── templates/
│   └── index.html       # Interfaz web
├── uploads/             # Directorio temporal para imágenes
├── outputs/             # Directorio para PDFs generados
├── requirements.txt     # Dependencias
└── README.md
```

## Tecnologías

- **Flask**: Framework web
- **EasyOCR**: Reconocimiento óptico de caracteres
- **OpenCV**: Procesamiento de imágenes
- **ReportLab**: Generación de PDFs
- **NumPy**: Operaciones numéricas

## Notas

- El primer uso puede tardar más debido a la descarga de modelos de EasyOCR
- La calidad del reconocimiento depende de la claridad de la imagen original
- El sistema está optimizado para español

## Licencia

Proyecto educativo.