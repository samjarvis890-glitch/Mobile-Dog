import re

def fix_styles(file_path):
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()
        
    # We only want to apply these fixes to the sections, 
    # not the nav or footer (which are already correct).
    start_marker = '<!-- SECTION 1 — VIDEO HERO'
    end_marker = '<!-- Global Slate-Green Footer -->'
    
    start_idx = content.find(start_marker)
    end_idx = content.find(end_marker)
    
    if start_idx == -1 or end_idx == -1:
        print("Markers not found")
        return
        
    sections = content[start_idx:end_idx]
    
    # 1. Colors to Tailwind Theme Variables
    replacements = [
        (r'bg-\[\#FEFAE0\]', 'bg-bg dark:bg-neutral-900'),
        (r'text-\[\#6B705C\]/(\d+)', r'text-dark/\1 dark:text-white/\1'),
        (r'text-\[\#6B705C\]', 'text-dark dark:text-white'),
        (r'bg-\[\#6B705C\]/(\d+)', r'bg-dark/\1 dark:bg-white/20'),
        (r'bg-\[\#6B705C\]', 'bg-dark dark:bg-white/10'),
        (r'text-\[\#D4A373\]', 'text-primary'),
        (r'bg-\[\#D4A373\]/(\d+)', r'bg-primary/\1'),
        (r'bg-\[\#D4A373\]', 'bg-primary'),
        (r'border-\[\#D4A373\]', 'border-primary'),
        (r'text-\[\#CCD5AE\]', 'text-accent'),
        (r'bg-\[\#CCD5AE\]/(\d+)', r'bg-accent/\1'),
        (r'bg-\[\#CCD5AE\]', 'bg-accent'),
        (r'text-\[\#FAEDCD\]', 'text-secondary'),
        (r'bg-\[\#FAEDCD\]/(\d+)', r'bg-secondary/\1 dark:bg-secondary/10'),
        (r'bg-\[\#FAEDCD\]', 'bg-secondary/40 dark:bg-secondary/10'),
        (r'border-\[\#FAEDCD\]', 'border-secondary dark:border-white/10'),
        
        # 2. Hardcoded white backgrounds and text in cards/sections
        (r'bg-white/80', 'bg-white/80 dark:bg-neutral-800/80'),
        (r'bg-white/60', 'bg-white/60 dark:bg-neutral-800/60'),
        (r'bg-white/30', 'bg-white/30 dark:bg-neutral-800/30'),
        (r'bg-white/20', 'bg-white/20 dark:bg-white/10'),
        (r'bg-white\b(?!\/)', 'bg-white dark:bg-neutral-800'),
        
        # 3. Text colors in cards that might need dark mode support
        # We need to make sure we don't ruin text-white inside the video hero
        # Actually video hero is fine because dark mode doesn't change video overlay
        
        # 4. Fonts
        (r'font-poppins', 'font-serif'),
        
        # 5. Fix card borders and glass styling
        (r'glass-premium', 'glass-card dark:glass-card'),
    ]
    
    for old, new in replacements:
        sections = re.sub(old, new, sections)
        
    # Re-assemble
    new_content = content[:start_idx] + sections + content[end_idx:]
    
    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(new_content)
        
    print("Successfully updated styles in home2.html")

if __name__ == '__main__':
    fix_styles('home2.html')
