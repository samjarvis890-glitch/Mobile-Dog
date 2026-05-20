import os
import re

# Workspace directory
cwd = r"d:\Mobile Dog Grooming & Spa Service"

# 1. Write the clean minimalist template to 404.html
new_404_content = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>PawSpa | 404 Coordinates Lost</title>
    <script src="https://cdn.tailwindcss.com"></script>
    <link href="https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700;800;900&family=Nunito:wght@300;400;600;700;800;900&family=Inter:wght@300;400;500;600;700;800;900&family=Playfair+Display:ital,wght@0,500;0,700;1,500&display=swap" rel="stylesheet">
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
    
    <!-- Global Favicon System -->
    <link rel="shortcut icon" href="favicon.ico" type="image/x-icon">
    <link rel="icon" type="image/png" sizes="16x16" href="favicon-16x16.png">
    <link rel="icon" type="image/png" sizes="32x32" href="favicon-32x32.png">
    <link rel="apple-touch-icon" sizes="180x180" href="apple-touch-icon.png">
    
    <script>
        (function() {
            const theme = localStorage.getItem('theme');
            if (theme === 'dark' || (!theme && window.matchMedia('(prefers-color-scheme: dark)').matches)) {
                document.documentElement.classList.add('dark');
            } else {
                document.documentElement.classList.remove('dark');
            }
            const direction = localStorage.getItem('dir') || 'ltr';
            document.documentElement.setAttribute('dir', direction);
        })();

        tailwind.config = {
            darkMode: 'class',
            theme: {
                extend: {
                    colors: {
                        primary: '#D4A373',
                        secondary: '#FAEDCD',
                        accent: '#CCD5AE',
                        bg: '#FEFAE0',
                        dark: '#4E5244'
                    },
                    fontFamily: {
                        sans: ['Inter', 'sans-serif'],
                        serif: ['Playfair Display', 'serif'],
                        poppins: ['Poppins', 'sans-serif'],
                        nunito: ['Nunito', 'sans-serif']
                    }
                }
            }
        }
    </script>
    <style>
        .glass-card {
            background: rgba(255, 255, 255, 0.75);
            backdrop-filter: blur(12px);
            border: 1px solid rgba(250, 237, 205, 0.6);
        }
        .dark .glass-card {
            background: rgba(38, 38, 38, 0.8) !important;
            border: 1px solid rgba(255, 255, 255, 0.1) !important;
        }
        .dark body {
            background-color: #1a1a1a !important;
            color: #f8fafc !important;
        }
        .dark nav {
            background-color: rgba(26, 26, 26, 0.9) !important;
            border-bottom-color: rgba(255, 255, 255, 0.1) !important;
        }
        .dark footer {
            background-color: #0f0f0f !important;
        }
        .dark .text-dark {
            color: #f8fafc !important;
        }
        .dark .text-dark\/70 {
            color: #cbd5e1 !important;
        }
        .dark .text-dark\/60 {
            color: #94a3b8 !important;
        }
        .dark .text-dark\/50 {
            color: #64748b !important;
        }
        .dark .bg-white {
            background-color: #262626 !important;
            color: #f8fafc !important;
        }
        .dark .bg-bg {
            background-color: #1a1a1a !important;
        }
        .dark .bg-bg\/40 {
            background-color: rgba(38, 38, 38, 0.4) !important;
        }
        .dark .bg-secondary\/30 {
            background-color: rgba(212, 163, 115, 0.1) !important;
        }
        .dark .border-secondary {
            border-color: rgba(255, 255, 255, 0.1) !important;
        }
        .dark select, .dark input, .dark textarea {
            background-color: #1e1e1e !important;
            color: #f8fafc !important;
            border-color: rgba(255, 255, 255, 0.2) !important;
        }
        [dir="rtl"] .ml-auto {
            margin-right: auto;
            margin-left: unset;
        }
        [dir="rtl"] .mr-auto {
            margin-left: auto;
            margin-right: unset;
        }
        [dir="rtl"] .space-x-reverse > :not([hidden]) ~ :not([hidden]) {
            --tw-space-x-reverse: 1;
        }
        [dir="rtl"] .pl-2 {
            padding-right: 0.5rem;
            padding-left: 0;
            border-right-width: 1px;
            border-left-width: 0px;
        }
        [dir="rtl"] .text-left {
            text-align: right !important;
        }
        [dir="rtl"] .lg\:text-left {
            text-align: right !important;
        }
    
        /* Premium Hamburger Animation styles */
        #mobileMenuBtn.active .hamburger-line:nth-child(1) {
            transform: translateY(6px) rotate(45deg);
        }
        #mobileMenuBtn.active .hamburger-line:nth-child(2) {
            opacity: 0;
            transform: scaleX(0);
        }
        #mobileMenuBtn.active .hamburger-line:nth-child(3) {
            transform: translateY(-6px) rotate(-45deg);
        }

        /* Global Style Enhancements for High Visibility & Contrast (Light/Dark Modes) */
        
        /* Font visibility and readability enhancements */
        body, p, span, a, label, input, select, textarea, h1, h2, h3, h4, h5, h6 {
            text-shadow: 0 0 1px rgba(0, 0, 0, 0.01);
        }
        
        /* Make text distinct and visible in dark mode */
        .dark .text-dark {
            color: #f8fafc !important;
        }
        .dark .text-dark\/95 {
            color: rgba(248, 250, 252, 0.95) !important;
        }
        .dark .text-dark\/90 {
            color: rgba(248, 250, 252, 0.9) !important;
        }
        .dark .text-dark\/85 {
            color: rgba(248, 250, 252, 0.85) !important;
        }
        .dark .text-dark\/80 {
            color: rgba(248, 250, 252, 0.8) !important;
        }
        .dark .text-dark\/75 {
            color: rgba(248, 250, 252, 0.75) !important;
        }
        .dark .text-dark\/70 {
            color: #cbd5e1 !important;
        }
        .dark .text-dark\/60 {
            color: #cbd5e1 !important; /* Lighter for high contrast */
        }
        .dark .text-dark\/50 {
            color: #94a3b8 !important; /* Lighter for high contrast */
        }
        .dark .text-dark\/40 {
            color: rgba(248, 250, 252, 0.5) !important; /* Lighter for high contrast */
        }
        .dark .text-dark\/30 {
            color: rgba(248, 250, 252, 0.4) !important;
        }
        .dark .text-dark\/20 {
            color: rgba(248, 250, 252, 0.3) !important;
        }
        
        /* Border visibility in dark mode */
        .dark .border-secondary,
        .dark .border-secondary\/80,
        .dark .border-secondary\/60,
        .dark .border-secondary\/40,
        .dark .border-secondary\/20,
        .dark .border-primary\/20,
        .dark .border-white\/20,
        .dark .border-white\/50,
        .dark .border-white\/10,
        .dark .border-secondary\/40,
        .dark .border-neutral-800 {
            border-color: rgba(255, 255, 255, 0.2) !important;
        }
        
        /* Make section borders/separators visible in dark mode */
        .dark hr,
        .dark .border-t,
        .dark .border-b,
        .dark .border-l,
        .dark .border-r,
        .dark .border {
            border-color: rgba(255, 255, 255, 0.2) !important;
        }
        
        /* Ensure specific section element borders are visible in dark mode */
        .dark section {
            border-color: rgba(255, 255, 255, 0.2) !important;
        }

        /* Premium Golden-tinted Glowing Shadows in Dark Mode */
        .dark .shadow-sm {
            box-shadow: 0 1px 2px 0 rgba(212, 163, 115, 0.15) !important;
        }
        .dark .shadow, .dark .shadow-md {
            box-shadow: 0 4px 6px -1px rgba(212, 163, 115, 0.22), 0 2px 4px -2px rgba(212, 163, 115, 0.15) !important;
        }
        .dark .shadow-lg {
            box-shadow: 0 10px 15px -3px rgba(212, 163, 115, 0.28), 0 4px 6px -4px rgba(212, 163, 115, 0.2) !important;
        }
        .dark .shadow-xl {
            box-shadow: 0 20px 25px -5px rgba(212, 163, 115, 0.35), 0 8px 10px -6px rgba(212, 163, 115, 0.25) !important;
        }
        .dark .shadow-2xl {
            box-shadow: 0 25px 50px -12px rgba(212, 163, 115, 0.4) !important;
        }
        
        /* Standard body/bg/inputs in dark mode */
        .dark body {
            background-color: #12130f !important; /* Premium dark background */
            color: #f8fafc !important;
        }
        .dark select, .dark input, .dark textarea {
            background-color: #1e1e1e !important;
            color: #f8fafc !important;
            border-color: rgba(255, 255, 255, 0.2) !important;
        }
    </style>
</head>
<body class="bg-bg text-dark antialiased overflow-x-hidden font-sans transition-colors duration-300">

    <!-- Global Sticky Glassmorphism Navbar -->
    <nav class="sticky top-0 z-50 bg-white/80 dark:bg-neutral-900/80 backdrop-blur-xl border-b border-secondary/80 dark:border-white/10 transition-all duration-300 shadow-sm">
        <!-- Replaced standard nav bar will go here -->
    </nav>

    <!-- Mobile & Tablet Off-Canvas Drawer Menu -->
    <div id="mobileMenuDrawer">
        <!-- Replaced standard drawer will go here -->
    </div>

    <!-- Backdrop Overlay -->
    <div id="drawerBackdrop"></div>

    <!-- Core 404 Error Section -->
    <section class="relative min-h-[calc(100vh-80px-350px)] flex items-center justify-center py-20 px-4 bg-bg dark:bg-neutral-900 transition-colors duration-300">
        <!-- Ambient Background Glows -->
        <div class="absolute top-1/4 left-1/4 w-72 h-72 bg-primary/10 rounded-full filter blur-3xl animate-pulse"></div>
        <div class="absolute bottom-1/4 right-1/4 w-72 h-72 bg-accent/10 rounded-full filter blur-3xl animate-pulse"></div>

        <div class="container mx-auto max-w-xl text-center relative z-10">
            <!-- Premium Glass Card -->
            <div class="glass-card p-8 sm:p-12 rounded-[3rem] border border-white/50 dark:border-white/10 shadow-2xl space-y-8 hover:scale-[1.01] transition-all duration-300">
                <!-- Cute Dog Image (Local 404 asset) -->
                <div class="relative w-40 h-40 mx-auto group">
                    <div class="absolute inset-0 bg-primary rounded-full filter blur-md opacity-25 group-hover:opacity-40 transition-all duration-300"></div>
                    <img src="images/404_img_2.jpg" alt="Lost Pup" class="w-40 h-40 rounded-full object-cover border-4 border-primary shadow-lg relative z-10 transition-all duration-500 group-hover:scale-105" />
                    <!-- Lost Tag Badge -->
                    <span class="absolute bottom-0 right-2 bg-dark text-white dark:bg-primary dark:text-neutral-900 px-3 py-1 rounded-full text-[9px] font-bold uppercase tracking-wider shadow-md z-20">404</span>
                </div>

                <div class="space-y-3">
                    <span class="text-primary font-bold text-xs uppercase tracking-widest font-poppins flex items-center justify-center gap-1.5">
                        <i class="fa-solid fa-triangle-exclamation animate-bounce"></i> Route Interrupted
                    </span>
                    <h2 class="text-3xl sm:text-4xl font-serif font-bold text-dark dark:text-white tracking-tight">Paw Print Lost</h2>
                    <p class="text-xs sm:text-sm text-dark/70 dark:text-white/60 leading-relaxed font-semibold max-w-md mx-auto">
                        Oops! It looks like Teddy wandered off the main path. The page you are looking for doesn't exist or has been relocated inside our routes.
                    </p>
                </div>

                <div class="pt-2">
                    <a href="index.html" class="inline-flex items-center gap-2 bg-primary hover:bg-dark text-white px-8 py-4 rounded-2xl font-bold uppercase tracking-wider text-xs shadow-lg hover:shadow-primary/20 transition-all duration-300 hover:scale-[1.03] active:scale-[0.97]">
                        <i class="fa-solid fa-house text-sm"></i> Return to Safe Coordinates
                    </a>
                </div>
            </div>
        </div>
    </section>

    <!-- Global Slate-Green Footer -->
    <footer class="bg-dark text-white pt-16 pb-10 border-t border-white/10 font-poppins relative z-20">
        <!-- Replaced standard footer will go here -->
    </footer>

    <!-- Universal Scripts -->
    <script>
        // Will be replaced by standard universal script
    </script>
</body>
</html>"""

path_404 = os.path.join(cwd, "404.html")
with open(path_404, "w", encoding="utf-8") as f:
    f.write(new_404_content)
print("Wrote minimalist clean template to 404.html")

# 2. Modify refine_navigation.py
path_refine = os.path.join(cwd, "refine_navigation.py")
with open(path_refine, "r", encoding="utf-8") as f:
    refine_content = f.read()

# Make sure the Page Direction Row container has id="dirToggleRow"
old_dir_row_marker = '<!-- LTR/RTL Row -->\n                    <div class="flex justify-between items-center bg-secondary/10 dark:bg-white/5 p-3 rounded-xl border border-secondary dark:border-white/5">'
new_dir_row_marker = '<!-- LTR/RTL Row -->\n                    <div id="dirToggleRow" class="flex justify-between items-center bg-secondary/10 dark:bg-white/5 p-3 rounded-xl border border-secondary dark:border-white/5">'
refine_content = refine_content.replace(old_dir_row_marker, new_dir_row_marker)

# Insert the window resize listener inside the script block of PREMIUM_NAVBAR
old_script_block = """                        const newBackdrop = drawerBackdrop.cloneNode(true);
                        drawerBackdrop.parentNode.replaceChild(newBackdrop, drawerBackdrop);
                        newBackdrop.addEventListener('click', closeDrawer);
                    }"""

new_script_block = """                        const newBackdrop = drawerBackdrop.cloneNode(true);
                        drawerBackdrop.parentNode.replaceChild(newBackdrop, drawerBackdrop);
                        newBackdrop.addEventListener('click', closeDrawer);

                        // Automatically close mobile menu on transition to desktop view
                        window.addEventListener('resize', () => {
                            if (window.innerWidth >= 1024) {
                                if (mobileMenuDrawer.classList.contains('open')) {
                                    closeDrawer();
                                }
                            }
                        });
                    }"""

refine_content = refine_content.replace(old_script_block, new_script_block)

# Insert "import re" at the top of process_file function in refine_navigation.py
old_process_file_def = "def process_file(filepath):\n    print(f\"Processing: {filepath}\")"
new_process_file_def = "def process_file(filepath):\n    import re\n    print(f\"Processing: {filepath}\")"
refine_content = refine_content.replace(old_process_file_def, new_process_file_def)

# Modify process_file in refine_navigation.py to force LTR and hide dir toggles in login.html, register.html, forgot-password.html
old_process_file_top = """    filename = os.path.basename(filepath)"""

new_process_file_top = """    filename = os.path.basename(filepath)
    
    # Force LTR alignment lock for authentication-related pages on load
    if filename in ["login.html", "register.html", "forgot-password.html"]:
        # 1. Override the direction getter in the head script immediately to lock it to LTR
        content = re.sub(
            r"const direction\\s*=\\s*localStorage\\.getItem\\('dir'\\)\\s*\\|\\|\\s*'ltr';\\s*document\\.documentElement\\.setAttribute\\('dir',\\s*direction\\);",
            "// Automatically force LTR layout for optimal form alignment\\n            document.documentElement.setAttribute('dir', 'ltr');",
            content
        )
        
        # 2. Inject CSS styles to hide all direction toggles throughout the page and mobile drawer
        hiding_css = \"\"\"
        /* Force hiding of direction toggle controls for LTR-only pages */
        #dirToggleBtn, #dirToggleRow, #dirToggleBtnDrawer {
            display: none !important;
        }
\"\"\"
        if "Force hiding of direction toggle controls" not in content:
            style_idx = content.find('</style>')
            if style_idx != -1:
                content = content[:style_idx] + hiding_css + content[style_idx:]"""

refine_content = refine_content.replace(old_process_file_top, new_process_file_top)

# Ensure the resize listener gets updated in the custom navbar script inside login.html and register.html
old_auth_handling = """    elif filename in ["login.html", "register.html"]:
        # Find Left Side Logo inside <nav>
        nav_logo_start = content.find('<!-- Left Side Logo -->')
        if nav_logo_start != -1:
            a_start = content.find('<a href="index.html"', nav_logo_start)
            if a_start != -1:
                a_end = content.find('</a>', a_start)
                if a_end != -1:
                    a_end += 4
                    content = content[:a_start] + PREMIUM_LOGO_NAV + content[a_end:]"""

new_auth_handling = """    elif filename in ["login.html", "register.html"]:
        # Find Left Side Logo inside <nav>
        nav_logo_start = content.find('<!-- Left Side Logo -->')
        if nav_logo_start != -1:
            a_start = content.find('<a href="index.html"', nav_logo_start)
            if a_start != -1:
                a_end = content.find('</a>', a_start)
                if a_end != -1:
                    a_end += 4
                    content = content[:a_start] + PREMIUM_LOGO_NAV + content[a_end:]
        
        # Standardise script in auth pages to include resize listeners
        script_marker = "<!-- Embedded Script for Navbar Controls -->"
        script_idx = content.find(script_marker)
        if script_idx != -1:
            script_start = content.find("<script>", script_idx)
            if script_start != -1:
                script_end = content.find("</script>", script_start)
                if script_end != -1:
                    script_end += len("</script>")
                    # Extracted script block from PREMIUM_NAVBAR
                    navbar_script_start = PREMIUM_NAVBAR.find("<!-- Embedded Script for Navbar Controls -->")
                    if navbar_script_start != -1:
                        navbar_script_end = PREMIUM_NAVBAR.find("</script>", navbar_script_start)
                        if navbar_script_end != -1:
                            navbar_script_end += len("</script>")
                            navbar_script_content = PREMIUM_NAVBAR[navbar_script_start:navbar_script_end]
                            content = content[:script_idx] + navbar_script_content + content[script_end:]"""

refine_content = refine_content.replace(old_auth_handling, new_auth_handling)

with open(path_refine, "w", encoding="utf-8") as f:
    f.write(refine_content)
print("Updated refine_navigation.py successfully")
