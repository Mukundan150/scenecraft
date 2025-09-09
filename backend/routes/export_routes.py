import io
import base64
from flask import request, jsonify, send_file
from PIL import Image
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter, landscape
from reportlab.lib.utils import ImageReader
from pptx import Presentation
from pptx.util import Inches, Pt
from storyboards_store import get_storyboard, storyboard_exists

def register_export_routes(app):
    
    @app.route('/export_pdf', methods=['GET'])
    def export_pdf():
        """
        Exports the storyboard as a PDF file.
        Accepts 'storyboard_id' as a query parameter.
        """
        storyboard_id = request.args.get('storyboard_id')
        if not storyboard_id or not storyboard_exists(storyboard_id):
            return jsonify({"error": "Invalid or missing storyboard_id"}), 400

        data = get_storyboard(storyboard_id)
        storyboard = data['scenes']
        
        buffer = io.BytesIO()
        c = canvas.Canvas(buffer, pagesize=landscape(letter))

        for panel in storyboard:
            # Decode base64 image
            try:
                img_data = base64.b64decode(panel['image'])
                img = Image.open(io.BytesIO(img_data))
                img_reader = ImageReader(img)
            except Exception:
                img_reader = None

            # Draw image
            if img_reader:
                c.drawImage(img_reader, 50, 250, width=500, height=281, preserveAspectRatio=True, mask='auto')
            # Draw text
            c.setFont("Helvetica-Bold", 14)
            c.drawString(50, 200, f"Scene: {panel['text']}")
            c.showPage()

        c.save()
        buffer.seek(0)
        return send_file(
            buffer,
            as_attachment=True,
            download_name=f"storyboard_{storyboard_id}.pdf",
            mimetype='application/pdf'
        )

    @app.route('/export_pptx', methods=['GET'])
    def export_pptx():
        """
        Exports the storyboard as a PowerPoint file.
        Accepts 'storyboard_id' as a query parameter.
        """
        storyboard_id = request.args.get('storyboard_id')
        if not storyboard_id or not storyboard_exists(storyboard_id):
            return jsonify({"error": "Invalid or missing storyboard_id"}), 400

        data = get_storyboard(storyboard_id)
        storyboard = data['scenes']

        prs = Presentation()
        prs.slide_width = Inches(13.33)
        prs.slide_height = Inches(7.5)

        for panel in storyboard:
            slide = prs.slides.add_slide(prs.slide_layouts[5])  # Blank slide
            # Add image
            try:
                img_data = base64.b64decode(panel['image'])
                img_stream = io.BytesIO(img_data)
                slide.shapes.add_picture(img_stream, Inches(1), Inches(1.5), width=Inches(6), height=Inches(3.375))
            except Exception:
                pass
            # Add text
            left = Inches(0.5)
            top = Inches(5)
            width = Inches(12)
            height = Inches(1)
            txBox = slide.shapes.add_textbox(left, top, width, height)
            tf = txBox.text_frame
            tf.text = f"Scene: {panel['text']}"
            for paragraph in tf.paragraphs:
                for run in paragraph.runs:
                    run.font.size = Pt(14)

        buffer = io.BytesIO()
        prs.save(buffer)
        buffer.seek(0)
        return send_file(
            buffer,
            as_attachment=True,
            download_name=f"storyboard_{storyboard_id}.pptx",
            mimetype='application/vnd.openxmlformats-officedocument.presentationml.presentation'
        )
