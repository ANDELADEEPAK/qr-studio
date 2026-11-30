import qrcode
from io import BytesIO

def generate_qr(url):

    qr = qrcode.QRCode()

    qr.add_data(url)

    img = qr.make_image()

    buffer = BytesIO()

    img.save(buffer, format="PNG")

    buffer.seek(0)

    return buffer