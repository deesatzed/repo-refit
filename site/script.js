document.documentElement.classList.add("has-js");

const navToggle = document.querySelector(".nav-toggle");
const primaryNav = document.querySelector("#primary-nav");
const desktopQuery = window.matchMedia("(min-width: 761px)");

function setNavigation(open) {
  if (!navToggle || !primaryNav) return;

  navToggle.setAttribute("aria-expanded", String(open));
  navToggle.setAttribute("aria-label", open ? "Close navigation" : "Open navigation");
  primaryNav.setAttribute("data-open", String(open));
}

if (navToggle && primaryNav) {
  navToggle.addEventListener("click", () => {
    const isOpen = navToggle.getAttribute("aria-expanded") === "true";
    setNavigation(!isOpen);
  });

  primaryNav.addEventListener("click", (event) => {
    if (event.target.closest("a")) setNavigation(false);
  });

  document.addEventListener("keydown", (event) => {
    if (event.key === "Escape") {
      setNavigation(false);
      navToggle.focus();
    }
  });

  document.addEventListener("click", (event) => {
    const clickedInsideNavigation = primaryNav.contains(event.target);
    const clickedToggle = navToggle.contains(event.target);
    if (!clickedInsideNavigation && !clickedToggle) setNavigation(false);
  });

  desktopQuery.addEventListener("change", (event) => {
    if (event.matches) setNavigation(false);
  });
}

const year = document.querySelector("[data-year]");
if (year) year.textContent = String(new Date().getFullYear());

const reveals = Array.from(document.querySelectorAll(".reveal"));
const reducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)");

if (reducedMotion.matches || !("IntersectionObserver" in window)) {
  reveals.forEach((element) => element.classList.add("is-visible"));
} else {
  const observer = new IntersectionObserver(
    (entries) => {
      entries.forEach((entry) => {
        if (!entry.isIntersecting) return;
        entry.target.classList.add("is-visible");
        observer.unobserve(entry.target);
      });
    },
    { rootMargin: "0px 0px -8%", threshold: 0.08 },
  );

  reveals.forEach((element) => {
    if (element.getBoundingClientRect().top < window.innerHeight * 0.94) {
      element.classList.add("is-visible");
    } else {
      observer.observe(element);
    }
  });
}
