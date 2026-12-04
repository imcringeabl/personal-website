/* main.js — language choice, mobile menu, contact form, reveal on scroll.
   No frameworks, no inline scripts, nothing is sent to any server. */
(function () {
  "use strict";

  var STORAGE_KEY = "lang";
  var SUPPORTED = ["kk", "ru", "en"];

  /* ---------- storage (wrapped: private mode / blocked storage must not break the site) */
  function saveLang(code) {
    try { window.localStorage.setItem(STORAGE_KEY, code); } catch (e) { /* ignore */ }
  }
  function readLang() {
    try { return window.localStorage.getItem(STORAGE_KEY); } catch (e) { return null; }
  }

  /* ---------- root page: detect language and redirect */
  function detectLanguage(supported, fallback) {
    var saved = readLang();
    if (saved && supported.indexOf(saved) !== -1) { return saved; }
    var prefs = navigator.languages && navigator.languages.length
      ? navigator.languages
      : [navigator.language || ""];
    for (var i = 0; i < prefs.length; i++) {
      var primary = String(prefs[i]).toLowerCase().split("-")[0];
      if (supported.indexOf(primary) !== -1) { return primary; }
    }
    return fallback;
  }

  function rootRedirect() {
    var body = document.body;
    if (!body || body.getAttribute("data-root-redirect") !== "true") { return; }
    var list = (body.getAttribute("data-langs") || "").split(",").filter(Boolean);
    var supported = list.length ? list : SUPPORTED;
    var fallback = body.getAttribute("data-default-lang") || "en";
    window.location.replace(detectLanguage(supported, fallback) + "/index.html");
  }

  /* ---------- remember the language when a switcher / chooser link is clicked */
  function rememberLanguage() {
    document.addEventListener("click", function (event) {
      var link = event.target.closest ? event.target.closest("a[data-lang]") : null;
      if (!link) { return; }
      var code = link.getAttribute("data-lang");
      if (SUPPORTED.indexOf(code) !== -1) { saveLang(code); }
    });
  }

  /* ---------- mobile menu */
  function initMenu() {
    var button = document.querySelector(".menu-toggle");
    var nav = document.getElementById("site-nav");
    if (!button || !nav) { return; }

    button.hidden = false;
    document.documentElement.classList.add("has-menu");

    function setOpen(open) {
      button.setAttribute("aria-expanded", open ? "true" : "false");
      nav.classList.toggle("is-open", open);
    }

    button.addEventListener("click", function () {
      setOpen(button.getAttribute("aria-expanded") !== "true");
    });

    document.addEventListener("keydown", function (event) {
      if (event.key === "Escape" && button.getAttribute("aria-expanded") === "true") {
        setOpen(false);
        button.focus();
      }
    });

    // Close the mobile menu when the layout switches to desktop.
    var mq = window.matchMedia("(min-width: 760px)");
    var onChange = function () { if (mq.matches) { setOpen(false); } };
    if (mq.addEventListener) { mq.addEventListener("change", onChange); }
    else if (mq.addListener) { mq.addListener(onChange); }
  }

  /* ---------- contact form */
  var EMAIL_RE = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/;

  function validateForm(form) {
    var d = form.dataset;
    var fields = [
      { el: form.elements.name, check: function (v) { return v ? "" : d.errNameRequired; } },
      { el: form.elements.email, check: function (v) {
          if (!v) { return d.errEmailRequired; }
          return EMAIL_RE.test(v) ? "" : d.errEmailInvalid;
        } },
      { el: form.elements.message, check: function (v) { return v ? "" : d.errMessageRequired; } }
    ];
    var firstInvalid = null;

    fields.forEach(function (f) {
      var msg = f.check(f.el.value.trim());
      var errorEl = document.getElementById(f.el.id + "-error");
      if (errorEl) { errorEl.textContent = msg; }
      if (msg) {
        f.el.setAttribute("aria-invalid", "true");
        if (!firstInvalid) { firstInvalid = f.el; }
      } else {
        f.el.removeAttribute("aria-invalid");
      }
    });
    return firstInvalid;
  }

  function buildMailto(form) {
    var d = form.dataset;
    var name = form.elements.name.value.trim();
    var email = form.elements.email.value.trim();
    var message = form.elements.message.value.trim();
    var subject = d.subject + " — " + name;
    var body = message + "\n\n" + d.from + ": " + name + " <" + email + ">";
    body = body.replace(/\r?\n/g, "\r\n"); /* RFC 6068: line breaks in mailto bodies are CRLF */
    return "mailto:" + d.email +
      "?subject=" + encodeURIComponent(subject) +
      "&body=" + encodeURIComponent(body);
  }

  function initForm() {
    var form = document.getElementById("contact-form");
    if (!form) { return; }
    var status = document.getElementById("form-status");

    form.addEventListener("submit", function (event) {
      event.preventDefault();
      if (status) { status.textContent = ""; }
      var firstInvalid = validateForm(form);
      if (firstInvalid) {
        firstInvalid.focus();
        return;
      }
      if (status) { status.textContent = form.dataset.status; }
      window.location.href = buildMailto(form);
    });

    // Clear a field's error as soon as the visitor fixes it.
    form.addEventListener("input", function (event) {
      var el = event.target;
      if (el.getAttribute("aria-invalid") !== "true") { return; }
      if (el.value.trim() && (el.type !== "email" || EMAIL_RE.test(el.value.trim()))) {
        el.removeAttribute("aria-invalid");
        var errorEl = document.getElementById(el.id + "-error");
        if (errorEl) { errorEl.textContent = ""; }
      }
    });
  }

  /* ---------- reveal on scroll (only below-the-fold elements; off for reduced motion) */
  function revealOnScroll() {
    var items = document.querySelectorAll(".reveal");
    if (!items.length || !("IntersectionObserver" in window)) { return; }
    if (window.matchMedia("(prefers-reduced-motion: reduce)").matches) { return; }

    var viewport = window.innerHeight || document.documentElement.clientHeight;
    var observer = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          entry.target.classList.add("is-visible");
          observer.unobserve(entry.target);
        }
      });
    }, { rootMargin: "0px 0px -8% 0px" });

    Array.prototype.forEach.call(items, function (el) {
      // Content already on screen is never hidden, so there is no flash on load.
      if (el.getBoundingClientRect().top < viewport) { return; }
      el.classList.add("reveal-pending");
      observer.observe(el);
    });
  }

  function init() {
    rootRedirect();
    rememberLanguage();
    initMenu();
    initForm();
    revealOnScroll();
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }
})();
