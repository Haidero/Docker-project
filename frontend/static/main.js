document.getElementById("btn").addEventListener("click", async () => {
  const text = document.getElementById("text").value.trim();
  const resultDiv = document.getElementById("result");
  resultDiv.innerHTML = "Processing...";

  try {
    // Adjust the backend URL — this will be injected from Flask ENV (via BACKEND_URL)
    const response = await fetch(`${window.location.origin}/api/tag`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ text })
    });

    if (!response.ok) throw new Error(`Server error: ${response.status}`);
    const data = await response.json();

    if (data.tags && data.tags.length > 0) {
      resultDiv.innerHTML = `<h3>Tags:</h3> ${data.tags
        // FIX APPLIED HERE: Using tag.tag instead of the entire tag object
        .map(tag => `<span class="tag">${tag.tag}</span>`) 
        .join(" ")}`;
    } else {
      // Provide more helpful feedback if no tags are found
      if (data.explanation) {
          resultDiv.innerHTML = `No tags found. <small>(${data.explanation})</small>`;
      } else {
          resultDiv.innerHTML = "No tags found.";
      }
    }
  } catch (err) {
    console.error(err);
    resultDiv.innerHTML = `<span style="color:red">Error: ${err.message}</span>`;
  }
});