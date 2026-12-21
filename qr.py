import qrcode

img = qrcode.make("https://www.youtube.com/watch?v=QDia3e12czc")

img.save("qr.png", "PNG")