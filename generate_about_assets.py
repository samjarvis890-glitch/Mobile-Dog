import os
import math
from PIL import Image, ImageDraw, ImageFont

# Curated harmonious premium color palettes matching the luxury brand identity
PALETTES = {
    "slate_bronze": {"bg_start": (15, 18, 26), "bg_end": (35, 43, 59), "accent": (212, 163, 115), "text": (255, 255, 255)},
    "sage_wellness": {"bg_start": (45, 52, 38), "bg_end": (75, 87, 63), "accent": (254, 250, 224), "text": (255, 255, 255)},
    "peach_terracotta": {"bg_start": (180, 83, 9), "bg_end": (245, 158, 11), "accent": (254, 243, 199), "text": (255, 255, 255)},
    "emerald_gold": {"bg_start": (6, 40, 25), "bg_end": (16, 75, 48), "accent": (212, 163, 115), "text": (255, 255, 255)},
    "indigo_lavender": {"bg_start": (30, 20, 70), "bg_end": (67, 56, 202), "accent": (196, 181, 253), "text": (255, 255, 255)},
    "charcoal_gold": {"bg_start": (15, 15, 15), "bg_end": (38, 38, 38), "accent": (212, 163, 115), "text": (255, 255, 255)},
    "rose_maroon": {"bg_start": (76, 5, 25), "bg_end": (159, 18, 57), "accent": (254, 205, 211), "text": (255, 255, 255)},
    "ocean_teal": {"bg_start": (4, 47, 46), "bg_end": (13, 148, 136), "accent": (204, 251, 241), "text": (255, 255, 255)},
    "rose_gold": {"bg_start": (67, 20, 45), "bg_end": (131, 24, 67), "accent": (251, 207, 232), "text": (255, 255, 255)},
}

# Image dimensions configuration
SIZES = {
    "portrait": (800, 1000),
    "landscape": (800, 600),
    "square": (600, 600),
    "banner": (1200, 800),
    "avatar": (300, 300),
    "thumbnail": (240, 160)
}

# Define drawing helper functions for beautiful icons
def draw_gradient_background(draw, width, height, start_color, end_color):
    """Draws a smooth linear vertical gradient background."""
    for y in range(height):
        r = int(start_color[0] + (end_color[0] - start_color[0]) * (y / height))
        g = int(start_color[1] + (end_color[1] - start_color[1]) * (y / height))
        b = int(start_color[2] + (end_color[2] - start_color[2]) * (y / height))
        draw.line([(0, y), (width, y)], fill=(r, g, b))

def draw_decorative_frames(draw, width, height, accent_color):
    """Draws sleek concentric border frames and artistic corner brackets."""
    # Outer frame
    draw.rectangle([15, 15, width - 15, height - 15], outline=accent_color, width=2)
    # Inner thin frame with transparency look (approximated)
    draw.rectangle([25, 25, width - 25, height - 25], outline=accent_color, width=1)
    
    # Corner brackets (thick visual accents)
    size = min(width, height) // 12
    # Top-Left
    draw.line([(25, 25), (25 + size, 25)], fill=accent_color, width=4)
    draw.line([(25, 25), (25, 25 + size)], fill=accent_color, width=4)
    # Top-Right
    draw.line([(width - 25, 25), (width - 25 - size, 25)], fill=accent_color, width=4)
    draw.line([(width - 25, 25), (width - 25, 25 + size)], fill=accent_color, width=4)
    # Bottom-Left
    draw.line([(25, height - 25), (25 + size, height - 25)], fill=accent_color, width=4)
    draw.line([(25, height - 25), (25, height - 25 - size)], fill=accent_color, width=4)
    # Bottom-Right
    draw.line([(width - 25, height - 25), (width - 25 - size, height - 25)], fill=accent_color, width=4)
    draw.line([(width - 25, height - 25), (width - 25, height - 25 - size)], fill=accent_color, width=4)

def draw_paw_print(draw, cx, cy, r, color):
    """Draws a beautiful, stylized canine paw print."""
    # Main pad (oval shape)
    pad_w = int(r * 1.25)
    pad_h = int(r * 1.05)
    draw.ellipse([cx - pad_w//2, cy - pad_h//3, cx + pad_w//2, cy + pad_h//1.5], fill=color)
    # 4 toes
    toe_r = int(r * 0.38)
    draw.ellipse([cx - int(r*0.75) - toe_r, cy - int(r*0.35) - toe_r, cx - int(r*0.75) + toe_r, cy - int(r*0.35) + toe_r], fill=color)
    draw.ellipse([cx - int(r*0.32) - toe_r, cy - int(r*0.82) - toe_r, cx - int(r*0.32) + toe_r, cy - int(r*0.82) + toe_r], fill=color)
    draw.ellipse([cx + int(r*0.32) - toe_r, cy - int(r*0.82) - toe_r, cx + int(r*0.32) + toe_r, cy - int(r*0.82) + toe_r], fill=color)
    draw.ellipse([cx + int(r*0.75) - toe_r, cy - int(r*0.35) - toe_r, cx + int(r*0.75) + toe_r, cy - int(r*0.35) + toe_r], fill=color)

def draw_star(draw, cx, cy, r, color):
    """Draws a gorgeous 5-pointed star."""
    points = []
    for i in range(10):
        angle = i * math.pi / 5 - math.pi / 2
        curr_r = r if i % 2 == 0 else r * 0.4
        x = cx + int(curr_r * math.cos(angle))
        y = cy + int(curr_r * math.sin(angle))
        points.append((x, y))
    draw.polygon(points, fill=color)

def draw_heart(draw, cx, cy, r, color):
    """Draws a cute heart shape."""
    # Approximate using 2 circles and a polygon
    r_sub = int(r * 0.55)
    draw.ellipse([cx - r_sub - int(r*0.4), cy - r_sub - int(r*0.2), cx - int(r*0.4) + r_sub, cy - int(r*0.2) + r_sub], fill=color)
    draw.ellipse([cx - r_sub + int(r*0.4), cy - r_sub - int(r*0.2), cx + int(r*0.4) + r_sub, cy - int(r*0.2) + r_sub], fill=color)
    
    points = [
        (cx - int(r*0.9), cy),
        (cx + int(r*0.9), cy),
        (cx, cy + int(r*1.1))
    ]
    draw.polygon(points, fill=color)

def draw_bone(draw, cx, cy, w, color):
    """Draws a sleek stylized pet bone."""
    h = int(w * 0.3)
    # Shaft
    draw.rectangle([cx - w//2 + h, cy - h//2, cx + w//2 - h, cy + h//2], fill=color)
    # Four circular bone ends
    end_r = int(h * 0.75)
    draw.ellipse([cx - w//2 + h//2 - end_r, cy - h//2 - end_r, cx - w//2 + h//2 + end_r, cy - h//2 + end_r], fill=color)
    draw.ellipse([cx - w//2 + h//2 - end_r, cy + h//2 - end_r, cx - w//2 + h//2 + end_r, cy + h//2 + end_r], fill=color)
    draw.ellipse([cx + w//2 - h//2 - end_r, cy - h//2 - end_r, cx + w//2 - h//2 + end_r, cy - h//2 + end_r], fill=color)
    draw.ellipse([cx + w//2 - h//2 - end_r, cy + h//2 - end_r, cx + w//2 - h//2 + end_r, cy + h//2 + end_r], fill=color)

def draw_laurel_wreath(draw, cx, cy, r, color):
    """Draws a beautiful golden laurel wreath surrounding a monogram."""
    # Draw arc leaves
    for angle_deg in range(40, 320, 20):
        angle = angle_deg * math.pi / 180
        # Draw a small leaf ellipse
        lx = cx + int((r * 0.95) * math.cos(angle))
        ly = cy + int((r * 0.95) * math.sin(angle))
        leaf_r = r // 12
        draw.ellipse([lx - leaf_r, ly - leaf_r, lx + leaf_r, ly + leaf_r], fill=color)
    # Outline arc
    draw.arc([cx - r, cy - r, cx + r, cy + r], start=40, end=320, fill=color, width=2)

def draw_van_silhouette(draw, cx, cy, w, color):
    """Draws an elegant, sleek side silhouette of a luxury Mercedes sprinter grooming van."""
    h = int(w * 0.5)
    
    # Body
    draw.rectangle([cx - w//2, cy - h//3, cx + w//2 - int(w*0.1), cy + h//3], fill=color)
    # Slanted front cabin
    cabin_points = [
        (cx + w//2 - int(w*0.1), cy - h//3),
        (cx + w//2, cy),
        (cx + w//2, cy + h//3),
        (cx + w//2 - int(w*0.1), cy + h//3)
    ]
    draw.polygon(cabin_points, fill=color)
    
    # Roof details / AC unit
    draw.rectangle([cx - int(w*0.2), cy - h//3 - int(h*0.1), cx + int(w*0.2), cy - h//3], fill=color)
    
    # Windows (negative space or accent)
    win_color = (0, 0, 0, 100) # Simple transparent outline/black cut
    draw.rectangle([cx + int(w*0.1), cy - int(h*0.22), cx + int(w*0.35), cy], fill=win_color)
    draw.rectangle([cx - int(w*0.3), cy - int(h*0.22), cx - int(w*0.05), cy], fill=win_color)
    
    # Wheels
    wheel_r = int(h * 0.2)
    # Left wheel
    draw.ellipse([cx - int(w*0.25) - wheel_r, cy + h//3 - wheel_r, cx - int(w*0.25) + wheel_r, cy + h//3 + wheel_r], fill=(20, 20, 20))
    draw.ellipse([cx - int(w*0.25) - wheel_r//2, cy + h//3 - wheel_r//2, cx - int(w*0.25) + wheel_r//2, cy + h//3 + wheel_r//2], fill=color)
    # Right wheel
    draw.ellipse([cx + int(w*0.2) - wheel_r, cy + h//3 - wheel_r, cx + int(w*0.2) + wheel_r, cy + h//3 + wheel_r], fill=(20, 20, 20))
    draw.ellipse([cx + int(w*0.2) - wheel_r//2, cy + h//3 - wheel_r//2, cx + int(w*0.2) + wheel_r//2, cy + h//3 + wheel_r//2], fill=color)

def draw_bathtub(draw, cx, cy, w, color):
    """Draws a premium bathtub silhouette with hot steam bubbles."""
    h = int(w * 0.45)
    
    # Tub body
    draw.rectangle([cx - w//2, cy - h//6, cx + w//2, cy + h//3], fill=color)
    # Rounded bottom corners
    draw.ellipse([cx - w//2, cy + h//6, cx - w//2 + h//2, cy + h//3 + h//6], fill=color)
    draw.ellipse([cx + w//2 - h//2, cy + h//6, cx + w//2, cy + h//3 + h//6], fill=color)
    draw.rectangle([cx - w//2 + h//4, cy + h//3, cx + w//2 - h//4, cy + h//3 + h//8], fill=color)
    
    # Tub rim
    draw.rectangle([cx - int(w*0.55), cy - h//6 - int(h*0.1), cx + int(w*0.55), cy - h//6], fill=color)
    
    # Faucet & Shower curve
    draw.line([(cx + int(w*0.45), cy - h//6 - int(h*0.1)), (cx + int(w*0.45), cy - h//6 - int(h*0.45))], fill=color, width=5)
    draw.line([(cx + int(w*0.45), cy - h//6 - int(h*0.45)), (cx + int(w*0.3), cy - h//6 - int(h*0.45))], fill=color, width=5)
    
    # Bubbles (various circles)
    draw.ellipse([cx - int(w*0.2), cy - h//3, cx - int(w*0.2) + 12, cy - h//3 + 12], fill=color)
    draw.ellipse([cx - int(w*0.05), cy - h//2, cx - int(w*0.05) + 18, cy - h//2 + 18], fill=color)
    draw.ellipse([cx + int(w*0.15), cy - h//3 - 8, cx + int(w*0.15) + 14, cy - h//3 + 6], fill=color)

def draw_crown(draw, cx, cy, w, color):
    """Draws a beautiful luxury crown silhouette."""
    h = int(w * 0.6)
    points = [
        (cx - w//2, cy + h//2),
        (cx - w//2, cy - h//4),
        (cx - int(w*0.25), cy + h//6),
        (cx, cy - h//2),
        (cx + int(w*0.25), cy + h//6),
        (cx + w//2, cy - h//4),
        (cx + w//2, cy + h//2)
    ]
    draw.polygon(points, fill=color)
    
    # Little jewels on points
    jewel_r = w // 15
    draw.ellipse([cx - w//2 - jewel_r, cy - h//4 - jewel_r, cx - w//2 + jewel_r, cy - h//4 + jewel_r], fill=color)
    draw.ellipse([cx - jewel_r, cy - h//2 - jewel_r, cx + jewel_r, cy - h//2 + jewel_r], fill=color)
    draw.ellipse([cx + w//2 - jewel_r, cy - h//4 - jewel_r, cx + w//2 + jewel_r, cy - h//4 + jewel_r], fill=color)
    
    # Base strap lines
    draw.rectangle([cx - w//2, cy + h//2 + 4, cx + w//2, cy + h//2 + 10], fill=color)

def draw_scissors(draw, cx, cy, r, color):
    """Draws crossed groomer shears silhouette."""
    # Ring handles
    draw.ellipse([cx - r - 5, cy + r//3 - 15, cx - 5, cy + r//3 + 15], outline=color, width=4)
    draw.ellipse([cx + 5, cy + r//3 - 15, cx + r + 5, cy + r//3 + 15], outline=color, width=4)
    
    # Shear Blades
    draw.polygon([(cx - 8, cy + r//3), (cx - 2, cy - r), (cx - 10, cy - r)], fill=color)
    draw.polygon([(cx + 8, cy + r//3), (cx + 2, cy - r), (cx + 10, cy - r)], fill=color)
    
    # Center screw
    draw.ellipse([cx - 4, cy - 4, cx + 4, cy + 4], fill=color)

def draw_smartphone(draw, cx, cy, w, color):
    """Draws smartphone outline displaying a paw print."""
    h = int(w * 1.6)
    
    # Frame
    draw.rectangle([cx - w//2, cy - h//2, cx + w//2, cy + h//2], outline=color, width=4)
    # Notch/Home buttons
    draw.rectangle([cx - w//6, cy - h//2 + 4, cx + w//6, cy - h//2 + 10], fill=color)
    draw.ellipse([cx - 6, cy + h//2 - 14, cx + 6, cy + h//2 - 2], outline=color, width=2)
    
    # Mini Paw on screen
    draw_paw_print(draw, cx, cy, w//4, color)

def draw_bow_tie(draw, cx, cy, w, color):
    """Draws a premium bow tie / signature ribbon."""
    h = int(w * 0.55)
    
    # Two wings of the bow tie
    draw.polygon([(cx, cy), (cx - w//2, cy - h//2), (cx - w//2, cy + h//2)], fill=color)
    draw.polygon([(cx, cy), (cx + w//2, cy - h//2), (cx + w//2, cy + h//2)], fill=color)
    
    # Ribbon hanging tails
    draw.polygon([(cx - w//8, cy), (cx - w//3, cy + int(h*0.95)), (cx - w//12, cy + int(h*0.85))], fill=color)
    draw.polygon([(cx + w//12, cy), (cx + w//3, cy + int(h*0.95)), (cx + w//8, cy + int(h*0.85))], fill=color)
    
    # Center knot
    draw.ellipse([cx - w//8, cy - h//4, cx + w//8, cy + h//4], fill=color)

def draw_avatar_silhouette(draw, cx, cy, r, color):
    """Draws clean, professional profile/avatar silhouette."""
    # Head circle
    draw.ellipse([cx - int(r*0.45), cy - int(r*0.65), cx + int(r*0.45), cy - int(r*0.15)], fill=color)
    # Neck
    draw.rectangle([cx - int(r*0.15), cy - int(r*0.18), cx + int(r*0.15), cy + int(r*0.1)], fill=color)
    # Shoulders
    draw.chord([cx - int(r*0.85), cy - int(r*0.05), cx + int(r*0.85), cy + int(r*1.15)], start=180, end=360, fill=color)

def draw_calendar_established(draw, cx, cy, w, color):
    """Draws a vintage ribbon or calendar badge."""
    h = int(w * 0.8)
    # Board
    draw.rectangle([cx - w//2, cy - h//2, cx + w//2, cy + h//2], outline=color, width=4)
    # Top rings
    draw.rectangle([cx - w//3 - 4, cy - h//2 - 8, cx - w//3 + 4, cy - h//2], fill=color)
    draw.rectangle([cx + w//3 - 4, cy - h//2 - 8, cx + w//3 + 4, cy - h//2], fill=color)
    
    # Drawn text block inside
    draw.rectangle([cx - w//2 + 10, cy - h//2 + 18, cx + w//2 - 10, cy - h//2 + 24], fill=color)
    draw.rectangle([cx - w//3, cy, cx + w//3, cy + 8], fill=color)
    draw_star(draw, cx, cy + h//4, w//8, color)


# Standard text renderer using PIL default font scaling
def draw_premium_text(draw, x_center, y, title, subtitle, palette, font_scale=1):
    """Draws elegant typography with drop shadows."""
    font = ImageFont.load_default()
    accent = palette["accent"]
    text_color = palette["text"]
    
    # Simple typography layouts using scaling spaces (since standard PIL default font is 6x10)
    # To simulate large size, we draw characters slightly bold or duplicated
    
    # Title Drop Shadow
    draw.text((x_center - len(title)*3 + 1, y + 1), title, fill=(0, 0, 0), font=font)
    draw.text((x_center - len(title)*3, y), title, fill=accent, font=font)
    
    # Subtitle
    draw.text((x_center - len(subtitle)*3 + 1, y + 25 + 1), subtitle, fill=(0, 0, 0), font=font)
    draw.text((x_center - len(subtitle)*3, y + 25), subtitle, fill=text_color, font=font)

# Main orchestrator function for the 17 unique about assets
def generate_all_about_assets():
    """Generates all 17 custom-drawn high-end local assets inside the images folder."""
    print("Initiating PawSpa high-end luxury about assets generator script...")
    os.makedirs("images", exist_ok=True)
    
    # 1. images/about_img_1.jpg (Groomed Happy Dog - Collage Main Portrait)
    print("Generating about_img_1.jpg...")
    w, h = SIZES["portrait"]
    img = Image.new("RGB", (w, h))
    draw = ImageDraw.Draw(img)
    p = PALETTES["slate_bronze"]
    draw_gradient_background(draw, w, h, p["bg_start"], p["bg_end"])
    draw_decorative_frames(draw, w, h, p["accent"])
    draw_paw_print(draw, w//2, h//2 - 80, 100, p["accent"])
    draw_star(draw, w//2 - 130, h//2 - 140, 24, p["accent"])
    draw_star(draw, w//2 + 130, h//2 - 140, 24, p["accent"])
    draw_star(draw, w//2, h//2 + 60, 18, p["accent"])
    draw_premium_text(draw, w//2, h - 220, "PRISTINE STYLING CARE", "Happy Groomed Dog Portrait • Cage-Free Calm", p)
    img.save("images/about_img_1.jpg", "JPEG", quality=90)
    
    # 2. images/about_img_2.jpg (Dog Bathing - Collage Landscape Overlay)
    print("Generating about_img_2.jpg...")
    w, h = SIZES["landscape"]
    img = Image.new("RGB", (w, h))
    draw = ImageDraw.Draw(img)
    p = PALETTES["sage_wellness"]
    draw_gradient_background(draw, w, h, p["bg_start"], p["bg_end"])
    draw_decorative_frames(draw, w, h, p["accent"])
    draw_bathtub(draw, w//2, h//2 - 20, 140, p["accent"])
    draw_premium_text(draw, w//2, h - 140, "WARM HYDRO-THERAPY BATH", "Dermal Botanical Cleanse • Hydrated Skin pH", p)
    img.save("images/about_img_2.jpg", "JPEG", quality=90)
    
    # 3. images/about_img_3.jpg (Special Treat - Collage Small Circle Accent)
    print("Generating about_img_3.jpg...")
    w, h = SIZES["square"]
    img = Image.new("RGB", (w, h))
    draw = ImageDraw.Draw(img)
    p = PALETTES["peach_terracotta"]
    draw_gradient_background(draw, w, h, p["bg_start"], p["bg_end"])
    draw_decorative_frames(draw, w, h, p["accent"])
    draw_bone(draw, w//2, h//2 - 40, 150, p["accent"])
    draw_star(draw, w//2 - 80, h//2 - 120, 15, p["accent"])
    draw_star(draw, w//2 + 80, h//2 - 120, 15, p["accent"])
    draw_premium_text(draw, w//2, h - 160, "WELLNESS TREAT BAR", "Signature Herbal Pet Biscuit Reward", p)
    img.save("images/about_img_3.jpg", "JPEG", quality=90)
    
    # 4. images/about_img_4.jpg (Emma Stone & James Carter - Founding Stylists Avatar)
    print("Generating about_img_4.jpg...")
    w, h = SIZES["square"]
    img = Image.new("RGB", (w, h))
    draw = ImageDraw.Draw(img)
    p = PALETTES["emerald_gold"]
    draw_gradient_background(draw, w, h, p["bg_start"], p["bg_end"])
    draw_decorative_frames(draw, w, h, p["accent"])
    draw_laurel_wreath(draw, w//2, h//2 - 60, 110, p["accent"])
    draw_paw_print(draw, w//2, h//2 - 60, 35, p["accent"])
    draw_premium_text(draw, w//2, h - 160, "FOUNDING STYLISTS", "Emma Stone & James Carter • Pet Advocates", p)
    img.save("images/about_img_4.jpg", "JPEG", quality=90)
    
    # 5. images/about_img_5.jpg (Brand Founded milestone - 2016 Timeline)
    print("Generating about_img_5.jpg...")
    w, h = SIZES["square"]
    img = Image.new("RGB", (w, h))
    draw = ImageDraw.Draw(img)
    p = PALETTES["indigo_lavender"]
    draw_gradient_background(draw, w, h, p["bg_start"], p["bg_end"])
    draw_decorative_frames(draw, w, h, p["accent"])
    draw_calendar_established(draw, w//2, h//2 - 50, 120, p["accent"])
    draw_premium_text(draw, w//2, h - 160, "ESTABLISHED 2016", "Timeline Milestone 01 • Brand Founded", p)
    img.save("images/about_img_5.jpg", "JPEG", quality=90)
    
    # 6. images/about_img_6.jpg (First Mobile Van milestone - 2018 Timeline)
    print("Generating about_img_6.jpg...")
    w, h = SIZES["square"]
    img = Image.new("RGB", (w, h))
    draw = ImageDraw.Draw(img)
    p = PALETTES["charcoal_gold"]
    draw_gradient_background(draw, w, h, p["bg_start"], p["bg_end"])
    draw_decorative_frames(draw, w, h, p["accent"])
    draw_van_silhouette(draw, w//2, h//2 - 40, 160, p["accent"])
    draw_premium_text(draw, w//2, h - 160, "FIRST ECO-VAN 2018", "Timeline Milestone 02 • Mercedes Sprinter", p)
    img.save("images/about_img_6.jpg", "JPEG", quality=90)
    
    # 7. images/about_img_7.jpg (1,000+ Happy Pets milestone - 2020 Timeline)
    print("Generating about_img_7.jpg...")
    w, h = SIZES["square"]
    img = Image.new("RGB", (w, h))
    draw = ImageDraw.Draw(img)
    p = PALETTES["rose_maroon"]
    draw_gradient_background(draw, w, h, p["bg_start"], p["bg_end"])
    draw_decorative_frames(draw, w, h, p["accent"])
    draw_heart(draw, w//2, h//2 - 50, 75, p["accent"])
    draw_premium_text(draw, w//2, h - 160, "1,000+ COZY PETS 2020", "Timeline Milestone 03 • 5-Star Reviews", p)
    img.save("images/about_img_7.jpg", "JPEG", quality=90)
    
    # 8. images/about_img_8.jpg (Luxury Expansion milestone - 2022 Timeline)
    print("Generating about_img_8.jpg...")
    w, h = SIZES["square"]
    img = Image.new("RGB", (w, h))
    draw = ImageDraw.Draw(img)
    p = PALETTES["rose_gold"]
    draw_gradient_background(draw, w, h, p["bg_start"], p["bg_end"])
    draw_decorative_frames(draw, w, h, p["accent"])
    draw_crown(draw, w//2, h//2 - 50, 130, p["accent"])
    draw_premium_text(draw, w//2, h - 160, "LUXURY SPA SERVICE 2022", "Timeline Milestone 04 • Heated Ozone Baths", p)
    img.save("images/about_img_8.jpg", "JPEG", quality=90)
    
    # 9. images/about_img_9.jpg (Club Launch milestone - 2026 Timeline)
    print("Generating about_img_9.jpg...")
    w, h = SIZES["square"]
    img = Image.new("RGB", (w, h))
    draw = ImageDraw.Draw(img)
    p = PALETTES["ocean_teal"]
    draw_gradient_background(draw, w, h, p["bg_start"], p["bg_end"])
    draw_decorative_frames(draw, w, h, p["accent"])
    draw_smartphone(draw, w//2, h//2 - 50, 80, p["accent"])
    draw_premium_text(draw, w//2, h - 160, "SMART CLUB LAUNCH 2026", "Timeline Milestone 05 • Priority Dispatch", p)
    img.save("images/about_img_9.jpg", "JPEG", quality=90)
    
    # 10. images/about_img_10.jpg (Emma Stone Portrait - Co-Founder Profile)
    print("Generating about_img_10.jpg...")
    w, h = SIZES["portrait"]
    img = Image.new("RGB", (w, h))
    draw = ImageDraw.Draw(img)
    p = PALETTES["slate_bronze"]
    draw_gradient_background(draw, w, h, p["bg_start"], p["bg_end"])
    draw_decorative_frames(draw, w, h, p["accent"])
    draw_laurel_wreath(draw, w//2, h//2 - 80, 130, p["accent"])
    draw_avatar_silhouette(draw, w//2, h//2 - 80, 100, p["accent"])
    draw_premium_text(draw, w//2, h - 220, "EMMA STONE PORTRAIT", "PawSpa Co-Founder & Master Canine Groomer", p)
    img.save("images/about_img_10.jpg", "JPEG", quality=90)
    
    # 11. images/about_img_11.jpg (Marcus Vance - Master Stylist Avatar)
    print("Generating about_img_11.jpg...")
    w, h = SIZES["square"]
    img = Image.new("RGB", (w, h))
    draw = ImageDraw.Draw(img)
    p = PALETTES["peach_terracotta"]
    draw_gradient_background(draw, w, h, p["bg_start"], p["bg_end"])
    draw_decorative_frames(draw, w, h, p["accent"])
    draw_avatar_silhouette(draw, w//2, h//2 - 50, 80, p["accent"])
    draw_scissors(draw, w//2 + 80, h//2 - 60, 30, p["accent"])
    draw_premium_text(draw, w//2, h - 160, "MARCUS VANCE", "Master Canine Stylist & Hygiene Lead", p)
    img.save("images/about_img_11.jpg", "JPEG", quality=90)
    
    # 12. images/about_img_12.jpg (Sophia Lin - Behavior Specialist Avatar)
    print("Generating about_img_12.jpg...")
    w, h = SIZES["square"]
    img = Image.new("RGB", (w, h))
    draw = ImageDraw.Draw(img)
    p = PALETTES["sage_wellness"]
    draw_gradient_background(draw, w, h, p["bg_start"], p["bg_end"])
    draw_decorative_frames(draw, w, h, p["accent"])
    draw_avatar_silhouette(draw, w//2, h//2 - 50, 80, p["accent"])
    draw_heart(draw, w//2 - 80, h//2 - 60, 24, p["accent"])
    draw_premium_text(draw, w//2, h - 160, "SOPHIA LIN", "Behavior Specialist & Gentle Styler", p)
    img.save("images/about_img_12.jpg", "JPEG", quality=90)
    
    # 13. images/about_img_13.jpg (Mercedes Sprinter Mobile Grooming Van Hotspots Base)
    print("Generating about_img_13.jpg...")
    w, h = SIZES["banner"]
    img = Image.new("RGB", (w, h))
    draw = ImageDraw.Draw(img)
    p = PALETTES["charcoal_gold"]
    draw_gradient_background(draw, w, h, p["bg_start"], p["bg_end"])
    draw_decorative_frames(draw, w, h, p["accent"])
    draw_van_silhouette(draw, w//2, h//2 - 40, 260, p["accent"])
    
    # Draw hotspots locations guidelines
    draw.ellipse([w//2 - 65, h//2 - 35, w//2 - 55, h//2 - 25], fill=(239, 68, 68)) # 1
    draw.ellipse([w//2 + 35, h//2 - 55, w//2 + 45, h//2 - 45], fill=(239, 68, 68)) # 2
    draw.ellipse([w//2, h//2 + 5, w//2 + 10, h//2 + 15], fill=(239, 68, 68)) # 3
    draw.ellipse([w//2 + 75, h//2 - 15, w//2 + 85, h//2 - 5], fill=(239, 68, 68)) # 4
    
    draw_premium_text(draw, w//2, h - 180, "PAWSPA MOBILE SUITE INTERIOR", "Hover or click hotspots on the van to view features", p)
    img.save("images/about_img_13.jpg", "JPEG", quality=90)
    
    # 14. images/about_img_14.jpg (Mini Reel 1 - Blow Dry Thumbnail)
    print("Generating about_img_14.jpg...")
    w, h = SIZES["thumbnail"]
    img = Image.new("RGB", (w, h))
    draw = ImageDraw.Draw(img)
    p = PALETTES["indigo_lavender"]
    draw_gradient_background(draw, w, h, p["bg_start"], p["bg_end"])
    # Minimalist border
    draw.rectangle([5, 5, w - 5, h - 5], outline=p["accent"], width=1)
    draw_star(draw, w//2, h//2 - 15, 20, p["accent"])
    draw_premium_text(draw, w//2, h - 50, "AIR-FLUFF DRY", "Safe Warm Air", p)
    img.save("images/about_img_14.jpg", "JPEG", quality=90)
    
    # 15. images/about_img_15.jpg (Mini Reel 2 - Paw Trim Thumbnail)
    print("Generating about_img_15.jpg...")
    w, h = SIZES["thumbnail"]
    img = Image.new("RGB", (w, h))
    draw = ImageDraw.Draw(img)
    p = PALETTES["peach_terracotta"]
    draw_gradient_background(draw, w, h, p["bg_start"], p["bg_end"])
    draw.rectangle([5, 5, w - 5, h - 5], outline=p["accent"], width=1)
    draw_scissors(draw, w//2, h//2 - 15, 18, p["accent"])
    draw_premium_text(draw, w//2, h - 50, "PAW POLISH", "Nail Care", p)
    img.save("images/about_img_15.jpg", "JPEG", quality=90)
    
    # 16. images/about_img_16.jpg (Mini Reel 3 - Lavender Bow Thumbnail)
    print("Generating about_img_16.jpg...")
    w, h = SIZES["thumbnail"]
    img = Image.new("RGB", (w, h))
    draw = ImageDraw.Draw(img)
    p = PALETTES["sage_wellness"]
    draw_gradient_background(draw, w, h, p["bg_start"], p["bg_end"])
    draw.rectangle([5, 5, w - 5, h - 5], outline=p["accent"], width=1)
    draw_bow_tie(draw, w//2, h//2 - 15, 36, p["accent"])
    draw_premium_text(draw, w//2, h - 50, "CUTE FINISH", "Lavender Bow", p)
    img.save("images/about_img_16.jpg", "JPEG", quality=90)
    
    # 17. images/about_img_17.jpg (Cozy Premium Background - CTA Background)
    print("Generating about_img_17.jpg...")
    w, h = SIZES["banner"]
    img = Image.new("RGB", (w, h))
    draw = ImageDraw.Draw(img)
    p = PALETTES["charcoal_gold"]
    draw_gradient_background(draw, w, h, p["bg_start"], p["bg_end"])
    
    # Draw ultra sophisticated background grid watermark
    for i in range(0, w, 60):
        draw.line([(i, 0), (i, h)], fill=(45, 45, 45), width=1)
    for j in range(0, h, 60):
        draw.line([(0, j), (w, j)], fill=(45, 45, 45), width=1)
        
    # Draw repeating diagonal small paw prints watermarks
    for i in range(100, w, 240):
        for j in range(100, h, 200):
            draw_paw_print(draw, i, j, 14, (35, 35, 35))
            draw_star(draw, i + 80, j + 80, 6, (35, 35, 35))
            
    draw_decorative_frames(draw, w, h, p["accent"])
    draw_premium_text(draw, w//2, h - 180, "PAWSPA PREMIUM COZY VAN", "100% Cage-Free Luxury Mobile Styling Fleet", p)
    img.save("images/about_img_17.jpg", "JPEG", quality=90)
    
    print("\nSuccessfully generated all 17 premium canine wellness assets offline!")

if __name__ == "__main__":
    generate_all_about_assets()
