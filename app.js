(function () {
  'use strict';

  var docEl = document.documentElement;
  docEl.classList.add('js');

  /* Mobile navigation: progressive enhancement.
     Without JS the nav list stays visible by default. */
  var toggle = document.querySelector('.nav-toggle');
  var nav = document.getElementById('primary-nav');

  if (toggle && nav) {
    toggle.hidden = false;

    var setMenuOpen = function (open) {
      toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
      nav.classList.toggle('is-open', open);
    };

    toggle.addEventListener('click', function () {
      setMenuOpen(toggle.getAttribute('aria-expanded') !== 'true');
    });

    nav.addEventListener('click', function (event) {
      var target = event.target;
      if (target && typeof target.closest === 'function' && target.closest('a')) {
        setMenuOpen(false);
      }
    });

    document.addEventListener('keydown', function (event) {
      if (event.key === 'Escape' && toggle.getAttribute('aria-expanded') === 'true') {
        setMenuOpen(false);
        toggle.focus();
      }
    });
  }

  /* Somersault Cloud easter egg (ephemeral, in-memory state only). */
  var cloud = document.getElementById('cloud-egg');
  var countEl = document.getElementById('cloud-count');
  var quipEl = document.getElementById('cloud-quip');
  var count = 0;

  var motionQuery = null;
  if (typeof window.matchMedia === 'function') {
    motionQuery = window.matchMedia('(prefers-reduced-motion: reduce)');
  }

  var ROTATION = [
    'Up, up, and back to the top!',
    'Another leap across the clouds!',
    'The wind says hello.',
    'Clouds: slightly ruffled.'
  ];

  function pickQuip(n) {
    if (n % 72 === 0) {
      return 'Seventy-two somersaults! The sky called — it needs a break.';
    }
    if (n % 10 === 0) {
      return 'Ten leaps! You have officially traveled farther than this page.';
    }
    if (n % 5 === 0) {
      return 'Five somersaults! The clouds are starting to recognize you.';
    }
    if (n === 1) {
      return '10,800 li in one leap!';
    }
    return ROTATION[(n - 2) % 4];
  }

  if (cloud && countEl && quipEl) {
    cloud.addEventListener('click', function (event) {
      event.preventDefault();
      count += 1;
      countEl.textContent = String(count);
      quipEl.textContent = pickQuip(count);

      if (motionQuery && motionQuery.matches) {
        window.scrollTo(0, 0);
      } else {
        window.scrollTo({ top: 0, behavior: 'smooth' });
      }

      if (window.history && typeof window.history.replaceState === 'function') {
        try {
          window.history.replaceState(null, '', window.location.pathname + window.location.search);
        } catch (error) {
          /* Ignore history restrictions (e.g., sandboxed previews). */
        }
      }
    });
  }
})();
