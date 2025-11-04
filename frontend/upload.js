document.getElementById("uploadForm").addEventListener("submit", async function (e) {
    e.preventDefault();

    let fileInput = document.getElementById("resume");
    let formData = new FormData();
    formData.append("file", fileInput.files[0]);

    let response = await fetch("http://127.0.0.1:8000/upload", {
        method: "POST",
        body: formData
    });

    let result = await response.json();
    console.log(result);

    if (result.message === "success") {
        alert("✅ Resume uploaded and data saved to MongoDB!");
    } else {
        alert("❌ Upload failed. Check backend console");
    }
});
