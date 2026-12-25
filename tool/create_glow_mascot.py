import os
import pptx
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from PIL import Image, ImageDraw, ImageFilter

# Generate a glowing neon mascot asset
im = Image.open('tool/mascot_circle.png').convert('RGBA')
w, h = im.size

# Add a vibrant glowing halo behind mascot
glow_size = (w + 120, h + 120)
glow_img = Image.new('RGBA', glow_size, (0, 0, 0, 0))
draw = ImageDraw.Draw(glow_img)
# Draw luminous radial circles
draw.ellipse((30, 30, w + 90, h + 90), fill=(16, 185, 129, 90))
draw.ellipse((45, 45, w + 75, h + 75), fill=(52, 211, 153, 140))
glow_blurred = glow_img.filter(ImageFilter.GaussianBlur(25))

# Paste mascot on top
glow_blurred.paste(im, (60, 60), im)
glow_blurred.save('tool/mascot_glowing.png')
print('Created tool/mascot_glowing.png')
