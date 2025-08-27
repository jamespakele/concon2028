// Hawaii ConCon Platform - Main JavaScript

document.addEventListener('DOMContentLoaded', function() {
    // Initialize theme on page load
    initializeTheme();
    
    // Initialize FAQ accordion
    initializeFAQ();
    
    // Initialize mobile navigation
    initializeMobileNav();
    
    // Initialize theme toggle
    initializeThemeToggle();
    
    // Initialize smooth scrolling
    initializeSmoothScrolling();
    
    // Initialize active navigation states
    initializeActiveNavigation();
    
    // Initialize scroll effects
    initializeScrollEffects();
    
    // Initialize accessibility features
    initializeAccessibility();
    
    // Initialize performance monitoring
    initializePerformanceMonitoring();
});

// Theme Management
function initializeTheme() {
    const savedTheme = localStorage.getItem('theme');
    const prefersDark = window.matchMedia('(prefers-color-scheme: dark)').matches;
    
    const theme = savedTheme || (prefersDark ? 'dark' : 'light');
    setTheme(theme);
    
    // Listen for system theme changes
    window.matchMedia('(prefers-color-scheme: dark)').addEventListener('change', function(e) {
        if (!localStorage.getItem('theme')) {
            setTheme(e.matches ? 'dark' : 'light');
        }
    });
}

function setTheme(theme) {
    document.documentElement.setAttribute('data-theme', theme);
    localStorage.setItem('theme', theme);
    
    // Update theme toggle button
    const themeToggle = document.querySelector('.theme-toggle');
    if (themeToggle) {
        const icon = themeToggle.querySelector('i') || themeToggle;
        if (theme === 'dark') {
            icon.innerHTML = '<i class="fas fa-sun"></i>';
            themeToggle.setAttribute('aria-label', 'Switch to light mode');
        } else {
            icon.innerHTML = '<i class="fas fa-moon"></i>';
            themeToggle.setAttribute('aria-label', 'Switch to dark mode');
        }
    }
}

function initializeThemeToggle() {
    const themeToggle = document.querySelector('.theme-toggle');
    if (themeToggle) {
        themeToggle.addEventListener('click', function() {
            const currentTheme = document.documentElement.getAttribute('data-theme');
            const newTheme = currentTheme === 'dark' ? 'light' : 'dark';
            setTheme(newTheme);
        });
    }
}

// FAQ Accordion
function initializeFAQ() {
    const faqQuestions = document.querySelectorAll('.faq-question');
    
    faqQuestions.forEach(question => {
        question.addEventListener('click', function() {
            const faqItem = this.closest('.faq-item');
            const answer = faqItem.querySelector('.faq-answer');
            const isExpanded = this.getAttribute('aria-expanded') === 'true';
            
            // Close all other FAQ items
            faqQuestions.forEach(otherQuestion => {
                if (otherQuestion !== this) {
                    otherQuestion.setAttribute('aria-expanded', 'false');
                    const otherAnswer = otherQuestion.closest('.faq-item').querySelector('.faq-answer');
                    otherAnswer.classList.remove('show');
                }
            });
            
            // Toggle current FAQ item
            this.setAttribute('aria-expanded', !isExpanded);
            answer.classList.toggle('show', !isExpanded);
        });
        
        // Initialize ARIA attributes
        question.setAttribute('aria-expanded', 'false');
        const answerId = 'faq-answer-' + Math.random().toString(36).substr(2, 9);
        const answer = question.closest('.faq-item').querySelector('.faq-answer');
        answer.id = answerId;
        question.setAttribute('aria-controls', answerId);
    });
}

// Mobile Navigation
function initializeMobileNav() {
    const mobileToggle = document.querySelector('.mobile-nav-toggle');
    const mobileMenu = document.querySelector('.mobile-nav-menu');
    const mobileLinks = document.querySelectorAll('.mobile-nav-menu a');
    
    if (mobileToggle && mobileMenu) {
        // Enhanced toggle with animation state management
        mobileToggle.addEventListener('click', function() {
            const isOpen = mobileMenu.classList.contains('show');
            
            // Toggle menu state
            mobileMenu.classList.toggle('show', !isOpen);
            mobileToggle.setAttribute('aria-expanded', !isOpen);
            mobileToggle.classList.toggle('active', !isOpen);
            
            // Update icon with smoother transition
            const icon = mobileToggle.querySelector('i') || mobileToggle;
            if (!isOpen) {
                mobileToggle.classList.add('opening');
                setTimeout(() => {
                    icon.innerHTML = '<i class="fas fa-times"></i>';
                    mobileToggle.classList.remove('opening');
                }, 150);
            } else {
                mobileToggle.classList.add('closing');
                setTimeout(() => {
                    icon.innerHTML = '<i class="fas fa-bars"></i>';
                    mobileToggle.classList.remove('closing');
                }, 150);
            }
            
            // Animate menu items in sequence
            if (!isOpen) {
                mobileLinks.forEach((link, index) => {
                    link.style.transitionDelay = `${index * 50}ms`;
                    link.classList.add('animate-in');
                });
            } else {
                mobileLinks.forEach(link => {
                    link.style.transitionDelay = '0ms';
                    link.classList.remove('animate-in');
                });
            }
        });
        
        // Close menu when clicking on a link
        mobileLinks.forEach(link => {
            link.addEventListener('click', function() {
                mobileMenu.classList.remove('show');
                mobileToggle.setAttribute('aria-expanded', 'false');
                mobileToggle.classList.remove('active');
                const icon = mobileToggle.querySelector('i') || mobileToggle;
                icon.innerHTML = '<i class="fas fa-bars"></i>';
                
                mobileLinks.forEach(link => {
                    link.style.transitionDelay = '0ms';
                    link.classList.remove('animate-in');
                });
            });
        });
        
        // Enhanced outside click detection
        document.addEventListener('click', function(event) {
            if (!mobileToggle.contains(event.target) && !mobileMenu.contains(event.target)) {
                const isOpen = mobileMenu.classList.contains('show');
                if (isOpen) {
                    mobileMenu.classList.remove('show');
                    mobileToggle.setAttribute('aria-expanded', 'false');
                    mobileToggle.classList.remove('active');
                    const icon = mobileToggle.querySelector('i') || mobileToggle;
                    icon.innerHTML = '<i class="fas fa-bars"></i>';
                    
                    mobileLinks.forEach(link => {
                        link.style.transitionDelay = '0ms';
                        link.classList.remove('animate-in');
                    });
                }
            }
        });
        
        // Enhanced resize handler with debouncing
        let resizeTimeout;
        window.addEventListener('resize', function() {
            clearTimeout(resizeTimeout);
            resizeTimeout = setTimeout(() => {
                if (window.innerWidth > 767) {
                    mobileMenu.classList.remove('show');
                    mobileToggle.setAttribute('aria-expanded', 'false');
                    mobileToggle.classList.remove('active');
                    const icon = mobileToggle.querySelector('i') || mobileToggle;
                    icon.innerHTML = '<i class="fas fa-bars"></i>';
                    
                    mobileLinks.forEach(link => {
                        link.style.transitionDelay = '0ms';
                        link.classList.remove('animate-in');
                    });
                }
            }, 250);
        });
    }
}

// Smooth scrolling for anchor links
function initializeSmoothScrolling() {
    const anchorLinks = document.querySelectorAll('a[href^="#"]');
    
    anchorLinks.forEach(link => {
        link.addEventListener('click', function(e) {
            const href = this.getAttribute('href');
            if (href === '#') return;
            
            const target = document.querySelector(href);
            if (target) {
                e.preventDefault();
                
                const navHeight = document.querySelector('.main-nav')?.offsetHeight || 0;
                const targetPosition = target.offsetTop - navHeight - 20;
                
                window.scrollTo({
                    top: targetPosition,
                    behavior: 'smooth'
                });
                
                // Update focus for accessibility
                target.setAttribute('tabindex', '-1');
                target.focus();
            }
        });
    });
}

// Contact form handling (if contact forms are added later)
function initializeContactForm() {
    const contactForm = document.querySelector('.contact-form');
    
    if (contactForm) {
        contactForm.addEventListener('submit', function(e) {
            e.preventDefault();
            
            // Basic form validation
            const formData = new FormData(this);
            const email = formData.get('email');
            const message = formData.get('message');
            
            if (!email || !message) {
                showNotification('Please fill in all required fields.', 'error');
                return;
            }
            
            if (!isValidEmail(email)) {
                showNotification('Please enter a valid email address.', 'error');
                return;
            }
            
            // Here you would typically send the form data to your backend
            showNotification('Thank you for your message! We\'ll get back to you soon.', 'success');
            this.reset();
        });
    }
}

// Utility functions
function isValidEmail(email) {
    const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    return emailRegex.test(email);
}

function showNotification(message, type = 'info') {
    // Create notification element
    const notification = document.createElement('div');
    notification.className = `notification notification-${type}`;
    notification.style.cssText = `
        position: fixed;
        top: 20px;
        right: 20px;
        padding: 1rem 1.5rem;
        background: ${type === 'error' ? 'var(--coral-red)' : 'var(--land-green)'};
        color: white;
        border-radius: var(--border-radius);
        box-shadow: 0 4px 12px var(--shadow-color);
        z-index: 1000;
        transform: translateX(100%);
        transition: transform 0.3s ease;
    `;
    notification.textContent = message;
    
    // Add to page
    document.body.appendChild(notification);
    
    // Animate in
    setTimeout(() => {
        notification.style.transform = 'translateX(0)';
    }, 100);
    
    // Remove after 5 seconds
    setTimeout(() => {
        notification.style.transform = 'translateX(100%)';
        setTimeout(() => {
            notification.remove();
        }, 300);
    }, 5000);
}

// Lazy loading for images (if needed)
function initializeLazyLoading() {
    if ('IntersectionObserver' in window) {
        const imageObserver = new IntersectionObserver((entries, observer) => {
            entries.forEach(entry => {
                if (entry.isIntersecting) {
                    const img = entry.target;
                    img.src = img.dataset.src;
                    img.classList.remove('lazy');
                    observer.unobserve(img);
                }
            });
        });
        
        document.querySelectorAll('img[data-src]').forEach(img => {
            imageObserver.observe(img);
        });
    }
}

// Analytics (placeholder for Google Analytics or similar)
function initializeAnalytics() {
    // This would typically initialize your analytics tracking
    // For example, Google Analytics, Plausible, or other analytics platforms
    
    // Track page views
    if (typeof gtag !== 'undefined') {
        gtag('config', 'GA_MEASUREMENT_ID', {
            page_title: document.title,
            page_location: window.location.href
        });
    }
}

// Accessibility enhancements
function initializeAccessibility() {
    // Enhanced keyboard navigation
    const focusableElements = 'button, [href], input, select, textarea, [tabindex]:not([tabindex="-1"])';
    
    // Skip to content link
    const skipLink = document.createElement('a');
    skipLink.href = '#main-content';
    skipLink.textContent = 'Skip to main content';
    skipLink.className = 'skip-link sr-only-until-focus';
    skipLink.style.cssText = `
        position: absolute;
        top: -40px;
        left: 6px;
        background: var(--ocean-blue);
        color: white;
        padding: 8px;
        text-decoration: none;
        border-radius: 4px;
        z-index: 1001;
        transition: top 0.3s;
    `;
    skipLink.addEventListener('focus', () => skipLink.style.top = '6px');
    skipLink.addEventListener('blur', () => skipLink.style.top = '-40px');
    document.body.insertBefore(skipLink, document.body.firstChild);
    
    // Enhanced focus management for modals and dropdowns
    document.addEventListener('keydown', function(e) {
        // Escape key handling for mobile menu
        if (e.key === 'Escape') {
            const mobileMenu = document.querySelector('.mobile-nav-menu');
            const mobileToggle = document.querySelector('.mobile-nav-toggle');
            
            if (mobileMenu && mobileMenu.classList.contains('show')) {
                mobileMenu.classList.remove('show');
                mobileToggle.setAttribute('aria-expanded', 'false');
                mobileToggle.focus();
            }
        }
        
        // Enhanced tab navigation for FAQ
        if (e.key === 'Tab') {
            const activeElement = document.activeElement;
            if (activeElement.classList.contains('faq-question')) {
                // Allow natural tab flow through FAQ questions
                return;
            }
        }
    });
    
    // Announce page changes to screen readers
    const announcePageChange = (message) => {
        const announcement = document.createElement('div');
        announcement.setAttribute('aria-live', 'polite');
        announcement.setAttribute('aria-atomic', 'true');
        announcement.classList.add('sr-only');
        announcement.textContent = message;
        document.body.appendChild(announcement);
        
        setTimeout(() => {
            document.body.removeChild(announcement);
        }, 1000);
    };
    
    // Announce when sections come into view
    window.addEventListener('hashchange', () => {
        const target = document.querySelector(window.location.hash);
        if (target) {
            const heading = target.querySelector('h2, h3, h4');
            if (heading) {
                announcePageChange(`Navigated to ${heading.textContent}`);
            }
        }
    });
}

// Performance monitoring
function initializePerformanceMonitoring() {
    // Basic performance metrics tracking
    if ('performance' in window) {
        window.addEventListener('load', () => {
            // Log page load performance
            const perfData = performance.timing;
            const pageLoadTime = perfData.loadEventEnd - perfData.navigationStart;
            const domReadyTime = perfData.domContentLoadedEventEnd - perfData.navigationStart;
            
            console.log('Page Performance:', {
                'Page Load Time': pageLoadTime + 'ms',
                'DOM Ready Time': domReadyTime + 'ms',
                'DNS Lookup': (perfData.domainLookupEnd - perfData.domainLookupStart) + 'ms'
            });
            
            // Track resource loading times
            if ('getEntriesByType' in performance) {
                const resources = performance.getEntriesByType('resource');
                const slowResources = resources.filter(resource => resource.duration > 1000);
                
                if (slowResources.length > 0) {
                    console.warn('Slow loading resources detected:', slowResources);
                }
            }
        });
    }
    
    // Monitor scroll performance
    let scrollCount = 0;
    let lastScrollTime = performance.now();
    
    window.addEventListener('scroll', () => {
        scrollCount++;
        const currentTime = performance.now();
        
        if (currentTime - lastScrollTime > 5000) { // Every 5 seconds
            const scrollRate = scrollCount / ((currentTime - lastScrollTime) / 1000);
            if (scrollRate > 60) { // More than 60 scroll events per second indicates potential performance issues
                console.warn('High scroll event rate detected:', scrollRate + ' events/sec');
            }
            scrollCount = 0;
            lastScrollTime = currentTime;
        }
    }, { passive: true });
}

// Active navigation states
function initializeActiveNavigation() {
    const navLinks = document.querySelectorAll('.nav-links a, .mobile-nav-menu a');
    const sections = document.querySelectorAll('section[id], div[id]');
    
    function updateActiveStates() {
        let current = '';
        const scrollPosition = window.scrollY + 100;
        
        sections.forEach(section => {
            const sectionTop = section.offsetTop;
            const sectionHeight = section.offsetHeight;
            const sectionId = section.getAttribute('id');
            
            if (scrollPosition >= sectionTop && scrollPosition < sectionTop + sectionHeight && sectionId) {
                current = sectionId;
            }
        });
        
        navLinks.forEach(link => {
            link.classList.remove('active');
            const href = link.getAttribute('href');
            if (href && href.includes('#' + current)) {
                link.classList.add('active');
            }
        });
    }
    
    // Update on scroll
    window.addEventListener('scroll', updateActiveStates);
    
    // Update on page load
    updateActiveStates();
}

// Scroll effects
function initializeScrollEffects() {
    const nav = document.querySelector('.main-nav');
    const heroSection = document.querySelector('.hero-section');
    const sections = document.querySelectorAll('section[id], .content-section[id]');
    const cards = document.querySelectorAll('.info-card, .faq-item');
    
    let lastScrollTop = 0;
    let scrollTimeout;
    
    function handleScroll() {
        const scrollTop = window.pageYOffset || document.documentElement.scrollTop;
        const windowHeight = window.innerHeight;
        
        // Navigation scroll effects
        if (scrollTop > 50) {
            nav.classList.add('scrolled');
        } else {
            nav.classList.remove('scrolled');
        }
        
        // Hide/show nav on scroll direction (mobile optimization)
        if (window.innerWidth <= 767) {
            if (scrollTop > lastScrollTop && scrollTop > 100) {
                nav.classList.add('nav-hidden');
            } else {
                nav.classList.remove('nav-hidden');
            }
        }
        
        // Hero parallax effect
        if (heroSection) {
            const heroOffset = scrollTop * 0.5;
            heroSection.style.transform = `translateY(${heroOffset}px)`;
        }
        
        // Section fade-in animation
        sections.forEach(section => {
            const sectionTop = section.offsetTop;
            const sectionHeight = section.offsetHeight;
            const sectionMiddle = sectionTop + (sectionHeight / 2);
            
            if (scrollTop + windowHeight > sectionTop + 100) {
                section.classList.add('visible');
            }
        });
        
        // Card stagger animations
        cards.forEach((card, index) => {
            const cardTop = card.offsetTop;
            if (scrollTop + windowHeight > cardTop + 50) {
                setTimeout(() => {
                    card.classList.add('animate-in');
                }, index * 100);
            }
        });
        
        lastScrollTop = scrollTop <= 0 ? 0 : scrollTop;
        
        // Clear timeout and set new one for scroll end detection
        clearTimeout(scrollTimeout);
        scrollTimeout = setTimeout(() => {
            nav.classList.remove('nav-hidden');
        }, 150);
    }
    
    // Initialize intersection observer for better performance
    if ('IntersectionObserver' in window) {
        const observerOptions = {
            threshold: 0.1,
            rootMargin: '50px'
        };
        
        const observer = new IntersectionObserver((entries) => {
            entries.forEach(entry => {
                if (entry.isIntersecting) {
                    entry.target.classList.add('visible');
                }
            });
        }, observerOptions);
        
        sections.forEach(section => observer.observe(section));
        cards.forEach(card => observer.observe(card));
    }
    
    // Throttled scroll listener for performance
    let ticking = false;
    window.addEventListener('scroll', function() {
        if (!ticking) {
            requestAnimationFrame(function() {
                handleScroll();
                ticking = false;
            });
            ticking = true;
        }
    });
}

// Error handling
window.addEventListener('error', function(e) {
    console.error('JavaScript error:', e.error);
    // Here you could send error reports to your error tracking service
});

// Service worker registration (if you want to make this a PWA later)
function registerServiceWorker() {
    if ('serviceWorker' in navigator) {
        window.addEventListener('load', function() {
            navigator.serviceWorker.register('/sw.js')
                .then(function(registration) {
                    console.log('SW registered: ', registration);
                })
                .catch(function(registrationError) {
                    console.log('SW registration failed: ', registrationError);
                });
        });
    }
}