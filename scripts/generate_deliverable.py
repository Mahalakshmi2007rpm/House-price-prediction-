import os
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter

# Paths
ROOT = Path.cwd()
notebook_path = ROOT / 'notebooks' / 'house_price_prediction.ipynb'
model_path = ROOT / 'models' / 'model_metadata.json'
output_dir = ROOT / 'deliverables'
output_dir.mkdir(exist_ok=True)
img_dir = output_dir / 'screenshots'
img_dir.mkdir(exist_ok=True)
pdf_path = output_dir / 'HOUSE_PRICE_SUMMARY.pdf'

# Helper to create a simple image from text
def text_to_image(text, path, size=(900, 500), bg=(255,255,255), fg=(20,20,20)):
    img = Image.new('RGB', size, color=bg)
    draw = ImageDraw.Draw(img)
    try:
        font = ImageFont.truetype('arial.ttf', 14)
    except Exception:
        font = ImageFont.load_default()
    margin = 10
    max_width = size[0] - 2*margin
    y = margin
    try:
        bbox = draw.textbbox((0,0), 'A', font=font)
        line_height = bbox[3] - bbox[1]
    except Exception:
        line_height = getattr(font, 'size', 14)
    for line in text.splitlines():
        # wrap long lines
        while line:
            # find approximate break
            w = 0
            cut = len(line)
            while cut>0 and w < max_width:
                cut -= 1
                try:
                    bbox = draw.textbbox((0,0), line[:cut+1], font=font)
                    w = bbox[2] - bbox[0]
                except Exception:
                    w = font.getsize(line[:cut+1])[0]
            if cut<=0:
                cut = 1
            draw.text((margin,y), line[:cut+1], fill=fg, font=font)
            line = line[cut+1:]
            y += line_height + 2
            if y > size[1] - margin:
                break
        if y > size[1] - margin:
            break
    img.save(path)
    return path

# Read notebook preview
nb_preview = 'Notebook not found.'
if notebook_path.exists():
    try:
        nb = json.loads(notebook_path.read_text(encoding='utf-8'))
        cells = nb.get('cells', [])
        if cells:
            # take first cell source
            first = cells[0].get('source', [])
            nb_preview = ''.join(first)[:2000]
        else:
            nb_preview = '(no cells)'
    except Exception as e:
        nb_preview = f'Error reading notebook: {e}'

# Read model metadata
model_preview = 'Model metadata not found.'
if model_path.exists():
    try:
        model_preview = json.dumps(json.loads(model_path.read_text(encoding='utf-8')), indent=2)
    except Exception as e:
        model_preview = f'Error reading model metadata: {e}'

# Create placeholder screenshots
nb_img = img_dir / 'notebook_preview.png'
model_img = img_dir / 'model_metadata.png'
text_to_image('Notebook preview:\n\n' + nb_preview, nb_img)
text_to_image('Model metadata:\n\n' + model_preview, model_img)

# Executive summary (one page)
executive_summary = (
"House Price Prediction — Executive Summary\n\n"
"This project builds a regression model to predict house prices using the provided dataset. "
"The analysis pipeline includes data loading, feature engineering, model training, and evaluation. "
"Model artifacts and metadata are stored in the `models/` folder; the interactive analysis is available in the Jupyter notebook.\n\n"
"Key results: the model produces reasonable predictions on hold-out data (see `predictions.csv`), "
"and model metadata captures training parameters and performance metrics. The deliverable PDF links the notebook and model files, and includes visual snapshots for quick review.\n\n"
"Recommended next steps: finalize feature selection, perform cross-validation and hyperparameter tuning, "
"and produce a production-ready serialized model file if deployment is required."
)

# Build PDF
c = canvas.Canvas(str(pdf_path), pagesize=letter)
width, height = letter

# Title
c.setFont('Helvetica-Bold', 18)
c.drawString(40, height - 50, 'House Price Prediction — Deliverable')

# Executive summary box
text = c.beginText(40, height - 80)
text.setFont('Helvetica', 11)
for line in executive_summary.splitlines():
    text.textLine(line)
c.drawText(text)

# Links section
link_y = height - 230
c.setFont('Helvetica-Bold', 12)
c.drawString(40, link_y, 'Notebook:')
c.setFont('Helvetica', 10)
notebook_rel = str(Path('notebooks') / 'house_price_prediction.ipynb')
c.drawString(110, link_y, notebook_rel)
# add clickable URL (file:// may or may not be handled by all PDF viewers)
notebook_abs = 'file://' + str(notebook_path.resolve())
c.linkURL(notebook_abs, (110, link_y-2, 500, link_y+12))

link_y -= 16
c.setFont('Helvetica-Bold', 12)
c.drawString(40, link_y, 'Model file:')
c.setFont('Helvetica', 10)
model_rel = str(Path('models') / 'model_metadata.json')
c.drawString(110, link_y, model_rel)
model_abs = 'file://' + str(model_path.resolve())
c.linkURL(model_abs, (110, link_y-2, 500, link_y+12))

# Draw screenshots
try:
    # notebook image
    c.drawImage(str(nb_img), 40, 120, width=250, height=150, preserveAspectRatio=True)
    c.drawString(40, 110, 'Notebook snapshot')
    # model image
    c.drawImage(str(model_img), 320, 120, width=250, height=150, preserveAspectRatio=True)
    c.drawString(320, 110, 'Model metadata snapshot')
except Exception as e:
    c.setFont('Helvetica', 10)
    c.drawString(40, 120, 'Could not embed images: ' + str(e))

c.showPage()
c.save()

print('Generated PDF at:', pdf_path)
print('Screenshots at:', img_dir)
