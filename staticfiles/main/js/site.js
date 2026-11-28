/**
 * site.js — Niko Dental and Health Care
 * Core animations, lazy triggers, and interactive counters
 */
(() => {
  "use strict";

  // Intersection Observer for fade / slide animations
  const observerOptions = {
    root: null,
    rootMargin: '0px',
    threshold: 0.15
  };

  const animObserver = new IntersectionObserver((entries, observer) => {
    entries.forEach(entry => {
      if (entry.isIntersecting) {
        entry.target.classList.add('is-visible');
        observer.unobserve(entry.target);
      }
    });
  }, observerOptions);

  document.querySelectorAll('[data-animation]').forEach((el) => {
    animObserver.observe(el);
  });

  // Animated Numbers Counter for Statistics
  const counterObserver = new IntersectionObserver((entries, observer) => {
    entries.forEach(entry => {
      if (entry.isIntersecting) {
        const counters = entry.target.querySelectorAll('.counter');
        counters.forEach(counter => {
          const target = +counter.getAttribute('data-target');
          if (!target) return;
          const duration = 2000;
          const step = target / (duration / 16);

          let current = 0;
          const updateCounter = () => {
            current += step;
            if (current < target) {
              counter.innerText = Math.ceil(current);
              requestAnimationFrame(updateCounter);
            } else {
              counter.innerText = target;
            }
          };
          updateCounter();
        });
        observer.unobserve(entry.target);
      }
    });
  }, observerOptions);

  const counterSection = document.getElementById('counter-section');
  if (counterSection) {
    counterObserver.observe(counterSection);
  }
})();
