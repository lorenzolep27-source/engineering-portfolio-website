const links = document.querySelectorAll(".nav-links a");
const sections = document.querySelectorAll("main section[id]");

function setActive(id) {
  links.forEach((l) => {
    l.classList.toggle("active", l.getAttribute("href") === `#${id}`);
  });
}

// While a nav click is scrolling, ignore the observer so skipped sections don't flash
let navScrolling = false;
let unlockTimer;

links.forEach((link) => {
  link.addEventListener("click", () => {
    setActive(link.getAttribute("href").slice(1));
    navScrolling = true;

    const unlock = () => {
      navScrolling = false;
      clearTimeout(unlockTimer);
    };
    window.addEventListener("scrollend", unlock, { once: true });
    // Fallback: no scroll happens if already at the target, or scrollend is unsupported
    clearTimeout(unlockTimer);
    unlockTimer = setTimeout(unlock, 1200);
  });
});

const observer = new IntersectionObserver(
  (entries) => {
    if (navScrolling) return;
    entries.forEach((entry) => {
      if (entry.isIntersecting) setActive(entry.target.id);
    });
  },
  {
    // A section counts as "current" when it crosses the middle of the viewport
    rootMargin: "-50% 0px -50% 0px",
    threshold: 0,
  }
);

sections.forEach((s) => observer.observe(s));

