import os
from PIL import Image, ImageDraw, ImageFont

def create_gallery_assets():
    print("Initiating PawSpa high-end luxury gallery assets generator script...")
    
    # Ensure images directory exists
    os.makedirs("images", exist_ok=True)
    
    # Palettes
    PALETTES = {
        "luxury_gold": {"bg": (18, 19, 15), "primary": (212, 163, 115), "secondary": (250, 237, 205), "accent": (204, 213, 174), "text": (255, 255, 255)},
        "sage_wellness": {"bg": (244, 246, 240), "primary": (135, 152, 106), "secondary": (204, 213, 174), "accent": (212, 163, 115), "text": (78, 82, 68)},
        "terracotta": {"bg": (253, 248, 242), "primary": (221, 127, 102), "secondary": (243, 202, 185), "accent": (212, 163, 115), "text": (90, 60, 50)},
        "lilac_violet": {"bg": (20, 16, 25), "primary": (168, 133, 212), "secondary": (220, 200, 245), "accent": (212, 163, 115), "text": (255, 255, 255)},
        "forest_gold": {"bg": (15, 24, 18), "primary": (76, 133, 90), "secondary": (212, 163, 115), "accent": (250, 237, 205), "text": (255, 255, 255)},
        "rose_maroon": {"bg": (45, 15, 25), "primary": (196, 95, 118), "secondary": (245, 200, 210), "accent": (212, 163, 115), "text": (255, 255, 255)},
        "ocean_teal": {"bg": (240, 248, 245), "primary": (56, 143, 140), "secondary": (168, 218, 210), "accent": (212, 163, 115), "text": (40, 70, 68)},
        "dark_charcoal": {"bg": (20, 20, 20), "primary": (212, 163, 115), "secondary": (250, 237, 205), "accent": (100, 100, 100), "text": (255, 255, 255)},
        "earthy_brown": {"bg": (35, 28, 22), "primary": (140, 100, 75), "secondary": (212, 163, 115), "accent": (90, 70, 55), "text": (240, 230, 220)}
    }
    
    # 24 Image Asset Definitions
    ASSETS = [
        {
            "name": "gallery_img_1.jpg",
            "width": 1200, "height": 800,
            "palette": "luxury_gold",
            "title": "PawSpa Portfolio Wall",
            "desc": "Cinematic Visual Pet Artistry",
            "type": "hero_cover"
        },
        {
            "name": "gallery_img_2.jpg",
            "width": 800, "height": 600,
            "palette": "luxury_gold",
            "title": "Teddy's Transformation",
            "desc": "Golden Retriever Mix - Fresh Hydrobath Finish",
            "type": "retriever"
        },
        {
            "name": "gallery_img_3.jpg",
            "width": 800, "height": 600,
            "palette": "sage_wellness",
            "title": "Bella's Active Wash",
            "desc": "Labradoodle - Vanilla Lavender Soak",
            "type": "doodle"
        },
        {
            "name": "gallery_img_4.jpg",
            "width": 800, "height": 600,
            "palette": "lilac_violet",
            "title": "Coco's Perfect Trim",
            "desc": "Poodle Mix - Scissor Styling Complete",
            "type": "poodle"
        },
        {
            "name": "gallery_img_5.jpg",
            "width": 800, "height": 600,
            "palette": "forest_gold",
            "title": "Milo's Scissor Styling",
            "desc": "Golden Retriever - Paw & Tail Detail Cut",
            "type": "scissor"
        },
        {
            "name": "gallery_img_6.jpg",
            "width": 800, "height": 600,
            "palette": "terracotta",
            "title": "Rocky's Spa Pampering",
            "desc": "Shih Tzu - Gentle Lavender Hydrobath",
            "type": "shih_tzu"
        },
        {
            "name": "gallery_img_7.jpg",
            "width": 800, "height": 600,
            "palette": "luxury_gold",
            "title": "Bailey's Gentle Deshed",
            "desc": "Cocker Spaniel - Airflow Blowout Complete",
            "type": "spaniel"
        },
        {
            "name": "gallery_img_8.jpg",
            "width": 800, "height": 600,
            "palette": "forest_gold",
            "title": "Luxury After Finish",
            "desc": "Perfect Sculpted Shine & Premium Bow",
            "type": "after_doodle"
        },
        {
            "name": "gallery_img_9.jpg",
            "width": 800, "height": 600,
            "palette": "earthy_brown",
            "title": "Intake Before State",
            "desc": "Overgrown Shaggy Coat & Play Mud Tangles",
            "type": "before_doodle"
        },
        {
            "name": "gallery_img_10.jpg",
            "width": 800, "height": 1000,
            "palette": "rose_maroon",
            "title": "West Hollywood Client Diaries",
            "desc": "Featured Neighborhood Story - Coco the Poodle",
            "type": "story_large"
        },
        {
            "name": "gallery_img_11.jpg",
            "width": 240, "height": 240,
            "palette": "luxury_gold",
            "title": "Teddy Mix",
            "desc": "Diaries Avatar 1",
            "type": "avatar"
        },
        {
            "name": "gallery_img_12.jpg",
            "width": 240, "height": 240,
            "palette": "lilac_violet",
            "title": "Coco Poodle",
            "desc": "Diaries Avatar 2",
            "type": "avatar"
        },
        {
            "name": "gallery_img_13.jpg",
            "width": 240, "height": 240,
            "palette": "sage_wellness",
            "title": "Bella Doodle",
            "desc": "Diaries Avatar 3",
            "type": "avatar"
        },
        {
            "name": "gallery_img_14.jpg",
            "width": 1200, "height": 800,
            "palette": "dark_charcoal",
            "title": "Mercedes Sprinter Spa Rig Blueprint",
            "desc": "Hotspots: 1. Solar Grid  2. Water Tanks  3. Acrylic Lounge",
            "type": "blueprint"
        },
        {
            "name": "gallery_img_15.jpg",
            "width": 1200, "height": 800,
            "palette": "dark_charcoal",
            "title": "Join the Community",
            "desc": "Driveway Transformations Mosaic Feed",
            "type": "mosaic_bg"
        },
        {
            "name": "gallery_img_16.jpg",
            "width": 600, "height": 600,
            "palette": "rose_maroon",
            "title": "@teddy_spaday",
            "desc": "1.2k Likes - Instagram Feed",
            "type": "social"
        },
        {
            "name": "gallery_img_17.jpg",
            "width": 600, "height": 600,
            "palette": "ocean_teal",
            "title": "@bellalovesbaths",
            "desc": "940 Likes - TikTok Reel",
            "type": "social"
        },
        {
            "name": "gallery_img_18.jpg",
            "width": 600, "height": 600,
            "palette": "lilac_violet",
            "title": "@cocosfreshcut",
            "desc": "2.4k Likes - Instagram",
            "type": "social"
        },
        {
            "name": "gallery_img_19.jpg",
            "width": 600, "height": 600,
            "palette": "terracotta",
            "title": "@lolas_pawwax",
            "desc": "1.8k Likes - Instagram",
            "type": "social"
        },
        {
            "name": "gallery_img_20.jpg",
            "width": 800, "height": 600,
            "palette": "sage_wellness",
            "title": "Bella's Portfolio Detail",
            "desc": "Premium Finished Labradoodle Spa Look",
            "type": "lightbox_detail"
        },
        {
            "name": "gallery_img_21.jpg",
            "width": 800, "height": 600,
            "palette": "lilac_violet",
            "title": "Coco's Portfolio Detail",
            "desc": "Perfect Poodle Mix Styling & Lavender Bow",
            "type": "lightbox_detail"
        },
        {
            "name": "gallery_img_22.jpg",
            "width": 800, "height": 600,
            "palette": "forest_gold",
            "title": "Milo's Portfolio Detail",
            "desc": "Elegant Scissor Styling & Paw Hydration",
            "type": "lightbox_detail"
        },
        {
            "name": "gallery_img_23.jpg",
            "width": 800, "height": 600,
            "palette": "terracotta",
            "title": "Rocky's Portfolio Detail",
            "desc": "Comfortable Shih Tzu Grooming Finish",
            "type": "lightbox_detail"
        },
        {
            "name": "gallery_img_24.jpg",
            "width": 800, "height": 600,
            "palette": "luxury_gold",
            "title": "Bailey's Portfolio Detail",
            "desc": "Shining Deshedded Cocker Spaniel Look",
            "type": "lightbox_detail"
        }
    ]
    
    # Base drawing functions for vectors/shapes
    def draw_star(draw, cx, cy, r, color):
        points = []
        for i in range(10):
            import math
            x = cx + r * math.cos(i * math.pi / 5 - math.pi / 2) if i % 2 == 0 else cx + (r / 2.5) * math.cos(i * math.pi / 5 - math.pi / 2)
            y = cy + r * math.sin(i * math.pi / 5 - math.pi / 2) if i % 2 == 0 else cy + (r / 2.5) * math.sin(i * math.pi / 5 - math.pi / 2)
            points.append((x, y))
        draw.polygon(points, fill=color)

    def draw_paw(draw, cx, cy, size, color):
        pad_w = size
        pad_h = int(size * 0.8)
        draw.ellipse([cx - pad_w//2, cy - pad_h//3, cx + pad_w//2, cy + pad_h//2 + 5], fill=color)
        toe_size = int(size * 0.3)
        toe_positions = [
            (cx - int(size * 0.45), cy - int(size * 0.25)),
            (cx - int(size * 0.18), cy - int(size * 0.45)),
            (cx + int(size * 0.18), cy - int(size * 0.45)),
            (cx + int(size * 0.45), cy - int(size * 0.25))
        ]
        for tx, ty in toe_positions:
            draw.ellipse([tx - toe_size//2, ty - toe_size//2, tx + toe_size//2, ty + toe_size//2], fill=color)

    def draw_sprinter_van(draw, cx, cy, w, h, color):
        draw.rounded_rectangle([cx - w//2, cy - h//3, cx + w//2, cy + h//2], radius=15, fill=color)
        draw.polygon([
            (cx - w//2 - 20, cy + h//2),
            (cx - w//2 - 5, cy - h//15),
            (cx - w//2 + 35, cy - h//3),
            (cx - w//2, cy + h//2)
        ], fill=color)
        wheel_r = int(h * 0.18)
        draw.ellipse([cx - int(w*0.28) - wheel_r, cy + h//2 - wheel_r, cx - int(w*0.28) + wheel_r, cy + h//2 + wheel_r], fill=(30, 30, 30))
        draw.ellipse([cx + int(w*0.28) - wheel_r, cy + h//2 - wheel_r, cx + int(w*0.28) + wheel_r, cy + h//2 + wheel_r], fill=(30, 30, 30))

    def draw_bathtub(draw, cx, cy, w, h, color, fill_color):
        draw.arc([cx - w//2, cy - h//2, cx + w//2, cy + h//2], start=0, end=180, fill=color, width=8)
        draw.line([cx - w//2 - 10, cy, cx + w//2 + 10, cy], fill=color, width=8)
        bubble_color = (255, 255, 255) if fill_color == (255, 255, 255) else fill_color
        draw.ellipse([cx - 20, cy - 25, cx, cy - 5], fill=bubble_color, outline=color, width=2)
        draw.ellipse([cx + 10, cy - 30, cx + 35, cy - 5], fill=bubble_color, outline=color, width=2)
        draw.ellipse([cx - 40, cy - 15, cx - 25, cy], fill=bubble_color, outline=color, width=2)

    def draw_shears(draw, cx, cy, size, color):
        draw.ellipse([cx - size//2, cy + size//3, cx - size//4, cy + size//2 + 10], outline=color, width=4)
        draw.ellipse([cx + size//4, cy + size//3, cx + size//2, cy + size//2 + 10], outline=color, width=4)
        draw.line([cx - size//3, cy + size//3, cx + size//3, cy - size//2], fill=color, width=6)
        draw.line([cx + size//3, cy + size//3, cx - size//3, cy - size//2], fill=color, width=6)

    def draw_ribbon(draw, cx, cy, size, color):
        draw.polygon([(cx, cy), (cx - size, cy - size//2), (cx - size, cy + size//2)], fill=color)
        draw.polygon([(cx, cy), (cx + size, cy - size//2), (cx + size, cy + size//2)], fill=color)
        draw.ellipse([cx - size//3, cy - size//3, cx + size//3, cy + size//3], fill=(212, 163, 115))

    def draw_crest(draw, cx, cy, size, color, accent):
        draw.ellipse([cx - size, cy - size, cx + size, cy + size], outline=accent, width=3)
        draw.ellipse([cx - size + 10, cy - size + 10, cx + size - 10, cy + size - 10], outline=accent, width=1)
        draw.polygon([
            (cx, cy - int(size * 0.7)),
            (cx + int(size * 0.6), cy - int(size * 0.4)),
            (cx + int(size * 0.5), cy + int(size * 0.4)),
            (cx, cy + int(size * 0.8)),
            (cx - int(size * 0.5), cy + int(size * 0.4)),
            (cx - int(size * 0.6), cy - int(size * 0.4))
        ], outline=color, width=3)

    def draw_dog_head(draw, cx, cy, size, breed_type, color):
        if breed_type in ["retriever", "scissor", "spaniel"]:
            draw.ellipse([cx - size//2, cy - size//2, cx + size//2, cy + size//4], fill=color)
            draw.rounded_rectangle([cx + size//6, cy - size//4, cx + size//2 + 5, cy + size//2 + 10], radius=15, fill=color)
            draw.rounded_rectangle([cx - size//2 - 20, cy - size//10, cx, cy + size//4], radius=8, fill=color)
            draw.ellipse([cx - size//2 - 25, cy - size//10, cx - size//2 - 10, cy + size//15], fill=(30, 30, 30))
        elif breed_type in ["doodle", "poodle", "lightbox_detail", "after_doodle", "before_doodle"]:
            for ox, oy in [(-15, -15), (15, -15), (-25, 10), (25, 10), (0, -25)]:
                draw.ellipse([cx + ox - size//3, cy + oy - size//3, cx + ox + size//3, cy + oy + size//3], fill=color)
            draw.ellipse([cx - size//2.5, cy - size//2.5, cx + size//2.5, cy + size//3], fill=color)
            draw.ellipse([cx + size//4, cy - size//10, cx + size//2 + 12, cy + size//2 + 15], fill=color)
            draw.rounded_rectangle([cx - size//2 - 10, cy, cx + 5, cy + size//3], radius=12, fill=color)
            draw.ellipse([cx - size//2 - 15, cy, cx - size//2 - 2, cy + size//10], fill=(20, 20, 20))
        else:
            draw.ellipse([cx - size//2, cy - size//2, cx + size//2, cy + size//2], fill=color)
            draw.ellipse([cx - size//2 - 5, cy - size//2 - 10, cx - size//4, cy - size//4], fill=color)
            draw.ellipse([cx + size//4, cy - size//2 - 10, cx + size//2 + 5, cy - size//4], fill=color)
            draw.ellipse([cx - size//5, cy + size//15, cx + size//5, cy + size//3], fill=(240, 240, 240) if color != (240, 240, 240) else (212, 163, 115))
            draw.ellipse([cx - 8, cy + size//12, cx + 8, cy + size//6], fill=(30, 30, 30))

    # Iterate through definitions and generate
    for item in ASSETS:
        fname = item["name"]
        tpath = os.path.join("images", fname)
        
        # SUPERSAMPLING: Draw at 2x and downscale for flawless crisp anti-aliasing
        dw = item["width"] * 2
        dh = item["height"] * 2
        
        pal = PALETTES[item["palette"]]
        bg = pal["bg"]
        primary = pal["primary"]
        secondary = pal["secondary"]
        accent = pal["accent"]
        text_color = pal["text"]
        
        # Create image
        img = Image.new("RGB", (dw, dh), bg)
        draw = ImageDraw.Draw(img)
        
        # 1. Background Watermarks & Concentric Borders
        draw.rectangle([20, 20, dw - 20, dh - 20], outline=accent, width=4)
        draw.rectangle([32, 32, dw - 32, dh - 32], outline=primary, width=2)
        
        bracket_l = int(dw * 0.05)
        for cx, cy, dx, dy in [(32, 32, 1, 1), (dw - 32, 32, -1, 1), (32, dh - 32, 1, -1), (dw - 32, dh - 32, -1, -1)]:
            draw.line([cx, cy, cx + dx * bracket_l, cy], fill=primary, width=8)
            draw.line([cx, cy, cx, cy + dy * bracket_l], fill=primary, width=8)

        # Watermarks
        for gx in range(120, dw, 240):
            for gy in range(120, dh, 240):
                draw_paw(draw, gx, gy, 18, (primary[0], primary[1], primary[2]))
                
        # 2. Main Illustration Layer based on Type
        itype = item["type"]
        cx = dw // 2
        cy = dh // 2
        
        if itype == "hero_cover":
            draw_crest(draw, cx, cy - 40, int(dh * 0.24), primary, accent)
            draw_paw(draw, cx, cy - 40, int(dh * 0.18), secondary)
            draw_star(draw, cx - 180, cy - 140, 25, secondary)
            draw_star(draw, cx + 180, cy - 140, 25, secondary)
            draw_star(draw, cx + 220, cy + 60, 35, primary)
            
        elif itype in ["retriever", "scissor", "spaniel"]:
            draw_crest(draw, cx, cy - 50, int(dh * 0.28), secondary, accent)
            draw_dog_head(draw, cx, cy - 50, int(dh * 0.22), itype, primary)
            draw_star(draw, cx - 140, cy - 180, 20, secondary)
            draw_star(draw, cx + 140, cy - 180, 20, secondary)
            if itype == "scissor":
                draw_shears(draw, cx, cy + 40, int(dh * 0.15), secondary)
                
        elif itype in ["doodle", "poodle", "shih_tzu"]:
            draw_bathtub(draw, cx, cy - 40, int(dw * 0.4), int(dh * 0.25), secondary, bg)
            draw_dog_head(draw, cx, cy - 50, int(dh * 0.2), itype, primary)
            draw_star(draw, cx - 160, cy - 150, 18, primary)
            draw_star(draw, cx + 160, cy - 150, 18, primary)
            
        elif itype == "after_doodle":
            draw_crest(draw, cx, cy - 50, int(dh * 0.28), secondary, accent)
            draw_dog_head(draw, cx, cy - 50, int(dh * 0.22), "doodle", primary)
            draw.polygon([
                (cx - 35, cy - 145), (cx - 50, cy - 175), (cx - 15, cy - 160),
                (cx, cy - 185), (cx + 15, cy - 160), (cx + 50, cy - 175), (cx + 35, cy - 145)
            ], fill=secondary, outline=accent, width=2)
            draw_ribbon(draw, cx, cy + 45, int(dh * 0.12), secondary)
            
        elif itype == "before_doodle":
            draw_crest(draw, cx, cy - 50, int(dh * 0.28), primary, accent)
            draw_dog_head(draw, cx, cy - 50, int(dh * 0.22), "before_doodle", secondary)
            draw.ellipse([cx - 80, cy - 30, cx - 55, cy - 10], fill=(80, 50, 30))
            draw.ellipse([cx + 60, cy + 10, cx + 80, cy + 25], fill=(80, 50, 30))
            draw.ellipse([cx - 10, cy + 30, cx + 15, cy + 50], fill=(80, 50, 30))
            
        elif itype == "story_large":
            draw_crest(draw, cx, cy - 80, int(dh * 0.24), secondary, accent)
            draw_dog_head(draw, cx, cy - 80, int(dh * 0.18), "poodle", primary)
            draw_star(draw, cx - 180, cy - 200, 24, secondary)
            draw_star(draw, cx + 180, cy - 200, 24, secondary)
            draw_paw(draw, cx, cy + 110, 80, primary)
            
        elif itype == "avatar":
            draw.ellipse([cx - int(dw * 0.35), cy - int(dh * 0.35), cx + int(dw * 0.35), cy + int(dh * 0.35)], fill=accent)
            draw_dog_head(draw, cx, cy, int(dw * 0.45), "doodle", primary)
            
        elif itype == "blueprint":
            draw_sprinter_van(draw, cx, cy - 60, int(dw * 0.65), int(dh * 0.32), primary)
            draw.ellipse([cx - int(dw*0.16) - 20, cy - int(dh*0.2) - 20, cx - int(dw*0.16) + 20, cy - int(dh*0.2) + 20], fill=secondary, outline=accent, width=4)
            draw.ellipse([cx - int(dw*0.03) - 20, cy + int(dh*0.04) - 20, cx - int(dw*0.03) + 20, cy + int(dh*0.04) + 20], fill=secondary, outline=accent, width=4)
            draw.ellipse([cx + int(dw*0.18) - 20, cy - int(dh*0.04) - 20, cx + int(dw*0.18) + 20, cy - int(dh*0.04) + 20], fill=secondary, outline=accent, width=4)
            
        elif itype == "mosaic_bg":
            draw_crest(draw, cx, cy - 40, int(dh * 0.22), primary, accent)
            draw_paw(draw, cx, cy - 40, int(dh * 0.16), secondary)
            draw.ellipse([cx - 240, cy - 140, cx - 160, cy - 60], outline=accent, width=4)
            draw.ellipse([cx + 160, cy - 140, cx + 240, cy - 60], outline=accent, width=4)
            draw_star(draw, cx, cy + 90, 25, secondary)
            
        elif itype == "social":
            draw_crest(draw, cx, cy - 40, int(dh * 0.26), primary, secondary)
            draw_paw(draw, cx, cy - 40, int(dh * 0.18), text_color)
            draw_star(draw, cx - 120, cy - 150, 18, accent)
            draw_star(draw, cx + 120, cy - 150, 18, accent)
            
        elif itype == "lightbox_detail":
            draw_crest(draw, cx, cy - 50, int(dh * 0.28), secondary, accent)
            draw_dog_head(draw, cx, cy - 50, int(dh * 0.22), "doodle", primary)
            draw_star(draw, cx - 150, cy - 180, 22, secondary)
            draw_star(draw, cx + 150, cy - 180, 22, secondary)
            draw_ribbon(draw, cx, cy + 40, int(dh * 0.12), secondary)
            
        # 3. Typography Layer
        text_y_start = dh - int(dh * 0.24)
        draw.rounded_rectangle([cx - int(dw*0.42), text_y_start, cx + int(dw*0.42), dh - 48], radius=15, fill=(15, 15, 15) if bg != (15, 15, 15) else primary)
        
        try:
            font_title = ImageFont.truetype("arial.ttf", int(dh * 0.045))
            font_desc = ImageFont.truetype("arial.ttf", int(dh * 0.026))
            
            draw.text((cx - 1, text_y_start + 18), item["title"], fill=(0, 0, 0), font=font_title, anchor="ma")
            draw.text((cx, text_y_start + 16), item["title"], fill=secondary if bg != secondary else text_color, font=font_title, anchor="ma")
            draw.text((cx, text_y_start + 65), item["desc"], fill=text_color if bg != text_color else (255, 255, 255), font=font_desc, anchor="ma")
        except IOError:
            draw.rectangle([cx - 180, text_y_start + 20, cx + 180, text_y_start + 45], fill=secondary)
            draw.rectangle([cx - 240, text_y_start + 60, cx + 240, text_y_start + 75], fill=accent)
            
        # Downscale
        res_img = img.resize((item["width"], item["height"]), Image.Resampling.LANCZOS)
        res_img.save(tpath, "JPEG", quality=92)
        print(f"Generated {fname}...")
        
    print("\nSuccessfully generated all 24 premium visual portfolio assets offline!")

if __name__ == "__main__":
    create_gallery_assets()
