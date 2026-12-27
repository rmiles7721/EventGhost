"""
Write the window pictures of try_plugins.py to the log, as one base64 image.

This lets them be looked at where the build artifacts cannot be downloaded.
"""
import base64
import glob
import io
import sys
import textwrap
from os.path import join

from PIL import Image

COLUMNS = 6

pictures = [
    Image.open(path) for path in sorted(glob.glob(join(sys.argv[1], "window-*.png")))
]
if not pictures:
    sys.exit("no pictures")
width = max(picture.width for picture in pictures)
height = max(picture.height for picture in pictures)
rows = -(-len(pictures) // COLUMNS)
sheet = Image.new("RGB", (width * COLUMNS, height * rows), "gray")
for number, picture in enumerate(pictures):
    row, column = divmod(number, COLUMNS)
    sheet.paste(picture, (column * width, row * height))
data = io.BytesIO()
sheet.quantize(32, dither=Image.Dither.NONE).save(data, "PNG")
print("::group::pictures")
for line in textwrap.wrap(base64.b64encode(data.getvalue()).decode("ascii"), 4000):
    print("PICTURE " + line)
print("::endgroup::")
