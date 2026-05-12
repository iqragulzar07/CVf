(function() {
    const parentDoc = window.parent.document;
    const parentWin = window.parent;

    function initPortfolioEffects() {
        console.log("Initializing Enhanced Portfolio Background...");

        // --- Neural Network Background ---
        let canvas = parentDoc.getElementById('bg-canvas');
        if (!canvas) {
            canvas = parentDoc.createElement('canvas');
            canvas.id = 'bg-canvas';
            // Set styles directly to ensure it's in the background
            canvas.style.position = 'fixed';
            canvas.style.top = '0';
            canvas.style.left = '0';
            canvas.style.width = '100vw';
            canvas.style.height = '100vh';
            canvas.style.zIndex = '-1'; // Place it just behind the content
            canvas.style.pointerEvents = 'none';
            canvas.style.background = '#050a12'; // Set the dark background here
            parentDoc.body.prepend(canvas);
        }

        const ctx = canvas.getContext('2d');
        let particles = [];
        const particleCount = 100;
        const connectionDistance = 150;
        const mouse = { x: null, y: null, radius: 200 };

        function resizeCanvas() {
            canvas.width = parentWin.innerWidth;
            canvas.height = parentWin.innerHeight;
            console.log(`Canvas fixed to: ${canvas.width}x${canvas.height}`);
        }

        parentWin.addEventListener('resize', resizeCanvas);
        parentDoc.addEventListener('mousemove', (e) => {
            mouse.x = e.clientX;
            mouse.y = e.clientY;
        });

        class Particle {
            constructor() {
                this.init();
            }

            init() {
                this.x = Math.random() * canvas.width;
                this.y = Math.random() * canvas.height;
                this.vx = (Math.random() - 0.5) * 0.8;
                this.vy = (Math.random() - 0.5) * 0.8;
                this.size = Math.random() * 2 + 1;
            }

            update() {
                this.x += this.vx;
                this.y += this.vy;

                if (this.x < 0) this.x = canvas.width;
                if (this.x > canvas.width) this.x = 0;
                if (this.y < 0) this.y = canvas.height;
                if (this.y > canvas.height) this.y = 0;
            }

            draw() {
                ctx.beginPath();
                ctx.arc(this.x, this.y, this.size, 0, Math.PI * 2);
                ctx.fillStyle = 'rgba(0, 210, 255, 0.8)';
                ctx.fill();
            }
        }

        function animate() {
            ctx.clearRect(0, 0, canvas.width, canvas.height);
            
            // Fill background color
            ctx.fillStyle = '#050a12';
            ctx.fillRect(0, 0, canvas.width, canvas.height);

            for (let i = 0; i < particles.length; i++) {
                particles[i].update();
                particles[i].draw();

                for (let j = i + 1; j < particles.length; j++) {
                    const dx = particles[i].x - particles[j].x;
                    const dy = particles[i].y - particles[j].y;
                    const dist = Math.sqrt(dx * dx + dy * dy);

                    if (dist < connectionDistance) {
                        ctx.beginPath();
                        ctx.strokeStyle = `rgba(0, 210, 255, ${0.5 * (1 - dist / connectionDistance)})`;
                        ctx.lineWidth = 0.8;
                        ctx.moveTo(particles[i].x, particles[i].y);
                        ctx.lineTo(particles[j].x, particles[j].y);
                        ctx.stroke();
                    }
                }

                if (mouse.x !== null) {
                    const mdx = particles[i].x - mouse.x;
                    const mdy = particles[i].y - mouse.y;
                    const mdist = Math.sqrt(mdx * mdx + mdy * mdy);
                    if (mdist < mouse.radius) {
                        ctx.beginPath();
                        ctx.strokeStyle = `rgba(0, 210, 255, ${0.7 * (1 - mdist / mouse.radius)})`;
                        ctx.lineWidth = 1.2;
                        ctx.moveTo(particles[i].x, particles[i].y);
                        ctx.lineTo(mouse.x, mouse.y);
                        ctx.stroke();
                    }
                }
            }
            requestAnimationFrame(animate);
        }

        resizeCanvas();
        particles = [];
        for (let i = 0; i < particleCount; i++) {
            particles.push(new Particle());
        }
        animate();

        // --- Smooth Scrolling & Other Interactions ---
        parentDoc.addEventListener('click', function(e) {
            let targetLink = e.target.closest('a');
            if(targetLink) {
                let href = targetLink.getAttribute('href');
                if(href === '#contact') {
                    e.preventDefault();
                    const headers = Array.from(parentDoc.querySelectorAll('h2.section-title'));
                    const contactSection = headers.find(h => h.textContent.includes('Get In Touch'));
                    if(contactSection) {
                        contactSection.scrollIntoView({behavior: 'smooth'});
                    }
                }
            }
        });

        parentDoc.addEventListener('mousemove', function(e) {
            const glow = parentDoc.querySelector('.mouse-glow');
            if(glow) {
                glow.style.left = e.clientX + 'px';
                glow.style.top = e.clientY + 'px';
                glow.style.opacity = '1';
            }
        });
        
        parentDoc.addEventListener('mouseleave', function() {
            const glow = parentDoc.querySelector('.mouse-glow');
            if(glow) glow.style.opacity = '0';
        });
    }

    if (parentDoc.readyState === 'complete' || parentDoc.readyState === 'interactive') {
        initPortfolioEffects();
    } else {
        parentWin.addEventListener('load', initPortfolioEffects);
    }
})();
