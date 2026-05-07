// Create Rain Drops
function createRain() {
    const rainContainer = document.getElementById('rain');
    const numDrops = 150;

    for (let i = 0; i < numDrops; i++) {
        const drop = document.createElement('div');
        drop.className = 'raindrop';
        drop.style.left = Math.random() * 100 + '%';
        drop.style.animationDuration = (Math.random() * 0.5 + 0.5) + 's';
        drop.style.animationDelay = Math.random() * 2 + 's';
        drop.style.opacity = Math.random() * 0.5 + 0.3;
        rainContainer.appendChild(drop);
    }
}

createRain();

// Lightning Effect every 5 minutes (300000 ms)
function triggerLightning() {
    const lightning = document.getElementById('lightning');

    // Flash effect
    lightning.classList.add('lightning-flash');

    setTimeout(() => {
        lightning.classList.remove('lightning-flash');
    }, 100);

    setTimeout(() => {
        lightning.classList.add('lightning-flash');
    }, 200);

    setTimeout(() => {
        lightning.classList.remove('lightning-flash');
    }, 300);

    // Schedule next lightning
    setTimeout(triggerLightning, 300000); // 5 minutes
}

// Start lightning after 5 minutes from page load
setTimeout(triggerLightning, 300000);

// Statistics Counter Animation
function animateStats() {
    const statNumbers = document.querySelectorAll('.stat-number');

    const observer = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                const target = entry.target;
                const finalValue = parseInt(target.getAttribute('data-target'));
                const duration = 2000; // 2 seconds
                const step = finalValue / (duration / 16); // 60fps
                let current = 0;

                const timer = setInterval(() => {
                    current += step;
                    if (current >= finalValue) {
                        target.textContent = finalValue.toLocaleString();
                        clearInterval(timer);
                    } else {
                        target.textContent = Math.floor(current).toLocaleString();
                    }
                }, 16);

                observer.unobserve(target);
            }
        });
    }, { threshold: 0.5 });

    statNumbers.forEach(stat => {
        observer.observe(stat);
    });
}

// Initialize stats animation when page loads
window.addEventListener('load', animateStats);

// Smooth scrolling for navigation links
document.querySelectorAll('nav a').forEach(anchor => {
    anchor.addEventListener('click', function(e) {
        e.preventDefault();
        const targetId = this.getAttribute('href');
        const targetSection = document.querySelector(targetId);
        if (targetSection) {
            targetSection.scrollIntoView({
                behavior: 'smooth',
                block: 'start'
            });
        }
    });
});

// Add floating animation to book cards
document.querySelectorAll('.book-card').forEach((card, index) => {
    card.style.animationDelay = (index * 0.1) + 's';
});
