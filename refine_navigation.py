import os
import re

# Premium Logo Template HTML
PREMIUM_LOGO_NAV = """<!-- Left Corner Logo -->
            <a href="index.html" class="flex items-center gap-2.5 group shrink-0">
                <div class="bg-primary text-white w-10 h-10 rounded-xl flex items-center justify-center shadow-lg shadow-primary/20 group-hover:bg-dark transition-all duration-300">
                    <i class="fa-solid fa-paw text-base"></i>
                    <i class="fa-solid fa-van-shuttle text-[9px] -ml-1 mt-2.5"></i>
                </div>
                <span class="font-serif font-bold text-2xl text-dark dark:text-white tracking-wide">PawSpa</span>
            </a>"""

PREMIUM_LOGO_FOOTER = """<a href="index.html" class="flex items-center gap-2.5 mb-4 justify-center md:justify-start group shrink-0">
                        <div class="bg-primary text-white w-10 h-10 rounded-xl flex items-center justify-center shadow-lg shadow-primary/20 group-hover:bg-dark transition-all duration-300">
                            <i class="fa-solid fa-paw text-base"></i>
                            <i class="fa-solid fa-van-shuttle text-[9px] -ml-1 mt-2.5"></i>
                        </div>
                        <span class="font-serif font-bold text-2xl tracking-wide text-white">PawSpa</span>
                    </a>"""

# Premium Header Navigation HTML
PREMIUM_NAVBAR = """<!-- Global Sticky Glassmorphism Navbar -->
    <nav class="sticky top-0 z-50 bg-white/80 dark:bg-neutral-900/80 backdrop-blur-xl border-b border-secondary/80 dark:border-white/10 transition-all duration-300 shadow-sm">
        <div class="container mx-auto px-4 h-20 flex justify-between items-center">
            
            <!-- Left Side Logo -->
            <div class="flex items-center gap-3 shrink-0">
                <!-- Logo -->
                <a href="index.html" class="flex items-center gap-2.5 group">
                    <div class="bg-primary text-white w-10 h-10 rounded-xl flex items-center justify-center shadow-lg shadow-primary/20 group-hover:bg-dark transition-all duration-300">
                        <i class="fa-solid fa-paw text-base"></i>
                        <i class="fa-solid fa-van-shuttle text-[9px] -ml-1 mt-2.5"></i>
                    </div>
                    <span class="font-serif font-bold text-2xl text-dark dark:text-white tracking-wide">PawSpa</span>
                </a>
            </div>

            <!-- Center Menus (Desktop - Limited & Interconnected) -->
            <div class="hidden xl:flex space-x-5 xl:space-x-6 text-xs xl:text-xs 2xl:text-sm font-semibold items-center">
                <!-- Home Dropdown -->
                <div class="relative group py-4">
                    <button class="hover:text-primary transition text-dark dark:text-white flex items-center gap-1">
                        Home <i class="fa-solid fa-chevron-down text-[9px] mt-0.5"></i>
                    </button>
                    <div class="absolute left-0 top-full w-40 bg-white dark:bg-neutral-800 rounded-xl shadow-xl border border-secondary dark:border-white/10 opacity-0 invisible group-hover:opacity-100 group-hover:visible transition-all duration-300 flex flex-col overflow-hidden z-50">
                        <a href="index.html" class="px-4 py-2.5 text-xs hover:bg-secondary/40 dark:hover:bg-neutral-700 hover:text-primary transition text-dark dark:text-white font-sans">Home 1 (Classic)</a>
                        <a href="home2.html" class="px-4 py-2.5 text-xs hover:bg-secondary/40 dark:hover:bg-neutral-700 hover:text-primary transition text-dark dark:text-white font-sans">Home 2 (Creative)</a>
                    </div>
                </div>

                <a href="about.html" class="hover:text-primary transition text-dark dark:text-white">About</a>
                <a href="services.html" class="hover:text-primary transition text-dark dark:text-white">Services</a>
                <a href="packages.html" class="hover:text-primary transition text-dark dark:text-white">Packages</a>
                <a href="gallery.html" class="hover:text-primary transition text-dark dark:text-white">Gallery</a>
                <a href="blog.html" class="hover:text-primary transition text-dark dark:text-white">Blog</a>
                <a href="testimonials.html" class="hover:text-primary transition text-dark dark:text-white">Reviews</a>
                <a href="contact.html" class="hover:text-primary transition text-dark dark:text-white">Contact</a>

                <!-- Dashboard Dropdown -->
                <div class="relative group py-4">
                    <button class="hover:text-primary transition text-dark dark:text-white flex items-center gap-1">
                        Dashboard <i class="fa-solid fa-chevron-down text-[9px] mt-0.5"></i>
                    </button>
                    <div class="absolute left-0 top-full w-44 bg-white dark:bg-neutral-800 rounded-xl shadow-xl border border-secondary dark:border-white/10 opacity-0 invisible group-hover:opacity-100 group-hover:visible transition-all duration-300 flex flex-col overflow-hidden z-50">
                        <a href="dashboard-user.html" class="px-4 py-2.5 text-xs hover:bg-secondary/40 dark:hover:bg-neutral-700 hover:text-primary transition text-dark dark:text-white font-sans">User Dashboard</a>
                        <a href="dashboard-admin.html" class="px-4 py-2.5 text-xs hover:bg-secondary/40 dark:hover:bg-neutral-700 hover:text-primary transition text-dark dark:text-white font-sans">Admin Dashboard</a>
                    </div>
                </div>
            </div>

            <!-- Right Side Actions -->
            <div class="flex items-center gap-2 sm:gap-3 shrink-0">
                <!-- Dark Mode Button (Desktop Only) -->
                <button onclick="toggleDarkMode()" class="hidden xl:flex w-10 h-10 rounded-xl bg-secondary/30 dark:bg-white/10 hover:bg-primary/20 dark:hover:bg-white/20 transition items-center justify-center text-dark dark:text-white shadow-sm" title="Toggle Dark/Light Mode">
                    <i class="fa-solid fa-moon dark:hidden text-sm"></i>
                    <i class="fa-solid fa-sun hidden dark:block text-sm"></i>
                </button>

                <!-- Premium Animated Hamburger Button -->
                <button id="mobileMenuBtn" class="xl:hidden w-10 h-10 rounded-xl bg-secondary/30 dark:bg-white/10 hover:bg-primary/20 dark:hover:bg-white/20 transition-all duration-300 flex flex-col items-center justify-center gap-1.5 text-dark dark:text-white shadow-sm hover:shadow-md hover:shadow-primary/25 group hover:scale-105 active:scale-95" title="Open Menu">
                    <span class="w-5 h-0.5 bg-current rounded transition-all duration-300 origin-center hamburger-line"></span>
                    <span class="w-5 h-0.5 bg-current rounded transition-all duration-300 origin-center hamburger-line"></span>
                    <span class="w-5 h-0.5 bg-current rounded transition-all duration-300 origin-center hamburger-line"></span>
                </button>

                <!-- LTR/RTL Button (Desktop) -->
                <button onclick="toggleDirection()" id="dirToggleBtn" class="hidden xl:flex w-10 h-10 rounded-xl bg-secondary/30 dark:bg-white/10 hover:bg-primary/20 dark:hover:bg-white/20 transition items-center justify-center text-dark dark:text-white shadow-sm font-black text-[11px]" title="Toggle Page Direction">
                    LTR
                </button>

                <!-- Visible Desktop Login & Register Buttons -->
                <div class="hidden xl:flex items-center gap-2">
                    <a href="login.html" class="bg-secondary/40 hover:bg-primary/20 dark:bg-white/10 dark:hover:bg-white/20 text-dark dark:text-white px-4 py-2 rounded-xl text-xs font-bold transition">Login</a>
                    <a href="register.html" class="bg-primary hover:bg-dark text-white px-4 py-2 rounded-xl text-xs font-bold transition shadow-sm">Register</a>
                </div>
            </div>
        </div>
    </nav>

    <!-- Mobile & Tablet Off-Canvas Drawer Menu (contains all 8 sections + preferences + auth + WhatsApp CTA) -->
        <div id="mobileMenuDrawer" class="fixed z-50 bg-white/90 dark:bg-neutral-950/90 backdrop-blur-2xl shadow-2xl transition-all duration-500 ease-in-out border-primary/20 dark:border-white/10 flex flex-col font-sans bottom-0 left-0 w-full h-[92vh] rounded-t-[2.5rem] translate-y-full border-t md:inset-y-0 md:right-0 md:left-auto md:w-[80%] md:max-w-[440px] md:h-full md:rounded-l-[2.5rem] md:rounded-tr-none md:translate-x-full md:translate-y-0 md:border-l md:border-t-0">
            <!-- Header -->
            <div class="h-20 px-6 border-b border-primary/20 dark:border-white/10 flex justify-between items-center bg-secondary/10 dark:bg-neutral-900/50 shrink-0">
                <a href="index.html" class="flex items-center gap-2.5 group shrink-0">
                    <div class="bg-primary text-white w-10 h-10 rounded-xl flex items-center justify-center shadow-lg shadow-primary/20 group-hover:bg-dark transition-all duration-300">
                        <i class="fa-solid fa-paw text-base"></i>
                        <i class="fa-solid fa-van-shuttle text-[9px] -ml-1 mt-2.5"></i>
                    </div>
                    <span class="font-serif font-bold text-2xl text-dark dark:text-white tracking-wide">PawSpa</span>
                </a>
                <button id="closeMenuBtn" class="w-9 h-9 rounded-xl bg-secondary/30 dark:bg-white/10 hover:bg-primary/20 dark:hover:bg-white/20 transition flex items-center justify-center text-dark dark:text-white" title="Close Menu">
                    <i class="fa-solid fa-xmark text-sm"></i>
                </button>
            </div>

            <!-- Scrollable Drawer Body -->
            <div class="flex-grow py-6 px-6 overflow-y-auto space-y-4 scrollbar-none">
                <!-- Premium Welcome Glass Card -->
                <div class="p-4 rounded-2xl bg-primary/10 dark:bg-white/5 border border-primary/20 dark:border-white/10 space-y-1 mb-4 text-left">
                    <h4 class="font-serif font-bold text-sm text-dark dark:text-white flex items-center gap-1.5">
                        <i class="fa-solid fa-sparkles text-primary animate-pulse"></i> Cage-Free Luxury Grooming
                    </h4>
                    <p class="text-[10px] text-dark/70 dark:text-white/60 leading-relaxed font-semibold">Five-star mobile salon experience delivered right to your driveway coordinates.</p>
                </div>

                <!-- Vertical Links Grid (Touch-friendly Buttons) -->
                <div class="space-y-2.5">
                    <!-- 1. Home (Accordion) -->
                    <div class="border border-secondary dark:border-white/5 rounded-2xl overflow-hidden bg-secondary/10 dark:bg-neutral-900/20">
                        <button class="mobile-dropdown-toggle w-full flex justify-between items-center px-4 py-3 text-sm font-bold text-dark dark:text-white hover:text-primary transition" data-target="drawer-home-menu">
                            <span class="flex items-center gap-2.5"><i class="fa-solid fa-house text-primary text-xs w-4"></i> Home Channels</span>
                            <i class="fa-solid fa-chevron-down text-[10px] transition duration-200"></i>
                        </button>
                        <div id="drawer-home-menu" class="hidden px-4 pb-3 pt-1 space-y-2 text-left">
                            <a href="index.html" class="block text-xs font-semibold text-dark/80 dark:text-white/80 hover:text-primary transition py-1.5 border-l-2 border-primary/20 pl-3">Home 1 (Classic)</a>
                            <a href="home2.html" class="block text-xs font-semibold text-dark/80 dark:text-white/80 hover:text-primary transition py-1.5 border-l-2 border-primary/20 pl-3">Home 2 (Creative)</a>
                        </div>
                    </div>

                    <!-- 2. About -->
                    <a href="about.html" class="flex justify-between items-center px-4 py-3 border border-secondary dark:border-white/5 rounded-2xl bg-secondary/10 dark:bg-neutral-900/20 text-sm font-bold text-dark dark:text-white hover:text-primary hover:border-primary/30 transition">
                        <span class="flex items-center gap-2.5"><i class="fa-solid fa-circle-info text-primary text-xs w-4"></i> About Our Story</span>
                        <i class="fa-solid fa-chevron-right text-[10px] opacity-30"></i>
                    </a>

                    <!-- 3. Services -->
                    <a href="services.html" class="flex justify-between items-center px-4 py-3 border border-secondary dark:border-white/5 rounded-2xl bg-secondary/10 dark:bg-neutral-900/20 text-sm font-bold text-dark dark:text-white hover:text-primary hover:border-primary/30 transition">
                        <span class="flex items-center gap-2.5"><i class="fa-solid fa-spa text-primary text-xs w-4"></i> Spa Care Services</span>
                        <i class="fa-solid fa-chevron-right text-[10px] opacity-30"></i>
                    </a>

                    <!-- 4. Packages -->
                    <a href="packages.html" class="flex justify-between items-center px-4 py-3 border border-secondary dark:border-white/5 rounded-2xl bg-secondary/10 dark:bg-neutral-900/20 text-sm font-bold text-dark dark:text-white hover:text-primary hover:border-primary/30 transition">
                        <span class="flex items-center gap-2.5"><i class="fa-solid fa-box-open text-primary text-xs w-4"></i> Grooming Packages</span>
                        <i class="fa-solid fa-chevron-right text-[10px] opacity-30"></i>
                    </a>

                    <!-- 5. Gallery -->
                    <a href="gallery.html" class="flex justify-between items-center px-4 py-3 border border-secondary dark:border-white/5 rounded-2xl bg-secondary/10 dark:bg-neutral-900/20 text-sm font-bold text-dark dark:text-white hover:text-primary hover:border-primary/30 transition">
                        <span class="flex items-center gap-2.5"><i class="fa-solid fa-images text-primary text-xs w-4"></i> Pet Gallery</span>
                        <i class="fa-solid fa-chevron-right text-[10px] opacity-30"></i>
                    </a>

                    <!-- 6. Blog -->
                    <a href="blog.html" class="flex justify-between items-center px-4 py-3 border border-secondary dark:border-white/5 rounded-2xl bg-secondary/10 dark:bg-neutral-900/20 text-sm font-bold text-dark dark:text-white hover:text-primary hover:border-primary/30 transition">
                        <span class="flex items-center gap-2.5"><i class="fa-solid fa-blog text-primary text-xs w-4"></i> Grooming Blog</span>
                        <i class="fa-solid fa-chevron-right text-[10px] opacity-30"></i>
                    </a>

                    <!-- 7. Testimonials -->
                    <a href="testimonials.html" class="flex justify-between items-center px-4 py-3 border border-secondary dark:border-white/5 rounded-2xl bg-secondary/10 dark:bg-neutral-900/20 text-sm font-bold text-dark dark:text-white hover:text-primary hover:border-primary/30 transition">
                        <span class="flex items-center gap-2.5"><i class="fa-solid fa-comments text-primary text-xs w-4"></i> Client Reviews</span>
                        <i class="fa-solid fa-chevron-right text-[10px] opacity-30"></i>
                    </a>

                    <!-- 8. Contact -->
                    <a href="contact.html" class="flex justify-between items-center px-4 py-3 border border-secondary dark:border-white/5 rounded-2xl bg-secondary/10 dark:bg-neutral-900/20 text-sm font-bold text-dark dark:text-white hover:text-primary hover:border-primary/30 transition">
                        <span class="flex items-center gap-2.5"><i class="fa-solid fa-envelope text-primary text-xs w-4"></i> Contact Dispatch</span>
                        <i class="fa-solid fa-chevron-right text-[10px] opacity-30"></i>
                    </a>
                </div>

                <!-- Dividers & Dashboards Section -->
                <div class="pt-4 border-t border-secondary dark:border-white/10 space-y-2">
                    <p class="text-[10px] font-bold text-dark/40 dark:text-white/40 uppercase tracking-widest pl-1 text-left">Client Portals</p>
                    <div class="grid grid-cols-2 gap-2">
                        <a href="dashboard-user.html" class="flex items-center justify-center gap-2 px-3 py-2.5 border border-secondary dark:border-white/5 rounded-xl bg-secondary/5 dark:bg-neutral-950/20 text-xs font-bold text-dark dark:text-white hover:text-primary transition">
                            <i class="fa-solid fa-user text-[10px]"></i> Client Hub
                        </a>
                        <a href="dashboard-admin.html" class="flex items-center justify-center gap-2 px-3 py-2.5 border border-secondary dark:border-white/5 rounded-xl bg-secondary/5 dark:bg-neutral-950/20 text-xs font-bold text-dark dark:text-white hover:text-primary transition">
                            <i class="fa-solid fa-user-shield text-[10px]"></i> Admin Console
                        </a>
                    </div>
                </div>

                <!-- Preferences (Appearance & Text Direction) -->
                <div class="pt-4 border-t border-secondary dark:border-white/10 space-y-2.5">
                    <p class="text-[10px] font-bold text-dark/40 dark:text-white/40 uppercase tracking-widest pl-1 text-left">Preferences</p>
                    
                    <!-- Dark Mode Row -->
                    <div class="flex justify-between items-center bg-secondary/10 dark:bg-white/5 p-3 rounded-xl border border-secondary dark:border-white/5">
                        <span class="text-xs font-bold text-dark dark:text-white flex items-center gap-2"><i class="fa-solid fa-moon text-primary text-xs"></i> Dark Theme</span>
                        <button onclick="toggleDarkMode()" class="w-9 h-9 rounded-lg bg-white dark:bg-neutral-800 hover:bg-primary/20 dark:hover:bg-white/20 transition flex items-center justify-center text-dark dark:text-white shadow-sm border border-secondary dark:border-white/10" title="Toggle Light/Dark Mode">
                            <i class="fa-solid fa-moon dark:hidden text-xs"></i>
                            <i class="fa-solid fa-sun hidden dark:block text-xs"></i>
                        </button>
                    </div>

                    <!-- LTR/RTL Row -->
                    <div id="dirToggleRow" class="flex justify-between items-center bg-secondary/10 dark:bg-white/5 p-3 rounded-xl border border-secondary dark:border-white/5">
                        <span class="text-xs font-bold text-dark dark:text-white flex items-center gap-2"><i class="fa-solid fa-left-right text-primary text-xs"></i> Page Direction</span>
                        <button onclick="toggleDirection()" id="dirToggleBtnDrawer" class="w-9 h-9 rounded-lg bg-white dark:bg-neutral-800 hover:bg-primary/20 dark:hover:bg-white/20 transition flex items-center justify-center text-dark dark:text-white shadow-sm border border-secondary dark:border-white/10 font-black text-[10px]" title="Toggle Text Direction">
                            LTR
                        </button>
                    </div>
                </div>
            </div>

            <!-- Premium Bottom Drawer Footer (Auth buttons & CTAs) -->
            <div class="p-6 border-t border-secondary dark:border-white/10 bg-secondary/10 dark:bg-neutral-900/50 flex flex-col gap-3 shrink-0">
                <!-- Auth actions -->
                <div class="grid grid-cols-2 gap-2">
                    <a href="login.html" class="block w-full text-center bg-white dark:bg-neutral-800 hover:bg-secondary/40 text-dark dark:text-white py-2.5 rounded-xl font-bold transition text-xs border border-secondary dark:border-white/10">Login</a>
                    <a href="register.html" class="block w-full text-center bg-primary hover:bg-dark text-white py-2.5 rounded-xl font-bold shadow hover:shadow-primary/20 transition text-xs">Register</a>
                </div>
                
                <!-- Bottom CTAs: WhatsApp + Phone/Booking -->
                <div class="flex gap-2">
                    <a href="https://wa.me/18005557297" target="_blank" class="flex-1 flex items-center justify-center gap-2 bg-green-500 hover:bg-green-600 text-white py-3 rounded-xl font-bold shadow transition text-xs">
                        <i class="fa-brands fa-whatsapp text-sm"></i> WhatsApp Dispatch
                    </a>
                    <a href="booking.html" class="flex-1 flex items-center justify-center bg-dark dark:bg-primary text-white py-3 rounded-xl font-bold shadow hover:bg-primary dark:hover:bg-dark transition text-xs uppercase tracking-wider">
                        Book Dispatch
                    </a>
                </div>
            </div>
        </div>

        <!-- Backdrop Overlay (Smooth Transition & Blur) -->
        <div id="drawerBackdrop" class="fixed inset-0 bg-dark/20 dark:bg-black/60 backdrop-blur-sm z-40 hidden transition-all duration-500 opacity-0"></div>

        <!-- Embedded Script for Navbar Controls -->
        <script>
            (function() {
                document.addEventListener('DOMContentLoaded', () => {
                    const mobileMenuBtn = document.getElementById('mobileMenuBtn');
                    const closeMenuBtn = document.getElementById('closeMenuBtn');
                    const mobileMenuDrawer = document.getElementById('mobileMenuDrawer');
                    const drawerBackdrop = document.getElementById('drawerBackdrop');

                    if (mobileMenuBtn && closeMenuBtn && mobileMenuDrawer && drawerBackdrop) {
                        const openDrawer = () => {
                            mobileMenuDrawer.classList.add('open');
                            mobileMenuDrawer.classList.remove('translate-y-full', 'md:translate-x-full');
                            mobileMenuDrawer.classList.add('translate-y-0', 'md:translate-x-0');
                            drawerBackdrop.classList.remove('hidden');
                            mobileMenuBtn.classList.add('active');
                            document.body.style.overflow = 'hidden';
                            setTimeout(() => {
                                drawerBackdrop.classList.remove('opacity-0');
                                drawerBackdrop.classList.add('opacity-100');
                            }, 10);
                        };

                        const closeDrawer = () => {
                            mobileMenuDrawer.classList.remove('open');
                            mobileMenuDrawer.classList.remove('translate-y-0', 'md:translate-x-0');
                            mobileMenuDrawer.classList.add('translate-y-full', 'md:translate-x-full');
                            drawerBackdrop.classList.remove('opacity-100');
                            drawerBackdrop.classList.add('opacity-0');
                            mobileMenuBtn.classList.remove('active');
                            document.body.style.overflow = '';
                            setTimeout(() => {
                                drawerBackdrop.classList.add('hidden');
                            }, 500);
                        };

                        // Clear existing simple handlers by cloning elements
                        const newBtn = mobileMenuBtn.cloneNode(true);
                        mobileMenuBtn.parentNode.replaceChild(newBtn, mobileMenuBtn);
                        newBtn.addEventListener('click', (e) => {
                            e.preventDefault();
                            if (mobileMenuDrawer.classList.contains('open')) {
                                closeDrawer();
                            } else {
                                openDrawer();
                            }
                        });

                        const newCloseBtn = closeMenuBtn.cloneNode(true);
                        closeMenuBtn.parentNode.replaceChild(newCloseBtn, closeMenuBtn);
                        newCloseBtn.addEventListener('click', (e) => {
                            e.preventDefault();
                            closeDrawer();
                        });

                        const newBackdrop = drawerBackdrop.cloneNode(true);
                        drawerBackdrop.parentNode.replaceChild(newBackdrop, drawerBackdrop);
                        newBackdrop.addEventListener('click', closeDrawer);

                        // Automatically close mobile menu on transition to desktop view
                        window.addEventListener('resize', () => {
                            if (window.innerWidth >= 1280) {
                                if (mobileMenuDrawer.classList.contains('open')) {
                                    closeDrawer();
                                }
                            }
                        });
                    }

                    // Accordion mobile dropdown toggles
                    const toggles = document.querySelectorAll('.mobile-dropdown-toggle');
                    toggles.forEach(toggle => {
                        toggle.addEventListener('click', (e) => {
                            e.preventDefault();
                            const targetId = toggle.getAttribute('data-target');
                            const submenu = document.getElementById(targetId);
                            const icon = toggle.querySelector('.fa-chevron-down');
                            
                            if (submenu) {
                                const isOpen = !submenu.classList.contains('hidden');
                                if (isOpen) {
                                    submenu.classList.add('hidden');
                                    if (icon) icon.classList.remove('rotate-180');
                                } else {
                                    submenu.classList.remove('hidden');
                                    if (icon) icon.classList.add('rotate-180');
                                }
                            }
                        });
                    });

                    // Update LTR/RTL toggle in Drawer on change
                    const syncDirToggleLabels = () => {
                        const currentDir = document.documentElement.getAttribute('dir') || 'ltr';
                        const drawerToggle = document.getElementById('dirToggleBtnDrawer');
                        if (drawerToggle) {
                            drawerToggle.innerText = currentDir.toUpperCase();
                        }
                    };
                    
                    syncDirToggleLabels();
                    
                    const observer = new MutationObserver(syncDirToggleLabels);

                    // Dynamic Active Menu Link Highlighting
                    const currentPath = window.location.pathname.split('/').pop() || 'index.html';
                    
                    // 1. Highlight standard horizontal nav links
                    const desktopLinks = document.querySelectorAll('nav a');
                    desktopLinks.forEach(link => {
                        const href = link.getAttribute('href');
                        if (href === currentPath) {
                            if (link.closest('.absolute')) {
                                // This is inside a dropdown (Home or Dashboard)
                                link.classList.remove('text-dark', 'dark:text-white');
                                link.classList.add('text-primary', 'font-bold');
                                
                                // Also highlight the parent trigger button of the dropdown
                                const parentGroup = link.closest('.group');
                                if (parentGroup) {
                                    const triggerBtn = parentGroup.querySelector('button');
                                    if (triggerBtn) {
                                        triggerBtn.classList.remove('text-dark', 'dark:text-white');
                                        triggerBtn.classList.add('text-primary', 'font-bold');
                                    }
                                }
                            } else {
                                // Standard top-level horizontal link
                                link.classList.remove('text-dark', 'dark:text-white', 'hover:text-primary');
                                link.classList.add('text-primary', 'font-bold');
                            }
                        }
                    });

                    // 2. Highlight mobile drawer vertical links
                    const drawerLinks = document.querySelectorAll('#mobileMenuDrawer a');
                    drawerLinks.forEach(link => {
                        const href = link.getAttribute('href');
                        if (href === currentPath) {
                            if (link.closest('#drawer-home-menu')) {
                                // Inside a drawer dropdown (like Home sub-channels)
                                link.classList.remove('text-dark/80', 'dark:text-white/80');
                                link.classList.add('text-primary', 'font-bold');
                                
                                // Highlight the accordion trigger
                                const accordionContainer = link.closest('.border');
                                if (accordionContainer) {
                                    const toggle = accordionContainer.querySelector('.mobile-dropdown-toggle');
                                    if (toggle) {
                                        toggle.classList.remove('text-dark', 'dark:text-white');
                                        toggle.classList.add('text-primary');
                                        
                                        // Auto-expand the accordion in mobile drawer
                                        const subMenu = document.getElementById(toggle.getAttribute('data-target'));
                                        if (subMenu) subMenu.classList.remove('hidden');
                                        const icon = toggle.querySelector('.fa-chevron-down');
                                        if (icon) icon.classList.add('rotate-180');
                                    }
                                }
                            } else {
                                // Standard top-level drawer link
                                if (!link.classList.contains('w-full') && !link.classList.contains('flex-1') && !link.href.includes('wa.me')) {
                                    if (link.closest('.grid-cols-2')) {
                                        // This is a dashboard link inside the 2-column grid
                                        link.classList.remove('bg-secondary/5', 'dark:bg-neutral-950/20', 'text-dark', 'dark:text-white');
                                        link.classList.add('border-primary/30', 'bg-primary/10', 'dark:bg-primary/5', 'text-primary');
                                    } else {
                                        // Standard top-level drawer link
                                        link.className = "flex justify-between items-center px-4 py-3 border border-primary/30 rounded-2xl bg-primary/10 dark:bg-primary/5 text-sm font-bold text-primary hover:border-primary/30 transition";
                                    }
                                }
                            }
                        }
                    });
                    observer.observe(document.documentElement, { attributes: true, attributeFilter: ['dir'] });
                });
            })();
        </script>"""

# Premium Slate-Green Footer HTML
PREMIUM_FOOTER = """<!-- Global Slate-Green Footer -->
    <footer class="bg-dark text-white pt-16 pb-10 border-t border-white/10 font-poppins relative z-20">
        <div class="container mx-auto px-6">
            <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-5 gap-10 mb-12 text-center md:text-left">
                <!-- 1. Company Info -->
                <div class="lg:col-span-2 flex flex-col items-center md:items-start">
                    <a href="index.html" class="flex items-center gap-2.5 mb-4 justify-center md:justify-start group shrink-0">
                        <div class="bg-primary text-white w-10 h-10 rounded-xl flex items-center justify-center shadow-lg shadow-primary/20 group-hover:bg-dark transition-all duration-300">
                            <i class="fa-solid fa-paw text-base"></i>
                            <i class="fa-solid fa-van-shuttle text-[9px] -ml-1 mt-2.5"></i>
                        </div>
                        <span class="font-serif font-bold text-2xl tracking-wide text-white">PawSpa</span>
                    </a>
                    <p class="text-white/70 mb-5 text-xs sm:text-sm leading-relaxed font-semibold max-w-sm">The premium luxury mobile pet spa bringing the 5-star cage-free salon experience directly to your driveway coordinates.</p>
                    <!-- Social Media Icons -->
                    <div class="flex space-x-3 justify-center md:justify-start">
                        <a href="#" class="w-9 h-9 rounded-xl bg-white/10 flex items-center justify-center hover:bg-primary hover:scale-105 transition-all duration-300" title="Instagram"><i class="fa-brands fa-instagram text-sm"></i></a>
                        <a href="#" class="w-9 h-9 rounded-xl bg-white/10 flex items-center justify-center hover:bg-primary hover:scale-105 transition-all duration-300" title="Facebook"><i class="fa-brands fa-facebook-f text-sm"></i></a>
                        <a href="#" class="w-9 h-9 rounded-xl bg-white/10 flex items-center justify-center hover:bg-primary hover:scale-105 transition-all duration-300" title="Twitter"><i class="fa-brands fa-twitter text-sm"></i></a>
                    </div>
                </div>

                <!-- 2. Quick Links -->
                <div class="flex flex-col items-center md:items-start">
                    <h4 class="font-bold mb-4 text-primary uppercase tracking-wider text-xs">Quick Links</h4>
                    <ul class="space-y-2 text-xs sm:text-sm text-white/70 font-semibold">
                        <li><a href="index.html" class="hover:text-primary transition-all duration-300">Home</a></li>
                        <li><a href="about.html" class="hover:text-primary transition-all duration-300">About Us</a></li>
                        <li><a href="services.html" class="hover:text-primary transition-all duration-300">Spa Services</a></li>
                        <li><a href="packages.html" class="hover:text-primary transition-all duration-300">Grooming Packages</a></li>
                        <li><a href="booking.html" class="hover:text-primary transition-all duration-300">Book Driveway</a></li>
                    </ul>
                </div>

                <!-- 3. Spa Care -->
                <div class="flex flex-col items-center md:items-start">
                    <h4 class="font-bold mb-4 text-primary uppercase tracking-wider text-xs">Spa Care</h4>
                    <ul class="space-y-2 text-xs sm:text-sm text-white/70 font-semibold">
                        <li><a href="services.html" class="hover:text-primary transition-all duration-300">Precision Cuts</a></li>
                        <li><a href="services.html" class="hover:text-primary transition-all duration-300">Ozone Baths</a></li>
                        <li><a href="services.html" class="hover:text-primary transition-all duration-300">Dermal Wellness</a></li>
                        <li><a href="services.html" class="hover:text-primary transition-all duration-300">Nail & Paw Care</a></li>
                        <li><a href="services.html" class="hover:text-primary transition-all duration-300">Spa Extras</a></li>
                    </ul>
                </div>

                <!-- 4. Contact & Newsletter -->
                <div class="flex flex-col items-center md:items-start">
                    <h4 class="font-bold mb-4 text-primary uppercase tracking-wider text-xs">Contact Dispatch</h4>
                    <p class="text-xs sm:text-sm text-white/70 mb-2 font-semibold"><i class="fa-solid fa-phone mr-1.5 text-primary"></i> (800) 555-PAWS</p>
                    <p class="text-xs sm:text-sm text-white/70 mb-5 font-semibold"><i class="fa-solid fa-envelope mr-1.5 text-primary"></i> support@pawspa.com</p>
                    
                    <h4 class="font-bold mb-3 text-primary uppercase tracking-wider text-[10px]">Newsletter</h4>
                    <div class="flex w-full max-w-xs justify-center md:justify-start">
                        <input type="email" placeholder="Email Address" class="w-full bg-white/10 border-none rounded-l-xl px-3.5 py-2 text-xs text-white placeholder-white/40 focus:outline-none focus:ring-1 focus:ring-primary focus:bg-white/20 transition-all">
                        <button class="bg-primary px-3.5 py-2 rounded-r-xl hover:bg-white hover:text-dark transition-all duration-300" title="Subscribe"><i class="fa-solid fa-paper-plane text-xs"></i></button>
                    </div>
                </div>
            </div>
            
            <!-- Bottom Footer Links -->
            <div class="border-t border-white/10 pt-6 flex flex-col md:flex-row justify-between items-center gap-4 text-[10px] sm:text-xs text-white/50 font-medium text-center md:text-left">
                <p>&copy; 2026 PawSpa Mobile Grooming. All rights reserved.</p>
                <div class="flex flex-wrap justify-center gap-x-4 gap-y-1">
                    <a href="#" class="hover:text-white transition">Privacy Policy</a>
                    <a href="#" class="hover:text-white transition">Terms & Conditions</a>
                    <a href="#" class="hover:text-white transition">Sitemap</a>
                </div>
            </div>
        </div>
    </footer>"""

def process_file(filepath):
    import re
    print(f"Processing: {filepath}")
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    # Pre-cleanup: Strip any extra/pre-existing mobile menu drawers, backdrops, and associated navbar scripts to avoid duplicates
    drawer_comment_pattern = r'<!-- Mobile & Tablet Off-Canvas Drawer Menu.*?<\/script>'
    content = re.sub(drawer_comment_pattern, '', content, flags=re.DOTALL)
    
    drawer_id_pattern = r'<div id="mobileMenuDrawer".*?<\/script>'
    content = re.sub(drawer_id_pattern, '', content, flags=re.DOTALL)
    
    content = re.sub(r'<!-- Backdrop Overlay.*?<\/div>', '', content, flags=re.DOTALL)
    content = re.sub(r'<div id="drawerBackdrop".*?<\/div>', '', content, flags=re.DOTALL)

    filename = filepath.split('\\')[-1].split('/')[-1]

    # 1. Favicon Replacement
    # We look for "Logo Favicon Fixed" block or standard favicons
    favicon_marker = "<!-- Logo Favicon Fixed -->"
    start_idx = content.find(favicon_marker)
    if start_idx != -1:
        # Find the end of the next tag closing >
        link_start = content.find('<link', start_idx)
        if link_start != -1:
            link_end = content.find('>', link_start)
            if link_end != -1:
                link_end += 1
                new_fav = """<!-- Global Favicon System -->
    <link rel="shortcut icon" href="favicon.ico" type="image/x-icon">
    <link rel="icon" type="image/png" sizes="16x16" href="favicon-16x16.png">
    <link rel="icon" type="image/png" sizes="32x32" href="favicon-32x32.png">
    <link rel="apple-touch-icon" sizes="180x180" href="apple-touch-icon.png">"""
                content = content[:start_idx] + new_fav + content[link_end:]
    else:
        # If there's already a Global Favicon System, let's leave it, otherwise let's insert it before </head>
        if "Global Favicon System" not in content and "favicon.ico" not in content:
            head_idx = content.find('</head>')
            if head_idx != -1:
                new_fav = """    <!-- Global Favicon System -->
    <link rel="shortcut icon" href="favicon.ico" type="image/x-icon">
    <link rel="icon" type="image/png" sizes="16x16" href="favicon-16x16.png">
    <link rel="icon" type="image/png" sizes="32x32" href="favicon-32x32.png">
    <link rel="apple-touch-icon" sizes="180x180" href="apple-touch-icon.png">
"""
                content = content[:head_idx] + new_fav + content[head_idx:]

    # 2. Hamburger Animation CSS Injection
    css_to_inject = """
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
"""
    if "Premium Hamburger Animation" not in content:
        style_idx = content.find('</style>')
        if style_idx != -1:
            content = content[:style_idx] + css_to_inject + content[style_idx:]
        else:
            head_idx = content.find('</head>')
            if head_idx != -1:
                content = content[:head_idx] + f"<style>{css_to_inject}</style>\n" + content[head_idx:]

    filename = os.path.basename(filepath)
    
    # Force LTR alignment lock for authentication-related pages on load
    if filename in ["login.html", "register.html", "forgot-password.html"]:
        # 1. Override the direction getter in the head script immediately to lock it to LTR
        content = re.sub(
            r"const direction\s*=\s*localStorage\.getItem\('dir'\)\s*\|\|\s*'ltr';\s*document\.documentElement\.setAttribute\('dir',\s*direction\);",
            "// Automatically force LTR layout for optimal form alignment\n            document.documentElement.setAttribute('dir', 'ltr');",
            content
        )
        
        # 2. Inject CSS styles to hide all direction toggles throughout the page and mobile drawer
        hiding_css = """
        /* Force hiding of direction toggle controls for LTR-only pages */
        #dirToggleBtn, #dirToggleRow, #dirToggleBtnDrawer {
            display: none !important;
        }
"""
        if "Force hiding of direction toggle controls" not in content:
            style_idx = content.find('</style>')
            if style_idx != -1:
                content = content[:style_idx] + hiding_css + content[style_idx:]
    
    # Force LTR alignment lock for authentication-related pages on load
    if filename in ["login.html", "register.html", "forgot-password.html"]:
        # 1. Override the direction getter in the head script immediately to lock it to LTR
        content = re.sub(
            r"const direction\s*=\s*localStorage\.getItem\('dir'\)\s*\|\|\s*'ltr';\s*document\.documentElement\.setAttribute\('dir',\s*direction\);",
            "// Automatically force LTR layout for optimal form alignment\n            document.documentElement.setAttribute('dir', 'ltr');",
            content
        )
        
        # 2. Inject CSS styles to hide all direction toggles throughout the page and mobile drawer
        hiding_css = """
        /* Force hiding of direction toggle controls for LTR-only pages */
        #dirToggleBtn, #dirToggleRow, #dirToggleBtnDrawer {
            display: none !important;
        }
"""
        if "Force hiding of direction toggle controls" not in content:
            style_idx = content.find('</style>')
            if style_idx != -1:
                content = content[:style_idx] + hiding_css + content[style_idx:]

    # 3. Handle dashboard files
    if filename in ["dashboard-admin.html", "dashboard-user.html"]:
        # Standardize the sidebar logo header
        # Let's find "Logo Header" marker
        sidebar_logo_start = content.find('<!-- Logo Header -->')
        if sidebar_logo_start != -1:
            # We want to replace the <a>...</a> link with identical logo
            a_start = content.find('<a href="index.html"', sidebar_logo_start)
            if a_start != -1:
                a_end = content.find('</a>', a_start)
                if a_end != -1:
                    a_end += 4
                    content = content[:a_start] + PREMIUM_LOGO_NAV + content[a_end:]
        
        # In dashboards, we also have dirToggleBtn LTR/RTL labeled. Let's make sure it handles initial sync.
        # Clean sync LTR / RTL labels logic in script
        script_sync_code = """
        // Keep LTR/RTL button labels synchronized on startup
        document.addEventListener('DOMContentLoaded', () => {
            const currentDir = document.documentElement.getAttribute('dir') || 'ltr';
            const btns = document.querySelectorAll('#dirToggleBtn');
            btns.forEach(btn => {
                btn.innerText = currentDir.toUpperCase();
            });
        });
        """
        if "Keep LTR/RTL button labels synchronized" not in content:
            script_end = content.rfind('</script>')
            if script_end != -1:
                content = content[:script_end] + script_sync_code + content[script_end:]

    # 4. Handle auth files (login.html, register.html)
    elif filename in ["login.html", "register.html"]:
        # Skip processing to preserve custom navbar-free page layout
        pass
                    
    # 5. Handle standard pages
    else:
        # Standard navbar replacement
        nav_marker = '<!-- Global Sticky Glassmorphism Navbar -->'
        nav_start = content.find(nav_marker)
        if nav_start == -1:
            nav_start = content.find('<nav class="sticky top-0')
        
        if nav_start != -1:
            nav_end = content.find('</nav>', nav_start)
            if nav_end != -1:
                nav_end += len('</nav>')
                content = content[:nav_start] + PREMIUM_NAVBAR + content[nav_end:]
        
        # Standard footer replacement
        footer_marker = '<!-- Global Slate-Green Footer -->'
        footer_start = content.find(footer_marker)
        if footer_start == -1:
            footer_start = content.find('<footer')
            
        if footer_start != -1:
            footer_end = content.find('</footer>', footer_start)
            if footer_end != -1:
                footer_end += len('</footer>')
                content = content[:footer_start] + PREMIUM_FOOTER + content[footer_end:]

    # 6. Dynamic active page highlighting is now handled via runtime JavaScript inside the navbar script template.

    # Clean up stray SVG favicon garbage and corrupted tags left by previous executions
    import re
    content = re.sub(r"<path fill='%23D4A373'.*?</svg>\">", "", content)
    content = content.replace('apple-touch-icon.png">">', 'apple-touch-icon.png">')
    content = content.replace('apple-touch-icon.png">b', 'apple-touch-icon.png">')
    content = content.replace('</a>b', '</a>')

    # Clean up conflicting bottom script under <!-- Universal Scripts -->
    universal_marker = "<!-- Universal Scripts -->"
    universal_start = content.find(universal_marker)
    if universal_start != -1:
        script_end = content.find("</script>", universal_start)
        if script_end != -1:
            script_end += len("</script>")
            clean_universal_script = """<!-- Universal Scripts -->
    <script>
        const toggleDarkMode = () => {
            if (document.documentElement.classList.contains('dark')) {
                document.documentElement.classList.remove('dark');
                localStorage.setItem('theme', 'light');
            } else {
                document.documentElement.classList.add('dark');
                localStorage.setItem('theme', 'dark');
            }
        };

        const toggleDirection = () => {
            const currentDir = document.documentElement.getAttribute('dir') || 'ltr';
            const newDir = currentDir === 'ltr' ? 'rtl' : 'ltr';
            document.documentElement.setAttribute('dir', newDir);
            localStorage.setItem('dir', newDir);
            updateDirToggleLabels();
        };

        const updateDirToggleLabels = () => {
            const currentDir = document.documentElement.getAttribute('dir') || 'ltr';
            const btns = document.querySelectorAll('#dirToggleBtn, #dirToggleBtnDrawer');
            btns.forEach(btn => {
                btn.innerText = currentDir.toUpperCase();
            });
        };

        document.addEventListener('DOMContentLoaded', () => {
            updateDirToggleLabels();
        });
    </script>"""
            content = content[:universal_start] + clean_universal_script + content[script_end:]

    # Write processed content back to file
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f"Successfully processed: {filepath}")

# All 16 HTML pages to refine
html_files = [
    "404.html",
    "about.html",
    "blog.html",
    "booking.html",
    "contact.html",
    "dashboard-admin.html",
    "dashboard-user.html",
    "forgot-password.html",
    "gallery.html",
    "home2.html",
    "index.html",
    "packages.html",
    "services.html",
    "testimonials.html"
]

for filename in html_files:
    if os.path.exists(filename):
        process_file(filename)
    else:
        print(f"Skipping missing file: {filename}")

print("Navigation refinement complete across all files!")