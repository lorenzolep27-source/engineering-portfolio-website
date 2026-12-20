document.querySelectorAll(".learn-more").forEach((btn) => {
  btn.addEventListener("click", async () => {
    try {
      const id = btn.dataset.projectId;
      const response = await fetch(`http://localhost:8000/projects/${id}`);
      if (!response.ok) {
        throw new Error(`Server said ${response.status}`);
      }

      const project = await response.json();

      document.querySelector("#details").innerHTML = DOMPurify.sanitize(marked.parse(project.details));
      document.querySelector("#project-title h1").textContent = project.title;
    } catch (err) {
      document.querySelector("#details").textContent = "Couldn't load that project.";
    }
  });
});
