import qrcode

url = "http://192.168.1.9:5001/status/facultyID123"
qr = qrcode.make(url)

qr.save("facultyID123_qr.png")

print("QR code generated and saved as facultyID123_qr.png")