function changeImage() {
    let profilePic = document.getElementById("profile-pic");
    let inputFile = document.getElementById("input-file");

    if (inputFile.files && inputFile.files[0]) {
      var reader = new FileReader();

      reader.onload = function (e) {
        profilePic.src = e.target.result;
      }

      reader.readAsDataURL(inputFile.files[0]);
    }
}