const dialog = document.getElementById("dialog")
const closeButton = document.getElementById("close")

document.querySelectorAll(".learn-more").forEach((btn) => {
  btn.addEventListener("click", () => dialog.showModal());
});

closeButton.addEventListener("click", () => {
  dialog.close();
})