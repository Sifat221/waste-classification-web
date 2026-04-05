// Select elements
const uploadBox = document.querySelector(".upload-box");
const uploadInput = uploadBox.querySelector("input");
const cameraInput = document.querySelector(".camera-btn input");

// Preview image box creation
function previewImage(file) {
    let reader = new FileReader();
    reader.onload = function (e) {
        createPreview(e.target.result);
    };
    reader.readAsDataURL(file);
}

// Create preview inside upload box
function createPreview(src) {
    uploadBox.innerHTML = `
        <img src="${src}" class="preview-img" alt="preview">
        <p class="change-text">Click to choose another image</p>
    `;
}

// Drag & Drop Handling
uploadBox.addEventListener("dragover", (e) => {
    e.preventDefault();
    uploadBox.classList.add("drag-active");
});

uploadBox.addEventListener("dragleave", () => {
    uploadBox.classList.remove("drag-active");
});

uploadBox.addEventListener("drop", (e) => {
    e.preventDefault();
    uploadBox.classList.remove("drag-active");
    const file = e.dataTransfer.files[0];
    if (file) {
        uploadInput.files = e.dataTransfer.files;
        previewImage(file);
    }
});

// Clicking Upload Box opens file chooser
uploadBox.addEventListener("click", () => {
    uploadInput.click();
});

// File Input Change
uploadInput.addEventListener("change", function () {
    const file = this.files[0];
    if (file) previewImage(file);
});

// Camera Input Change
cameraInput.addEventListener("change", function () {
    const file = this.files[0];
    if (file) previewImage(file);
});

// Predict Button Animation
const predictBtn = document.querySelector(".predict-btn");

if (predictBtn) {
    predictBtn.addEventListener("click", () => {
        predictBtn.innerText = "Predicting...";
        predictBtn.style.opacity = "0.7";
    });
}