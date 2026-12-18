document.querySelector("#open").addEventListener("click", async () => {
  try {
    // 1. send GET request, then pause here until the reply arrives
    const response = await fetch("http://localhost:8000/projects/1");

    // 5. check the status code before trusting the body
    if (!response.ok) {
      throw new Error(`Server said ${response.status}`);
    }

    const book = await response.json();   // JSON text -> JS object

    // 6. change the page (the DOM)
    document.querySelector("#details").textContent =
      `${book.title} by ${book.author}`;
  } catch (err) {
    document.querySelector("#details").textContent = "Couldn't load that book.";
  }
});