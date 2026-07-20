/* =====================================================================
   HansKari Gamoz — main.js
   Vanilla JS only. No dependencies, no tracking, no cookies.
   Handles: mobile menu, header scroll state, scroll-reveal animation,
   smooth in-page navigation focus handling, and dynamic footer year.
   ===================================================================== */
(function () {
  "use strict";

  /* ---------- Dynamic copyright year ---------- */
  var yearEl = document.querySelector("[data-current-year]");
  if (yearEl) {
    yearEl.textContent = String(new Date().getFullYear());
  }

  /* ---------- Header scroll state ---------- */
  var header = document.querySelector(".site-header");
  if (header) {
    var onScroll = function () {
      if (window.scrollY > 12) {
        header.classList.add("is-scrolled");
      } else {
        header.classList.remove("is-scrolled");
      }
    };
    onScroll();
    window.addEventListener("scroll", onScroll, { passive: true });
  }

  /* ---------- Mobile menu ---------- */
  var navToggle = document.querySelector(".nav-toggle");
  var navLinks = document.querySelector(".nav-links");
  var navBackdrop = document.querySelector(".nav-backdrop");
  var desktopMenu = window.matchMedia("(min-width: 880px)");

  function setMenuAccessibility(isOpen) {
    if (!navLinks) return;
    var isDesktop = desktopMenu.matches;
    if (!isDesktop && !isOpen) {
      navLinks.setAttribute("inert", "");
    } else {
      navLinks.removeAttribute("inert");
    }
    navLinks.setAttribute("aria-hidden", String(!isDesktop && !isOpen));
    if (navToggle) {
      navToggle.setAttribute("aria-expanded", String(isOpen));
      navToggle.setAttribute("aria-label", isOpen ? "Close menu" : "Open menu");
    }
  }

  function closeMenu(options) {
    if (!navLinks) return;
    var shouldRestoreFocus = options && options.restoreFocus;
    navLinks.classList.remove("is-open");
    if (navBackdrop) navBackdrop.classList.remove("is-open");
    document.body.style.overflow = "";
    setMenuAccessibility(false);
    if (shouldRestoreFocus && navToggle) navToggle.focus();
  }

  function openMenu() {
    if (!navLinks) return;
    navLinks.classList.add("is-open");
    if (navBackdrop) navBackdrop.classList.add("is-open");
    document.body.style.overflow = "hidden";
    setMenuAccessibility(true);
    var firstLink = navLinks.querySelector("a");
    if (firstLink) firstLink.focus();
  }

  if (navToggle && navLinks) {
    navToggle.addEventListener("click", function () {
      var isOpen = navLinks.classList.contains("is-open");
      if (isOpen) {
        closeMenu({ restoreFocus: true });
      } else {
        openMenu();
      }
    });

    navLinks.querySelectorAll("a").forEach(function (link) {
      link.addEventListener("click", function () { closeMenu(); });
    });

    if (navBackdrop) {
      navBackdrop.addEventListener("click", function () { closeMenu({ restoreFocus: true }); });
    }

    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && navLinks.classList.contains("is-open")) {
        closeMenu({ restoreFocus: true });
      }

      if (e.key === "Tab" && navLinks.classList.contains("is-open")) {
        var focusable = Array.prototype.slice.call(navLinks.querySelectorAll("a[href]"));
        if (navToggle) focusable.push(navToggle);
        if (!focusable.length) return;
        var first = focusable[0];
        var last = focusable[focusable.length - 1];
        if (e.shiftKey && document.activeElement === first) {
          e.preventDefault();
          last.focus();
        } else if (!e.shiftKey && document.activeElement === last) {
          e.preventDefault();
          first.focus();
        }
      }
    });

    desktopMenu.addEventListener("change", function () {
      closeMenu();
      setMenuAccessibility(false);
    });

    setMenuAccessibility(false);
  }

  /* ---------- Scroll reveal ---------- */
  var revealEls = document.querySelectorAll(".reveal");

  if ("IntersectionObserver" in window && revealEls.length) {
    var observer = new IntersectionObserver(
      function (entries) {
        entries.forEach(function (entry) {
          if (entry.isIntersecting) {
            entry.target.classList.add("is-visible");
            observer.unobserve(entry.target);
          }
        });
      },
      { threshold: 0.12, rootMargin: "0px 0px -40px 0px" }
    );

    revealEls.forEach(function (el) {
      observer.observe(el);
    });
  } else {
    /* Fallback: if IntersectionObserver isn't supported, just show content */
    revealEls.forEach(function (el) {
      el.classList.add("is-visible");
    });
  }
})();
