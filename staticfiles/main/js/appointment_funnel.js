/**
 * appointment_funnel.js — Niko Dental and Health Care
 * Lightweight session & attribution tracking for appointment requests
 */
(function () {
  'use strict';

  function initAttribution() {
    try {
      const urlParams = new URLSearchParams(window.location.search);
      const utmKeys = ['utm_source', 'utm_medium', 'utm_campaign', 'utm_content', 'utm_term'];
      utmKeys.forEach(function (key) {
        const val = urlParams.get(key);
        if (val) {
          sessionStorage.setItem('niko_' + key, val);
        }
      });

      if (urlParams.get('source') === 'chatbot') {
        sessionStorage.setItem('niko_chat_used', 'true');
      }
    } catch (e) { }
  }

  document.addEventListener('DOMContentLoaded', function () {
    initAttribution();

    // Set fallback min date on appointment date fields if present
    const dateInput = document.getElementById('appDate') || document.getElementById('cfPreferredDate');
    if (dateInput && !dateInput.min) {
      const today = new Date();
      const yyyy = today.getFullYear();
      const mm = String(today.getMonth() + 1).padStart(2, '0');
      const dd = String(today.getDate()).padStart(2, '0');
      dateInput.min = `${yyyy}-${mm}-${dd}`;
    }
  });
})();
