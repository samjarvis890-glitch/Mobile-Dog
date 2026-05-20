import re
import os
import random
from PIL import Image, ImageDraw, ImageFont

# Define ALL target pages in the workspace
PAGES = [
    "about.html",
    "services.html",
    "packages.html",
    "gallery.html",
    "blog.html",
    "testimonials.html",
    "contact.html",
    "404.html",
    "booking.html",
    "dashboard-admin.html",
    "dashboard-user.html",
    "forgot-password.html",
    "login.html",
    "register.html"
]

# Curated harmonious color palettes for premium branding
PALETTES = [
    # Slate Blue & Warm Bronze (Signature Luxury)
    {"bg_start": (20, 24, 33), "bg_end": (38, 48, 64), "accent": (212, 163, 115), "text": (255, 255, 255)},
    # Olive Green & Cream (Sage Wellness)
    {"bg_start": (60, 64, 50), "bg_end": (90, 96, 75), "accent": (254, 250, 224), "text": (255, 255, 255)},
    # Soft Peach & Terra Cotta (Gentle Comfort)
    {"bg_start": (217, 119, 6), "bg_end": (251, 191, 36), "accent": (120, 53, 4), "text": (255, 255, 255)},
    # Deep Emerald & Gold (Pure Luxury)
    {"bg_start": (11, 37, 24), "bg_end": (20, 66, 43), "accent": (212, 163, 115), "text": (255, 255, 255)},
    # Lavender & Dark Violet (Aromatherapy relaxation)
    {"bg_start": (46, 16, 101), "bg_end": (76, 29, 149), "accent": (216, 180, 254), "text": (255, 255, 255)},
    # Rose Gold & Midnight Black
    {"bg_start": (18, 18, 18), "bg_end": (45, 45, 45), "accent": (244, 162, 97), "text": (255, 255, 255)},
    # Ocean Blue & Turquoise
    {"bg_start": (8, 47, 73), "bg_end": (14, 116, 144), "accent": (165, 243, 252), "text": (255, 255, 255)}
]

def get_gradient_color(y, height, start, end):
    """Linearly interpolates colors between start and end along the y axis."""
    r = int(start[0] + (end[0] - start[0]) * (y / height))
    g = int(start[1] + (end[1] - start[1]) * (y / height))
    b = int(start[2] + (end[2] - start[2]) * (y / height))
    return (r, g, b)

def draw_gradient_background(draw, width, height, start_color, end_color):
    """Draws a vertical gradient background."""
    for y in range(height):
        color = get_gradient_color(y, height, start_color, end_color)
        draw.line([(0, y), (width, y)], fill=color)

def draw_paw_print(draw, cx, cy, r, color):
    """Draws a beautiful stylized paw print on the canvas."""
    # Main pad (oval/bean shape)
    pad_w = int(r * 1.3)
    pad_h = int(r * 1.1)
    draw.ellipse([cx - pad_w//2, cy - pad_h//3, cx + pad_w//2, cy + pad_h//1.5], fill=color)
    
    # 4 toes (smaller circles)
    toe_r = int(r * 0.4)
    draw.ellipse([cx - int(r*0.8) - toe_r, cy - int(r*0.4) - toe_r, cx - int(r*0.8) + toe_r, cy - int(r*0.4) + toe_r], fill=color)
    draw.ellipse([cx - int(r*0.35) - toe_r, cy - int(r*0.85) - toe_r, cx - int(r*0.35) + toe_r, cy - int(r*0.85) + toe_r], fill=color)
    draw.ellipse([cx + int(r*0.35) - toe_r, cy - int(r*0.85) - toe_r, cx + int(r*0.35) + toe_r, cy - int(r*0.85) + toe_r], fill=color)
    draw.ellipse([cx + int(r*0.8) - toe_r, cy - int(r*0.4) - toe_r, cx + int(r*0.8) + toe_r, cy - int(r*0.4) + toe_r], fill=color)

def create_graphic_image(filename, pagename, index, width=800, height=600):
    """Generates a highly-curated offline graphic image using PIL."""
    # Create blank image
    img = Image.new("RGB", (width, height), color=(30, 30, 30))
    draw = ImageDraw.Draw(img)
    
    # Pick a unique palette based on filename hash to ensure stable but diverse assignments
    palette_idx = hash(filename) % len(PALETTES)
    p = PALETTES[palette_idx]
    
    # Draw stunning background gradient
    draw_gradient_background(draw, width, height, p["bg_start"], p["bg_end"])
    
    # Draw premium decorative abstract grid or circles
    for r in range(min(width, height) // 8, min(width, height) // 2, 40):
        draw.arc([width//2 - r, height//2 - r, width//2 + r, height//2 + r], start=0, end=360, fill=(*p["accent"], 40), width=1)
        
    # Draw elegant concentric accent frames
    draw.rectangle([15, 15, width - 15, height - 15], outline=(*p["accent"], 60), width=2)
    draw.rectangle([25, 25, width - 25, height - 25], outline=(*p["accent"], 30), width=1)
    
    # Draw a stylized icon center-piece
    draw_paw_print(draw, width//2, height//2 - 20, min(width, height)//10, p["accent"])
    
    # Add high-end typography
    font = ImageFont.load_default()
    
    # Let's write customized, rich text labels
    title_text = f"PAWSPA MOBILE SPA"
    subtitle_text = f"{pagename.upper()} SPECIALISTS • ASSET #{index}"
    badge_text = f"★ CAGE-FREE LUXURY ★"
    
    # Render text with elegant dropshadows
    draw.text((width//2 - 50, height - 120), title_text, fill=(0, 0, 0), font=font)
    draw.text((width//2 - 51, height - 121), title_text, fill=p["accent"], font=font)
    
    draw.text((width//2 - 70, height - 90), subtitle_text, fill=(255, 255, 255), font=font)
    draw.text((width//2 - 60, 45), badge_text, fill=p["accent"], font=font)
    
    # Create parent folder if not exist
    os.makedirs(os.path.dirname(filename), exist_ok=True)
    
    # Save image
    img.save(filename, "JPEG", quality=90)
    print(f"Generated luxury asset: {filename} ({width}x{height})")

def process_pages():
    """Scans all target HTML pages, replaces Unsplash links, and triggers graphic generation."""
    print("Starting PawSpa dynamic offline assets processing for all workspace pages...")
    
    unsplash_pattern = re.compile(
        r'https://images\.unsplash\.com/[a-zA-Z0-9\-_?=&\.;/%]+'
    )
    
    total_replacements = 0
    
    for page in PAGES:
        if not os.path.exists(page):
            print(f"Warning: {page} not found. Skipping.")
            continue
            
        print(f"\nProcessing {page}...")
        with open(page, "r", encoding="utf-8") as f:
            content = f.read()
            
        # Find all Unsplash links
        links = unsplash_pattern.findall(content)
        if not links:
            print(f"No Unsplash references found in {page}.")
            continue
            
        unique_links = list(dict.fromkeys(links))  # Preserve order, remove duplicates
        print(f"Found {len(unique_links)} unique Unsplash links in {page}.")
        
        # Replace each unique link with a semantic local image path
        for idx, link in enumerate(unique_links, 1):
            local_filename = f"images/{page.replace('.html', '')}_img_{idx}.jpg"
            content = content.replace(link, local_filename)
            
            # Determine appropriate size based on standard usages
            width, height = 800, 600
            # Adjust sizes dynamically based on URL hints or semantic indexing
            if "w=150" in link or "w=120" in link or "w=100" in link or "w=80" in link or "w=60" in link:
                width, height = 200, 200  # Avatar/Thumbnail
            elif "w=300" in link or "w=400" in link or "w=600" in link:
                width, height = 400, 300  # Standard card
            elif "w=1920" in link or "w=1600" in link or "w=1200" in link:
                width, height = 1200, 800  # Hero/Banner
                
            # Generate the premium customized graphic file
            create_graphic_image(local_filename, page.replace('.html', ''), idx, width, height)
            total_replacements += 1
            
        # Write modified content back to the HTML page
        with open(page, "w", encoding="utf-8") as f:
            f.write(content)
            
        print(f"Successfully updated {page} with local offline links!")

    print(f"\nCompleted! Generated and linked {total_replacements} unique luxury offline graphic assets successfully.")

if __name__ == "__main__":
    process_pages()
