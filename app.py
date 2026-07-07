from flask import Flask, request, send_from_directory
import os

app = Flask(__name__)
UPLOAD_FOLDER = './uploads'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route('/')
def index():
    return "Flask file upload server is running."

@app.route('/health')
def health():
    return {"status": "ok"}, 200

@app.route('/upload', methods=['POST'])
def upload():
    file = request.files.get('file')
    if not file:
        return {"error": "No file provided"}, 400
    
    filename = request.form.get('filename', file.filename)
    filename = os.path.basename(filename)  # 安全处理
    file.save(os.path.join(UPLOAD_FOLDER, filename))
    
    # 生成下载链接（使用你的 Render 域名）
    download_url = f"https://flask-sever-get8.onrender.com/download/{filename}"
    return {"url": download_url}, 200

@app.route('/download/<filename>')
def download(filename):
    return send_from_directory(UPLOAD_FOLDER, filename)

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)