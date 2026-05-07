from PIL import Image, ImageDraw
import math

# Logo - chain link icon (64x64)
def generate_logo():
    size = 64
    img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    color = (160, 196, 255, 255)
    bg = (26, 26, 26, 255)
    w = 4

    # Left ring
    draw.ellipse([8, 22, 34, 42], outline=color, width=w)
    # Right ring
    draw.ellipse([30, 22, 56, 42], outline=color, width=w)
    # Cover overlap seam
    draw.rectangle([21, 26, 43, 38], fill=bg)
    # Redraw inner overlap lines
    draw.line([21, 26, 43, 26], fill=color, width=w)
    draw.line([21, 38, 43, 38], fill=color, width=w)

    img.save("static/logo.png")
    print("logo.png generated")

# Copy icon (16x16) - two overlapping squares
def generate_copy_icon():
    size = 32
    img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    color = (160, 196, 255, 255)

    # Back square
    draw.rectangle([10, 4, 28, 22], outline=color, width=2)
    # Front square
    draw.rectangle([4, 10, 22, 28], fill=(26, 26, 26, 255), outline=color, width=2)

    img.save("static/copy.png")
    print("copy.png generated")

# Arrow icon for redirect
def generate_arrow_icon():
    size = 32
    img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    color = (160, 196, 255, 255)
    w = 3

    # Horizontal line
    draw.line([4, 16, 22, 16], fill=color, width=w)
    # Arrowhead
    draw.line([14, 8, 22, 16], fill=color, width=w)
    draw.line([14, 24, 22, 16], fill=color, width=w)
    # Top-right corner arrow (external link)
    draw.line([18, 6, 26, 6], fill=color, width=w)
    draw.line([26, 6, 26, 14], fill=color, width=w)

    img.save("static/arrow.png")
    print("arrow.png generated")

generate_logo()
generate_copy_icon()
generate_arrow_icon()
print("All images generated.")
