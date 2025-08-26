from flask import Flask, request, render_template_string
import zipfile
import os

app = Flask(__name__)

UPLOAD_FOLDER = "./uploads"
LAB_UNZIP = "./lab_unzip"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(LAB_UNZIP, exist_ok=True)

HTML_FORM = """
<h2>Lab Upload ZIP (Zip Slip)</h2>
<form method="POST" enctype="multipart/form-data">
  <input type="file" name="zipfile">
  <input type="submit" value="Upload">
</form>
"""

@app.route("/", methods=["GET", "POST"])
def upload_zip():
    if request.method == "POST":
        file = request.files.get("zipfile")
        if file and file.filename.endswith(".zip"):
            zip_path = os.path.join(UPLOAD_FOLDER, file.filename)
            file.save(zip_path)

            #  LỖ HỔNG: giải nén trực tiếp
            with zipfile.ZipFile(zip_path, 'r') as zf:
                zf.extractall(LAB_UNZIP) #đây là chổ mà lỗi mà zipslip xãy ra
            
            return f"Đã upload và giải nén: {file.filename}"
    return render_template_string(HTML_FORM)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
