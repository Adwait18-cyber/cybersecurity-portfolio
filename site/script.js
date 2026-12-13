// Small progressive enhancement: mark the current section in the navigation.
const navLinks = [...document.querySelectorAll('nav a[href^="#"]')];
const sections = navLinks
  .map((link) => document.querySelector(link.getAttribute('href')))
  .filter(Boolean);

if ("IntersectionObserver" in window && sections.length) {
  const observer = new IntersectionObserver((entries) => {
    for (const entry of entries) {
      const link = navLinks.find((item) => item.getAttribute("href") === `#${entry.target.id}`);
      if (link && entry.isIntersecting) {
        navLinks.forEach((item) => item.removeAttribute("aria-current"));
        link.setAttribute("aria-current", "location");
      }
    }
  }, { rootMargin: "-35% 0px -55% 0px" });

  sections.forEach((section) => observer.observe(section));
}