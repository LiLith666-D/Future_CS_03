from flask import Flask, request, jsonify, send_file
from flask_cors import CORS
import os
from dotenv import load_dotenv
from crypto_utils import encrypt, decrypt

load_dotenv()

app = Flask(__name__)
CORS(app)

SECRET_KEY = os.getenv("SECRET_KEY").encode()
UPLOAD_FOLDER = os.getenv("UPLOAD_FOLDER")
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route("/upload", methods=["POST"])
def upload():
    files = request.files.getlist("files")
    for file in files:
        data = file.read()
        encrypted = encrypt(data, SECRET_KEY)
        with open(os.path.join(UPLOAD_FOLDER, file.filename), "wb") as f:
            f.write(encrypted)
    return jsonify({"status": "success"})

@app.route("/files", methods=["GET"])
def list_files():
    return jsonify(os.listdir(UPLOAD_FOLDER))

@app.route("/download/<filename>", methods=["GET"])
def download(filename):
    path = os.path.join(UPLOAD_FOLDER, filename)
    with open(path, "rb") as f:
        encrypted = f.read()
    decrypted = decrypt(encrypted, SECRET_KEY)

    temp_path = f"/tmp/{filename}"
    with open(temp_path, "wb") as f:
        f.write(decrypted)

    return send_file(temp_path, as_attachment=True, download_name=filename)

@app.route("/delete/<filename>", methods=["DELETE"])
def delete_file(filename):
    try:
        path = os.path.join(UPLOAD_FOLDER, filename)
        if os.path.exists(path):
            os.remove(path)
            return jsonify({"status": "success", "message": f"{filename} deleted"})
        else:
            return jsonify({"status": "error", "message": "File not found"}), 404
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500

if __name__ == "__main__":
    app.run(debug=True)