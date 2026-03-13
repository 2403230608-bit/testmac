import qrcode
url = input("Enter the URL to generate QR code: ").strip()
qr = qrcode.QRCode(version=1, box_size=10, border=5)
file_path = "C:\\Users\\kirby\\LABS\\05IDESVA\\lab1\\codigofuente\\qr_code.png"
qr.add_data(url)
img = qr.make_image(fill='black', back_color='white')
img.save(file_path)