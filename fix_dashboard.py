import re

with open("dashboard-user.html", "r", encoding="utf-8") as f:
    content = f.read()

# Fix the section class
old_sec = '<section id="panel-care" class="dashboard-panel hidden py-24 bg-gradient-to-br from-neutral-900 via-neutral-950 to-neutral-900 font-sans text-white border-t border-white/5 relative overflow-hidden">'
new_sec = '<section id="panel-care" class="dashboard-panel hidden py-24 bg-[#FEFAE0] dark:bg-neutral-950 font-sans text-dark dark:text-white border-t border-secondary/20 dark:border-white/5 relative overflow-hidden">'
content = content.replace(old_sec, new_sec)

# Fix the span with 'Recommended Luxury Care'
old_span = '<span class="text-primary font-bold text-xs uppercase tracking-widest bg-white/10 px-3.5 py-1.5 rounded-full">Recommended Luxury Care</span>'
new_span = '<span class="text-primary font-bold text-xs uppercase tracking-widest bg-secondary/50 dark:bg-white/10 px-3.5 py-1.5 rounded-full text-dark dark:text-white">Recommended Luxury Care</span>'
content = content.replace(old_span, new_span)

# Fix the <p> color
old_p = '<p class="text-xs text-slate-400 leading-relaxed font-semibold">Our behaviorist and styling systems recommend these seasonal upgrades based on Teddy\'s dry coat history and weight metrics.</p>'
new_p = '<p class="text-xs text-dark/60 dark:text-white/60 leading-relaxed font-semibold">Our behaviorist and styling systems recommend these seasonal upgrades based on Teddy\'s dry coat history and weight metrics.</p>'
content = content.replace(old_p, new_p)

# Update cards inside panel-care
def repl_cards(match):
    card = match.group(0)
    card = card.replace('bg-neutral-900/80', 'bg-white/80 dark:bg-neutral-900/80')
    card = card.replace('border border-white/5', 'border border-secondary/50 dark:border-white/5')
    card = card.replace('text-white', 'text-dark dark:text-white')
    card = card.replace('text-slate-400', 'text-dark/60 dark:text-white/60')
    return card

content = re.sub(
    r'<div class="bg-neutral-900/80 backdrop-blur-md rounded-\[2\.5rem\].*?</button>\s*</div>\s*</div>\s*</div>',
    repl_cards,
    content,
    flags=re.DOTALL
)

with open("dashboard-user.html", "w", encoding="utf-8") as f:
    f.write(content)
