function previewImage(event) {
    const preview = document.getElementById("imagePreview");
    const previewImg = document.getElementById("previewImg");

    preview.style.display = "block";
    previewImg.src = URL.createObjectURL(event.target.files[0]);
}
function clearPreview() {
    const preview = document.getElementById("imagePreview");
    const previewImg = document.getElementById("previewImg");
    const fileInput = document.getElementById("imageUpload");
    preview.style.display = "none";
    previewImg.src = "";
    fileInput.value = "";
}