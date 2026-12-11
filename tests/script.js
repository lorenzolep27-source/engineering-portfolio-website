// 1. Grab elements from the page
const links = document.querySelectorAll(".nav-links a");

// 2. Loop over each link and listen for clicks
links.forEach((link) => {
  link.addEventListener("click", () => {
    // 3. Remove .active from every link
    links.forEach((l) => l.classList.remove("active"));

    // 4. Add .active to the one that was clicked
    link.classList.add("active");
  });
});