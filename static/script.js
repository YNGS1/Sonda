function ValidateForm() {
  let x = document.forms["search-form"]["firstName","lastName","email","username","phone","location"].value;
  if (x === "") {
    
    return false;
  }
}

form.addEventListener("submit", ValidateForm);

