from flask import Flask, request, render_template_string
import torch
import cv2
import numpy as np
import base64

app = Flask(__name__)

# Load model
model = torch.hub.load(
    './',
    'custom',
    path='yolov5s.pt',
    source='local'
)

# Web page HTML
HTML = '''
<!DOCTYPE html>
<html>
<head>
    <title>YOLOv5 Detection</title>
</head>
<body>

    <h2>Upload Image for Detection</h2>

    <form method="POST" enctype="multipart/form-data">
        <input type="file" name="image">
        <input type="submit" value="Upload & Detect">
    </form>

    {% if img %}
        <h3>Detection Result:</h3>
        <img src="data:image/jpg;base64,{{ img }}" width="600">
    {% endif %}

</body>
</html>
'''

@app.route('/', methods=['GET', 'POST'])
def index():

    img_base64 = None

    if request.method == 'POST':

        file = request.files['image']

        # Read image
        img_bytes = file.read()

        npimg = np.frombuffer(img_bytes, np.uint8)

        img = cv2.imdecode(npimg, cv2.IMREAD_COLOR)

        # YOLOv5 inference
        results = model(img)

        # Render results
        results.render()

        # Get result image
        result_img = results.ims[0]

        # Convert to jpg
        _, buffer = cv2.imencode('.jpg', result_img)

        # base64
        img_base64 = base64.b64encode(buffer).decode('utf-8')

    return render_template_string(
        HTML,
        img=img_base64
    )

if __name__ == '__main__':
    app.run(
        host='0.0.0.0',
        port=8000,
        debug=True
    )