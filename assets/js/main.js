/* =========================================================
   Anchor Hema — site behaviour
   Vanilla JS, no dependencies.
   ========================================================= */

(function () {
  "use strict";

  const body = document.body;
  const header = document.getElementById("site-header");
  const menuToggle = document.getElementById("menu-toggle");
  const nav = document.getElementById("site-nav");
  const reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  /* ---------- Header state ---------- */

  function updateHeader() {
    if (!header) return;
    header.classList.toggle("is-scrolled", window.scrollY > 24);
    if (window.scrollY < 160) {
      document.querySelectorAll('.site-nav a[aria-current]').forEach(function (link) {
        link.removeAttribute("aria-current");
      });
    }
  }

  updateHeader();
  window.addEventListener("scroll", updateHeader, { passive: true });

  /* ---------- Mobile menu ---------- */

  let lastFocused = null;

  function openMenu() {
    if (!menuToggle || !nav) return;
    lastFocused = document.activeElement;
    body.classList.add("nav-open");
    menuToggle.setAttribute("aria-expanded", "true");
    menuToggle.setAttribute("aria-label", "Close menu");
    const firstLink = nav.querySelector("a");
    if (firstLink) {
      window.setTimeout(function () {
        firstLink.focus();
      }, 120);
    }
  }

  function closeMenu(restoreFocus) {
    if (!menuToggle || !nav) return;
    body.classList.remove("nav-open");
    menuToggle.setAttribute("aria-expanded", "false");
    menuToggle.setAttribute("aria-label", "Open menu");
    if (restoreFocus !== false && lastFocused && typeof lastFocused.focus === "function") {
      lastFocused.focus();
    }
  }

  if (menuToggle) {
    menuToggle.addEventListener("click", function () {
      if (body.classList.contains("nav-open")) {
        closeMenu();
      } else {
        openMenu();
      }
    });
  }

  if (nav) {
    nav.querySelectorAll("a").forEach(function (link) {
      link.addEventListener("click", function () {
        if (body.classList.contains("nav-open")) closeMenu(false);
      });
    });
  }

  document.addEventListener("keydown", function (event) {
    if (event.key === "Escape" && body.classList.contains("nav-open")) {
      closeMenu();
    }
  });

  window.addEventListener("resize", function () {
    if (window.innerWidth >= 900 && body.classList.contains("nav-open")) {
      closeMenu(false);
    }
  });

  /* ---------- Reveal on scroll ---------- */

  const revealElements = Array.prototype.slice.call(document.querySelectorAll("[data-reveal]"));

  if (revealElements.length) {
    if ("IntersectionObserver" in window && !reduceMotion) {
      revealElements.forEach(function (el) {
        el.classList.add("reveal");
      });

      const revealObserver = new IntersectionObserver(
        function (entries) {
          entries.forEach(function (entry) {
            if (entry.isIntersecting) {
              entry.target.classList.add("is-visible");
              revealObserver.unobserve(entry.target);
            }
          });
        },
        { threshold: 0.1, rootMargin: "0px 0px -36px 0px" }
      );

      revealElements.forEach(function (el) {
        revealObserver.observe(el);
      });
    } else {
      revealElements.forEach(function (el) {
        el.classList.add("is-visible");
      });
    }
  }

  /* ---------- Gallery filters ---------- */

  const filterButtons = Array.prototype.slice.call(document.querySelectorAll(".filter-btn"));
  const galleryItems = Array.prototype.slice.call(document.querySelectorAll(".gallery-item"));
  const galleryCount = document.querySelector(".gallery-count");

  function applyFilter(filter) {
    let visible = 0;

    galleryItems.forEach(function (item) {
      const match = filter === "all" || item.getAttribute("data-category") === filter;
      item.classList.toggle("is-hidden", !match);
      if (match) visible += 1;
    });

    filterButtons.forEach(function (button) {
      const active = button.getAttribute("data-filter") === filter;
      button.classList.toggle("is-active", active);
      button.setAttribute("aria-pressed", active ? "true" : "false");
    });

    if (galleryCount) {
      galleryCount.textContent = visible + (visible === 1 ? " photo" : " photos");
    }
  }

  filterButtons.forEach(function (button) {
    button.addEventListener("click", function () {
      applyFilter(button.getAttribute("data-filter"));
    });
  });

  // Set the visible count from the actual markup on load.
  applyFilter("all");

  /* ---------- Lightbox ---------- */

  const lightbox = document.getElementById("lightbox");
  const lightboxImg = document.getElementById("lightbox-img");
  const lightboxCaption = document.getElementById("lightbox-caption-text");
  const lightboxCounter = document.getElementById("lightbox-counter");
  const lightboxClose = document.getElementById("lightbox-close");
  const lightboxPrev = document.getElementById("lightbox-prev");
  const lightboxNext = document.getElementById("lightbox-next");

  let visibleGalleryItems = [];
  let currentIndex = 0;
  let touchStartX = 0;
  let touchStartY = 0;

  function openLightbox(item) {
    if (!lightbox || !lightboxImg) return;

    visibleGalleryItems = galleryItems.filter(function (entry) {
      return !entry.classList.contains("is-hidden");
    });
    currentIndex = visibleGalleryItems.indexOf(item);
    if (currentIndex < 0) currentIndex = 0;

    renderLightbox();

    body.classList.add("lightbox-open");
    if (typeof lightbox.showModal === "function") {
      lightbox.showModal();
    } else {
      lightbox.setAttribute("open", "");
    }
  }

  function renderLightbox() {
    const item = visibleGalleryItems[currentIndex];
    if (!item || !lightboxImg) return;

    const trigger = item.querySelector(".gallery-open");
    const image = item.querySelector("img");
    const full = trigger ? trigger.getAttribute("data-full") : "";
    const caption = item.getAttribute("data-caption") || "";

    lightboxImg.src = full || (image ? image.currentSrc || image.src : "");
    lightboxImg.alt = image ? image.alt : caption;
    if (lightboxCaption) lightboxCaption.textContent = caption;
    if (lightboxCounter) {
      lightboxCounter.textContent =
        String(currentIndex + 1).padStart(2, "0") + " / " + String(visibleGalleryItems.length).padStart(2, "0");
    }

    // Preload the next photo for snappier navigation.
    const nextItem = visibleGalleryItems[(currentIndex + 1) % visibleGalleryItems.length];
    if (nextItem && visibleGalleryItems.length > 1) {
      const nextTrigger = nextItem.querySelector(".gallery-open");
      if (nextTrigger) {
        const preload = new Image();
        preload.src = nextTrigger.getAttribute("data-full");
      }
    }
  }

  function stepLightbox(direction) {
    if (!visibleGalleryItems.length) return;
    currentIndex =
      (currentIndex + direction + visibleGalleryItems.length) % visibleGalleryItems.length;
    renderLightbox();
  }

  function closeLightbox() {
    if (!lightbox) return;
    if (typeof lightbox.close === "function") {
      lightbox.close();
    } else {
      lightbox.removeAttribute("open");
      body.classList.remove("lightbox-open");
    }
  }

  galleryItems.forEach(function (item) {
    const trigger = item.querySelector(".gallery-open");
    if (!trigger) return;
    trigger.addEventListener("click", function () {
      openLightbox(item);
    });
  });

  if (lightbox) {
    lightbox.addEventListener("close", function () {
      body.classList.remove("lightbox-open");
    });

    lightbox.addEventListener("click", function (event) {
      if (event.target === lightbox) closeLightbox();
    });

    lightbox.addEventListener("keydown", function (event) {
      if (event.key === "ArrowLeft") {
        event.preventDefault();
        stepLightbox(-1);
      } else if (event.key === "ArrowRight") {
        event.preventDefault();
        stepLightbox(1);
      }
    });

    lightbox.addEventListener(
      "touchstart",
      function (event) {
        if (!event.changedTouches || !event.changedTouches.length) return;
        touchStartX = event.changedTouches[0].clientX;
        touchStartY = event.changedTouches[0].clientY;
      },
      { passive: true }
    );

    lightbox.addEventListener(
      "touchend",
      function (event) {
        if (!event.changedTouches || !event.changedTouches.length) return;
        const dx = event.changedTouches[0].clientX - touchStartX;
        const dy = event.changedTouches[0].clientY - touchStartY;
        if (Math.abs(dx) > 52 && Math.abs(dx) > Math.abs(dy) * 1.4) {
          stepLightbox(dx < 0 ? 1 : -1);
        }
      },
      { passive: true }
    );
  }

  if (lightboxClose) lightboxClose.addEventListener("click", closeLightbox);
  if (lightboxPrev) {
    lightboxPrev.addEventListener("click", function () {
      stepLightbox(-1);
    });
  }
  if (lightboxNext) {
    lightboxNext.addEventListener("click", function () {
      stepLightbox(1);
    });
  }

  /* ---------- Enquiry form → WhatsApp ---------- */

  const form = document.getElementById("enquiry-form");
  const formStatus = document.getElementById("form-status");
  const dateInput = document.getElementById("event-date");
  const phoneInput = document.getElementById("phone");

  if (dateInput) {
    const today = new Date();
    const yyyy = today.getFullYear();
    const mm = String(today.getMonth() + 1).padStart(2, "0");
    const dd = String(today.getDate()).padStart(2, "0");
    dateInput.min = yyyy + "-" + mm + "-" + dd;
  }

  function readableDate(value) {
    if (!value) return "";
    const parsed = new Date(value + "T00:00:00");
    if (Number.isNaN(parsed.getTime())) return value;
    return parsed.toLocaleDateString("en-IN", {
      day: "numeric",
      month: "long",
      year: "numeric",
    });
  }

  if (form) {
    form.addEventListener("input", function () {
      if (formStatus) formStatus.textContent = "";
      if (phoneInput) phoneInput.setCustomValidity("");
    });

    form.addEventListener("submit", function (event) {
      event.preventDefault();

      if (phoneInput) {
        const digits = phoneInput.value.replace(/\D/g, "");
        if (digits.length < 7) {
          phoneInput.setCustomValidity("Please enter a valid phone number.");
        } else {
          phoneInput.setCustomValidity("");
        }
      }

      if (!form.checkValidity()) {
        form.reportValidity();
        return;
      }

      const data = new FormData(form);
      const name = String(data.get("name") || "").trim();
      const phone = String(data.get("phone") || "").trim();
      const eventType = String(data.get("eventType") || "").trim();
      const eventDate = readableDate(String(data.get("eventDate") || "").trim());
      const venue = String(data.get("venue") || "").trim();
      const message = String(data.get("message") || "").trim();

      const lines = [
        "Hello Hema, I'd like to enquire about hosting an event.",
        "",
        "Name: " + name,
        "Phone: " + phone,
      ];

      if (eventType) lines.push("Event type: " + eventType);
      if (eventDate) lines.push("Date: " + eventDate);
      if (venue) lines.push("City / venue: " + venue);
      if (message) lines.push("Details: " + message);

      const url = "https://wa.me/919066519059?text=" + encodeURIComponent(lines.join("\n"));

      if (formStatus) formStatus.textContent = "Opening WhatsApp…";

      const opened = window.open(url, "_blank", "noopener");
      if (!opened) {
        window.location.href = url;
      }

      if (formStatus) {
        formStatus.textContent =
          "WhatsApp opened — send the message to complete your enquiry.";
      }
    });
  }

  /* ---------- Scroll-driven hosting carousel (mobile) ---------- */

  const hosting = document.querySelector(".hosting");
  const hostingPin = hosting ? hosting.querySelector("[data-hosting-pin]") : null;
  const hostingStage = hosting ? hosting.querySelector("[data-hosting-stage]") : null;
  const hostingScroll = hosting ? hosting.querySelector("[data-hosting-scroll]") : null;
  const hostingTrack = hosting ? hosting.querySelector("[data-hosting-track]") : null;
  const hostingMobile = window.matchMedia("(max-width: 767px)");
  const hostingReduce = window.matchMedia("(prefers-reduced-motion: reduce)");

  let hostingActive = false;
  let hostingDistance = 0;
  let hostingStart = 0;
  let hostingFrame = 0;

  function hostingClamp(value, min, max) {
    return Math.min(Math.max(value, min), max);
  }

  function hostingUpdate() {
    if (!hostingActive) return;
    const progress = hostingDistance
      ? hostingClamp((window.scrollY - hostingStart) / hostingDistance, 0, 1)
      : 0;
    hostingTrack.style.transform =
      "translate3d(" + (-progress * hostingDistance).toFixed(2) + "px, 0, 0)";
  }

  function hostingRefresh() {
    if (!hostingActive) return;
    hostingDistance = Math.max(0, hostingTrack.scrollWidth - hostingScroll.clientWidth);
    hostingPin.style.height = hostingStage.offsetHeight + hostingDistance + "px";
    const headerHeight =
      parseFloat(getComputedStyle(document.documentElement).getPropertyValue("--header-h")) || 0;
    hostingStart = hostingPin.getBoundingClientRect().top + window.scrollY - headerHeight;
    hostingUpdate();
  }

  function hostingOnScroll() {
    if (!hostingActive || hostingFrame) return;
    hostingFrame = window.requestAnimationFrame(function () {
      hostingFrame = 0;
      hostingUpdate();
    });
  }

  function teardownHosting() {
    hostingActive = false;
    if (hosting) hosting.classList.remove("is-scroll-driven");
    if (hostingPin) hostingPin.style.height = "";
    if (hostingTrack) hostingTrack.style.transform = "";
    window.removeEventListener("scroll", hostingOnScroll);
  }

  function setupHosting() {
    if (!hosting || !hostingPin || !hostingStage || !hostingScroll || !hostingTrack) return;
    teardownHosting();
    if (!hostingMobile.matches || hostingReduce.matches) return;

    hosting.classList.add("is-scroll-driven");
    hostingActive = true;
    window.addEventListener("scroll", hostingOnScroll, { passive: true });
    hostingRefresh();
  }

  if (hosting) {
    setupHosting();
    hostingMobile.addEventListener("change", setupHosting);
    hostingReduce.addEventListener("change", setupHosting);
    window.addEventListener("resize", hostingRefresh, { passive: true });
    window.addEventListener("load", hostingRefresh);
    if (document.fonts && document.fonts.ready) {
      document.fonts.ready.then(hostingRefresh);
    }
  }

  /* ---------- Scrollspy ---------- */

  const navLinks = Array.prototype.slice.call(
    document.querySelectorAll('.site-nav a[href^="#"]:not(.nav-whatsapp)')
  );
  const spySections = navLinks
    .map(function (link) {
      return document.querySelector(link.getAttribute("href"));
    })
    .filter(Boolean);

  if (spySections.length && "IntersectionObserver" in window) {
    const spy = new IntersectionObserver(
      function (entries) {
        entries.forEach(function (entry) {
          if (!entry.isIntersecting) return;
          navLinks.forEach(function (link) {
            link.removeAttribute("aria-current");
          });
          const active = navLinks.find(function (link) {
            return link.getAttribute("href") === "#" + entry.target.id;
          });
          if (active) active.setAttribute("aria-current", "true");
        });
      },
      { rootMargin: "-45% 0px -50% 0px", threshold: 0 }
    );

    spySections.forEach(function (section) {
      spy.observe(section);
    });
  }

  /* ---------- Footer year ---------- */

  const year = document.getElementById("year");
  if (year) year.textContent = String(new Date().getFullYear());
})();
