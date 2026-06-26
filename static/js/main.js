/* ─── NAV SCROLL ─────────────────────────────────────────── */
const nav = document.getElementById('nav');
const hamburger = document.getElementById('hamburger');
const mobileMenu = document.getElementById('mobileMenu');

window.addEventListener('scroll', () => {
  if (window.scrollY > 50) {
    nav.classList.add('scrolled');
  } else {
    nav.classList.remove('scrolled');
  }
});

hamburger.addEventListener('click', () => {
  mobileMenu.classList.toggle('open');
});

// Close mobile menu on link click
document.querySelectorAll('.nav__mobile-link').forEach(link => {
  link.addEventListener('click', () => {
    mobileMenu.classList.remove('open');
  });
});

/* ─── HERO ROLE CYCLER ───────────────────────────────────── */
const roles = [
  'AI Systems',
  'GenAI Apps',
  'RAG Pipelines',
  'LLM Solutions',
  'NLP Models',
  'Neural Networks',
];
const roleEl = document.getElementById('roleCycle');
let roleIndex = 0;

function cycleRole() {
  if (!roleEl) return;
  roleEl.style.opacity = '0';
  roleEl.style.transform = 'translateY(10px)';
  setTimeout(() => {
    roleIndex = (roleIndex + 1) % roles.length;
    roleEl.textContent = roles[roleIndex];
    roleEl.style.opacity = '1';
    roleEl.style.transform = 'translateY(0)';
  }, 350);
}

setInterval(cycleRole, 2400);

// Smooth transition on role cycle
if (roleEl) {
  roleEl.style.transition = 'opacity 0.35s ease, transform 0.35s ease';
}

/* ─── PARTICLE SYSTEM ────────────────────────────────────── */
const particlesContainer = document.getElementById('particles');

function createParticle() {
  if (!particlesContainer) return;
  const p = document.createElement('div');
  p.classList.add('particle');
  const size = Math.random() * 4 + 1;
  p.style.cssText = `
    width: ${size}px;
    height: ${size}px;
    left: ${Math.random() * 100}%;
    bottom: -10px;
    animation-duration: ${Math.random() * 12 + 8}s;
    animation-delay: ${Math.random() * 5}s;
    opacity: 0;
    background: ${Math.random() > 0.5 ? '#4f8eff' : '#7c3aed'};
    filter: blur(${Math.random() > 0.7 ? 1 : 0}px);
  `;
  particlesContainer.appendChild(p);
  setTimeout(() => p.remove(), 20000);
}

setInterval(createParticle, 600);
for (let i = 0; i < 8; i++) setTimeout(createParticle, i * 300);

/* ─── SCROLL REVEAL ──────────────────────────────────────── */
const revealEls = document.querySelectorAll('.section__header, .about__grid > *, .timeline__item, .project-card, .skill-group, .contact__grid > *');

revealEls.forEach((el, i) => {
  el.classList.add('reveal');
});

const revealObserver = new IntersectionObserver((entries) => {
  entries.forEach(entry => {
    if (entry.isIntersecting) {
      entry.target.classList.add('visible');
    }
  });
}, { threshold: 0.12, rootMargin: '0px 0px -40px 0px' });

revealEls.forEach(el => revealObserver.observe(el));

/* ─── PROJECT FILTERS ────────────────────────────────────── */
const filterBtns = document.querySelectorAll('.filter-btn');
const projectCards = document.querySelectorAll('.project-card');

filterBtns.forEach(btn => {
  btn.addEventListener('click', () => {
    const filter = btn.dataset.filter;

    filterBtns.forEach(b => b.classList.remove('filter-btn--active'));
    btn.classList.add('filter-btn--active');

    projectCards.forEach(card => {
      if (filter === 'all' || card.dataset.category === filter) {
        card.classList.remove('hidden');
        card.style.animation = 'fadeInDown 0.4s ease forwards';
      } else {
        card.classList.add('hidden');
      }
    });
  });
});

/* ─── CONTACT FORM (AJAX) ────────────────────────────────── */
const contactForm = document.getElementById('contactForm');
const formSuccess = document.getElementById('formSuccess');

if (contactForm) {
  contactForm.addEventListener('submit', async (e) => {
    e.preventDefault();
    const btn = contactForm.querySelector('button[type="submit"]');
    const original = btn.innerHTML;

    btn.innerHTML = `<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" class="spin"><path d="M21 12a9 9 0 11-18 0 9 9 0 0118 0z"/></svg> Sending...`;
    btn.disabled = true;

    try {
      const formData = new FormData(contactForm);
      const res = await fetch(contactForm.action, {
        method: 'POST',
        headers: { 'X-Requested-With': 'XMLHttpRequest' },
        body: formData,
      });
      const data = await res.json();
      if (data.success) {
        contactForm.reset();
        if (formSuccess) {
          formSuccess.style.display = 'flex';
          setTimeout(() => { formSuccess.style.display = 'none'; }, 6000);
        }
      }
    } catch (err) {
      console.error(err);
    }

    btn.innerHTML = original;
    btn.disabled = false;
  });
}

/* ─── ACTIVE NAV LINK ON SCROLL ──────────────────────────── */
const sections = document.querySelectorAll('section[id]');
const navLinks = document.querySelectorAll('.nav__link:not(.nav__link--cta)');

function updateActiveNav() {
  let current = '';
  sections.forEach(section => {
    const sectionTop = section.offsetTop - 100;
    if (window.scrollY >= sectionTop) current = section.id;
  });
  navLinks.forEach(link => {
    link.style.color = '';
    if (link.getAttribute('href') === `#${current}`) {
      link.style.color = '#4f8eff';
    }
  });
}
window.addEventListener('scroll', updateActiveNav);

/* ─── SMOOTH SCROLL POLYFILL FOR OLDER BROWSERS ─────────── */
document.querySelectorAll('a[href^="#"]').forEach(anchor => {
  anchor.addEventListener('click', function(e) {
    const target = document.querySelector(this.getAttribute('href'));
    if (target) {
      e.preventDefault();
      target.scrollIntoView({ behavior: 'smooth', block: 'start' });
    }
  });
});
