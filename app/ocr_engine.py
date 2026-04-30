import cv2
import numpy as np

class HandwritingScanner:
    def __init__(self):
        # Inicializar el lector OCR (EasyOCR soporta escritura a mano)
        # Nota: El usuario debe instalar easyocr y torch si es necesario
        try:
            import easyocr
            self.reader = easyocr.Reader(['es'], gpu=False)  # Español, sin GPU
        except ImportError:
            self.reader = None
            print("Advertencia: EasyOCR no está instalado. Instálalo con: pip install easyocr torch")

    def preprocess_image(self, image_path):
        """Preprocesa la imagen para mejorar el reconocimiento"""
        # Leer imagen
        img = cv2.imread(image_path)
        if img is None:
            raise ValueError(f"No se pudo leer la imagen en {image_path}")
        
        # Convertir a escala de grises
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        
        # Aplicar umbral adaptativo para binarizar
        thresh = cv2.adaptiveThreshold(gray, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, 
                                      cv2.THRESH_BINARY_INV, 11, 2)
        
        # Reducir ruido
        denoised = cv2.medianBlur(thresh, 3)
        
        # Dilatar para conectar partes de letras
        kernel = np.ones((2,2), np.uint8)
        processed = cv2.dilate(denoised, kernel, iterations=1)
        
        return processed, img

    def analyze_letter_by_letter(self, image_path):
        """Analiza la imagen letra por letra y devuelve resultados detallados"""
        if self.reader is None:
            raise RuntimeError("EasyOCR no está disponible. Instala las dependencias necesarias.")
        
        # Preprocesar imagen
        processed_img, original_img = self.preprocess_image(image_path)
        
        # Obtener resultados OCR con cajas delimitadoras
        # EasyOCR devuelve: (bbox, text, confidence)
        results = self.reader.readtext(processed_img)
        
        letters = []
        for bbox, text, conf in results:
            # Extraer coordenadas de la caja (formato: [[x1,y1], [x2,y2], [x3,y3], [x4,y4]])
            x_coords = [p[0] for p in bbox]
            y_coords = [p[1] for p in bbox]
            x_min, x_max = min(x_coords), max(x_coords)
            y_min, y_max = min(y_coords), max(y_coords)
            
            # Recortar la región de la letra/carácter
            letter_region = processed_img[y_min:y_max, x_min:x_max]
            
            letters.append({
                'text': text,
                'confidence': conf,
                'bbox': bbox,
                'region': letter_region,
                'position': (x_min, y_min, x_max, y_max)
            })
        
        # Ordenar letras de izquierda a derecha, arriba a abajo
        letters.sort(key=lambda l: (l['position'][1], l['position'][0]))
        
        return letters, original_img

    def get_full_text(self, letters):
        """Obtiene el texto completo concatenando las letras detectadas"""
        return ' '.join([l['text'] for l in letters])