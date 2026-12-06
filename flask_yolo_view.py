from flask import Flask, request, render_template_string
import torch
import cv2
import numpy as np
import base64

app = Flask(__name__)

# 加载模型
model = torch.hub.load(
    './',
    'custom',
    path='yolov5s.pt',
    source='local'
)

# 网页 HTML
HTML = '''
<!DOCTYPE html>
<html>
<head>
    <title>YOLOv5 检测</title>
</head>
<body>

    <h2>上传图片进行检测</h2>

    <form method="POST" enctype="multipart/form-data">
        <input type="file" name="image">
        <input type="submit" value="上传并检测">
    </form>

    {% if img %}
        <h3>检测结果：</h3>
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

        # 读取图片
        img_bytes = file.read()

        npimg = np.frombuffer(img_bytes, np.uint8)

        img = cv2.imdecode(npimg, cv2.IMREAD_COLOR)

        # YOLOv5 推理
        results = model(img)

        # 渲染结果
        results.render()

        # 获取结果图片
        result_img = results.ims[0]

        # 转 jpg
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