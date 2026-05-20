import os
from PIL import Image, ImageDraw

def create_favicon_base(size=512):
    # Create transparent base
    img = Image.new('RGBA', (size, size), (255, 255, 255, 0))
    draw = ImageDraw.Draw(img)
    
    # 1. Draw rounded premium container in brand color (#D4A373)
    # Background color: D4A373
    primary_color = (212, 163, 115, 255)
    
    padding = size // 16
    radius = size // 4
    draw.rounded_rectangle(
        [(padding, padding), (size - padding, size - padding)],
        radius=radius,
        fill=primary_color
    )
    
    # Draw soft shadow (can be simulated by a slightly larger, darker, semi-transparent rounded rect behind it)
    # Since we want it clean, a nice solid rounded rect is extremely premium
    
    # 2. Draw white Paw Print
    # Let's adjust coordinates relative to size
    scale = size / 512.0
    
    # Draw main pad (center bottom-leftish to make space for van)
    # Pad center: (200, 280), size: 120x90
    draw.ellipse(
        [
            (200 - 65) * scale, (280 - 55) * scale,
            (200 + 65) * scale, (280 + 55) * scale
        ],
        fill=(255, 255, 255, 255)
    )
    
    # Draw 4 toes
    # Toe 1 (left outer)
    draw.ellipse(
        [
            (110 - 25) * scale, (220 - 30) * scale,
            (110 + 25) * scale, (220 + 30) * scale
        ],
        fill=(255, 255, 255, 255)
    )
    # Toe 2 (left inner)
    draw.ellipse(
        [
            (170 - 28) * scale, (150 - 35) * scale,
            (170 + 28) * scale, (150 + 35) * scale
        ],
        fill=(255, 255, 255, 255)
    )
    # Toe 3 (right inner)
    draw.ellipse(
        [
            (250 - 28) * scale, (150 - 35) * scale,
            (250 + 28) * scale, (250 + 35) * scale
        ],
        fill=(255, 255, 255, 255)
    )
    # Toe 4 (right outer)
    draw.ellipse(
        [
            (310 - 25) * scale, (220 - 30) * scale,
            (310 + 25) * scale, (220 + 30) * scale
        ],
        fill=(255, 255, 255, 255)
    )
    
    # 3. Draw white Grooming Van Shuttle on bottom right overlapping/offset
    # Van base box
    draw.rounded_rectangle(
        [
            (280 * scale, 290 * scale),
            (410 * scale, 370 * scale)
        ],
        radius=12 * scale,
        fill=(255, 255, 255, 255)
    )
    
    # Van front nose cabin
    draw.rounded_rectangle(
        [
            (380 * scale, 310 * scale),
            (425 * scale, 370 * scale)
        ],
        radius=8 * scale,
        fill=(255, 255, 255, 255)
    )
    
    # Van windshield cut (primary color D4A373)
    draw.polygon(
        [
            (395 * scale, 318 * scale),
            (415 * scale, 318 * scale),
            (415 * scale, 335 * scale),
            (395 * scale, 335 * scale)
        ],
        fill=primary_color
    )
    
    # Van wheels (dark color #6B705C)
    dark_color = (107, 112, 92, 255)
    draw.ellipse(
        [
            (310 - 14) * scale, (370 - 14) * scale,
            (310 + 14) * scale, (370 + 14) * scale
        ],
        fill=dark_color
    )
    draw.ellipse(
        [
            (390 - 14) * scale, (370 - 14) * scale,
            (390 + 14) * scale, (370 + 14) * scale
        ],
        fill=dark_color
    )
    
    # Wheel centers (white)
    draw.ellipse(
        [
            (310 - 5) * scale, (370 - 5) * scale,
            (310 + 5) * scale, (370 + 5) * scale
        ],
        fill=(255, 255, 255, 255)
    )
    draw.ellipse(
        [
            (390 - 5) * scale, (370 - 5) * scale,
            (390 + 5) * scale, (370 + 5) * scale
        ],
        fill=(255, 255, 255, 255)
    )
    
    return img

def main():
    print("Generating PawSpa brand favicon files...")
    
    # Create the high resolution base image
    base_img = create_favicon_base(512)
    
    # Save apple-touch-icon.png (180x180 is typical, let's make it 180x180)
    apple_icon = base_img.resize((180, 180), Image.Resampling.LANCZOS)
    apple_icon.save("apple-touch-icon.png", "PNG")
    print("Created apple-touch-icon.png (180x180)")
    
    # Save favicon-32x32.png
    fav32 = base_img.resize((32, 32), Image.Resampling.LANCZOS)
    fav32.save("favicon-32x32.png", "PNG")
    print("Created favicon-32x32.png (32x32)")
    
    # Save favicon-16x16.png
    fav16 = base_img.resize((16, 16), Image.Resampling.LANCZOS)
    fav16.save("favicon-16x16.png", "PNG")
    print("Created favicon-16x16.png (16x16)")
    
    # Save favicon.ico
    # We will build multi-resolution ico containing 16x16, 32x32, and 48x48
    fav48 = base_img.resize((48, 48), Image.Resampling.LANCZOS)
    
    # Pillow allows saving list of sizes inside an ICO file
    fav32_img = base_img.resize((32, 32), Image.Resampling.LANCZOS)
    fav16_img = base_img.resize((16, 16), Image.Resampling.LANCZOS)
    
    fav48.save("favicon.ico", format="ICO", sizes=[(16, 16), (32, 32), (48, 48)])
    print("Created favicon.ico (multi-resolution 16/32/48)")
    print("All favicon assets generated successfully!")

if __name__ == "__main__":
    main()
