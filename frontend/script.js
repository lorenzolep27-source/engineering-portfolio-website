const links = document.querySelectorAll(".nav-links a");

links.forEach((link) => {
  link.addEventListener("click", () => {
    links.forEach((l) => l.classList.remove("active"));

    link.classList.add("active");
  });
});

const dialog = document.getElementById("dialog")
const openButton = document.getElementById("open")
const closeButton = document.getElementById("close")

openButton.addEventListener("click", () => {
  dialog.showModal();
});

closeButton.addEventListener("click", () => {
  dialog.close();
})