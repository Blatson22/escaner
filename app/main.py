from flask import Flask, render_template, request, send_file
from app.ocr_engine import HandwritingScanner
from reportlab.pdfgen import canvas
import os

app = Flask(__name__)
scanner = HandwritingScanner()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload():
    if 'file' not in request.files:
        return "No file part", 400
    
    file = request.files['file']
    if file.filename == '':
        return "No selected file", 400
    
    if file and file.filename.lower().endswith(('.png', '.jpg', '.jpeg', '.bmp', '.tiff')):
        # Guardar temporalmente el archivo
        uploaded_file_path = os.path.join('uploads', file.filename)
        os.makedirs('uploads', exist_ok=True)
        file.save(uploaded_file_path)
        
        try:
            # Procesar imagen
            letters, original_img = scanner.analyze_letter_by_letter(uploaded_file_path)
            full_text = scanner.get_full_text(letters)
            
            # Generar PDF
            pdf_path = os.path.join('outputs', f"{os.path.splitext(file.filename)[0]}_output.pdf")
            os.makedirs('outputs', exist_ok=True)
            
            c = canvas.Canvas(pdf_path)
            c.setFont("Helvetica", 12)
            text = full_text.split('\n')
            y_position = 750
            for line in text:
                c.drawString(50, y_position, line)
                y_position -= 20
            c.save()
            
            # Limpiar archivos temporales
            os.remove(uploaded_file_path)
            
            return send_file(pdf_path, as_attachment=True)
        except Exception as e:
            return f"Error: {str(e)}", 500
    else:
        return "File type not allowed", 400

if __name__ == '__main__':
    app.run(debug=True)