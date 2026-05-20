import os
import glob
import re
import sys

html_files = glob.glob('*.html')

drawer_html = """
        <!-- Mobile & Tablet Off-Canvas Drawer Menu (contains all 15 menus) -->
        <div id="mobileMenuDrawer" class="fixed inset-y-0 right-0 w-80 bg-white dark:bg-neutral-900 shadow-2xl z-50 transform translate-x-full transition-transform duration-300 ease-in-out border-l border-secondary dark:border-white/10 flex flex-col">
            <div class="h-20 px-6 border-b border-secondary dark:border-white/10 flex justify-between items-center bg-bg/50 dark:bg-neutral-800">
                <a href="index.html" class="flex items-center gap-2 group">
                    <div class="bg-primary text-white w-10 h-10 rounded-xl flex items-center justify-center shadow-lg group-hover:bg-dark transition-all duration-300">
                        <i class="fa-solid fa-paw text-sm"></i>
                        <i class="fa-solid fa-van-shuttle text-[10px] -ml-1 mt-2"></i>
                    </div>
                    <span class="font-serif font-bold text-lg text-dark dark:text-white">PawSpa</span>
                </a>
                <button id="closeMenuBtn" class="text-dark dark:text-white hover:text-primary text-2xl transition"><i class="fa-solid fa-xmark"></i></button>
            </div>
            <div class="flex-grow py-6 px-6 overflow-y-auto space-y-4">
                <div>
                    <p class="text-xs font-bold text-dark/40 dark:text-white/40 uppercase tracking-widest mb-2">Home Options</p>
                    <div class="pl-2 space-y-1.5 border-l border-secondary dark:border-white/10 mb-4">
                        <a href="index.html" class="flex items-center text-sm font-semibold text-dark dark:text-white hover:text-primary py-1"><i class="fa-solid fa-house w-5 text-center mr-2 text-primary/70"></i> Home 1 (Classic)</a>
                        <a href="home2.html" class="flex items-center text-sm font-semibold text-dark dark:text-white hover:text-primary py-1"><i class="fa-solid fa-house-chimney w-5 text-center mr-2 text-primary/70"></i> Home 2 (Creative)</a>
                    </div>
                    <p class="text-xs font-bold text-dark/40 dark:text-white/40 uppercase tracking-widest mb-2">Explore PawSpa</p>
                    <div class="pl-2 space-y-1.5 border-l border-secondary dark:border-white/10 mb-4">
                        <a href="about.html" class="flex items-center text-sm font-semibold text-dark dark:text-white hover:text-primary py-1"><i class="fa-solid fa-circle-info w-5 text-center mr-2 text-primary/70"></i> About Us</a>
                        <a href="services.html" class="flex items-center text-sm font-semibold text-dark dark:text-white hover:text-primary py-1"><i class="fa-solid fa-spa w-5 text-center mr-2 text-primary/70"></i> Spa Services</a>
                        <a href="packages.html" class="flex items-center text-sm font-semibold text-dark dark:text-white hover:text-primary py-1"><i class="fa-solid fa-box-open w-5 text-center mr-2 text-primary/70"></i> Grooming Packages</a>
                    </div>
                    <p class="text-xs font-bold text-dark/40 dark:text-white/40 uppercase tracking-widest mb-2">Community & Booking</p>
                    <div class="pl-2 space-y-1.5 border-l border-secondary dark:border-white/10 mb-4">
                        <a href="gallery.html" class="flex items-center text-sm font-semibold text-dark dark:text-white hover:text-primary py-1"><i class="fa-solid fa-images w-5 text-center mr-2 text-primary/70"></i> Pet Gallery</a>
                        <a href="booking.html" class="flex items-center text-sm font-semibold text-dark dark:text-white hover:text-primary py-1"><i class="fa-regular fa-calendar-check w-5 text-center mr-2 text-primary/70"></i> Book Appointment</a>
                        <a href="membership.html" class="flex items-center text-sm font-semibold text-dark dark:text-white hover:text-primary py-1"><i class="fa-solid fa-id-card w-5 text-center mr-2 text-primary/70"></i> Club Membership</a>
                        <a href="blog.html" class="flex items-center text-sm font-semibold text-dark dark:text-white hover:text-primary py-1"><i class="fa-solid fa-newspaper w-5 text-center mr-2 text-primary/70"></i> Our Blog</a>
                        <a href="testimonials.html" class="flex items-center text-sm font-semibold text-dark dark:text-white hover:text-primary py-1"><i class="fa-solid fa-star w-5 text-center mr-2 text-primary/70"></i> Testimonials</a>
                        <a href="contact.html" class="flex items-center text-sm font-semibold text-dark dark:text-white hover:text-primary py-1"><i class="fa-solid fa-envelope w-5 text-center mr-2 text-primary/70"></i> Contact Dispatch</a>
                    </div>
                    <p class="text-xs font-bold text-dark/40 dark:text-white/40 uppercase tracking-widest mb-2">Client Portals</p>
                    <div class="pl-2 space-y-1.5 border-l border-secondary dark:border-white/10">
                        <a href="dashboard-user.html" class="flex items-center text-sm font-semibold text-dark dark:text-white hover:text-primary py-1"><i class="fa-solid fa-user w-5 text-center mr-2 text-primary/70"></i> User Dashboard</a>
                        <a href="dashboard-admin.html" class="flex items-center text-sm font-semibold text-dark dark:text-white hover:text-primary py-1"><i class="fa-solid fa-user-tie w-5 text-center mr-2 text-primary/70"></i> Admin Dashboard</a>
                        <a href="login.html" class="flex items-center text-sm font-semibold text-dark dark:text-white hover:text-primary py-1"><i class="fa-solid fa-right-to-bracket w-5 text-center mr-2 text-primary/70"></i> Client Login</a>
                        <a href="register.html" class="flex items-center text-sm font-semibold text-dark dark:text-white hover:text-primary py-1"><i class="fa-solid fa-user-plus w-5 text-center mr-2 text-primary/70"></i> Register Account</a>
                    </div>
                </div>
            </div>
            <div class="p-6 border-t border-secondary dark:border-white/10 bg-bg/30 dark:bg-neutral-800/50 flex flex-col gap-2">
                <a href="login.html" class="flex items-center justify-center w-full text-center bg-primary text-white py-2.5 rounded-xl font-bold shadow hover:bg-dark transition text-sm"><i class="fa-solid fa-right-to-bracket mr-2"></i> Login</a>
                <a href="register.html" class="flex items-center justify-center w-full text-center border border-secondary dark:border-white/10 text-dark dark:text-white py-2.5 rounded-xl font-bold hover:bg-bg dark:hover:bg-neutral-700 transition text-sm"><i class="fa-solid fa-user-plus mr-2"></i> Register</a>
            </div>
        </div>
        <div id="drawerBackdrop" class="fixed inset-0 bg-dark/20 dark:bg-black/50 backdrop-blur-sm z-40 hidden transition-opacity duration-300 opacity-0"></div>
"""

def extract_drawer(html):
    start = html.find('id="mobileMenuDrawer"')
    if start == -1: return html
    start = html.rfind('<div', 0, start)
    
    end = html.find('id="drawerBackdrop"')
    if end == -1: return html
    end = html.find('</div>', end)
    if end != -1: end += 6
    else: return html
    
    return html[:start] + drawer_html.strip() + html[end:]

for f in html_files:
    with open(f, 'r', encoding='utf-8') as file:
        content = file.read()
    
    # Replace Drawer
    content = extract_drawer(content)
    
    # 2. Remove all "border-b-2 border-secondary/60 dark:border-neutral-800"
    content = content.replace("border-b-2 border-secondary/60 dark:border-neutral-800", "")
    content = content.replace("border-b border-secondary/60 dark:border-neutral-800", "")
    
    # Also standardize header and footer logos by string replace. 
    logo_src1 = '''<div class="bg-primary text-white w-10 h-10 rounded-xl flex items-center justify-center shadow-lg group-hover:bg-dark transition-all duration-300">
                    <i class="fa-solid fa-paw text-sm"></i>
                    <i class="fa-solid fa-van-shuttle text-[10px] -ml-1 mt-2"></i>
                </div>'''
    logo_src2 = '''<div class="bg-primary text-white w-8 h-8 rounded-lg flex items-center justify-center">
                        <i class="fa-solid fa-paw text-xs"></i>
                    </div>'''
    logo_src3 = '''<div class="bg-primary text-white w-10 h-10 rounded-xl flex items-center justify-center shadow-lg transition-transform duration-300 group-hover:scale-105">
                            <i class="fa-solid fa-paw text-sm"></i>
                        </div>'''
    
    # Replace footer logo (logo_src3) with logo_src1
    content = content.replace(logo_src3, logo_src1)
    
    with open(f, 'w', encoding='utf-8') as file:
        file.write(content)
    sys.stdout.write(f"Updated {f}\n")
    sys.stdout.flush()

