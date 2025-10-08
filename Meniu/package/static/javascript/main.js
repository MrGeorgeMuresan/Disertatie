var bruh = Dropzone.options.myAwesomeDropzone = {
  previewTemplate: `
    <div class="dz-preview dz-file-preview">
      <div class="dz-image"><img data-dz-thumbnail /></div>
      <div class="dz-details">
        <button class="dz-remove" data-dz-remove>Remove</button>

        <!--<div class="dz-size"><span data-dz-size></span></div>-->
        <div class="dz-filename"><span data-dz-name></span></div>
      </div>
      <div class="dz-progress"><span class="dz-upload" data-dz-uploadprogress></span></div>
      <div class="dz-error-message"><span data-dz-errormessage></span></div>
      <div class="dz-success-mark"></div>
      <div class="dz-error-mark"></div>
    </div>
  `,
  // EDITEAZA CLASELE DE MAI SUS, FA CA PE MENIUONLINE,RO LA FINAL!
  url: "/add-category",
  method: "post",
  autoProcessQueue: false,
  paramName: "file",
  maxFileSize: 4,
  acceptedFiles: "image/*",
  maxFiles: 1,
  init: function() {
    const element = document.getElementById("btnSubmit");
    const rForm = document.getElementById("retetaMergi");
    var myDropZoneNow = this;

    element.addEventListener("click", function(e){
      e.preventDefault();
      e.stopPropagation();
      if (myDropZoneNow.getQueuedFiles().length > 0) {
        myDropZoneNow.processQueue();

      }
       else {
        rForm.submit();
      }
    }),
    this.on("error", function(file){
      myDropZoneNow.removeFile(file);
    }),
    this.on('queuecomplete', function() {
      rForm.submit();
      console.log("dus");
    }),
    this.on("addedfile", function(file) {
      // Capture the Dropzone instance
      var _this = this;
      // Find the remove button in the file's preview element
      var removeButton = file.previewElement.querySelector("[data-dz-remove]");
      if (file.previewElement){
        file.previewElement.classList.add("dz-complete");
      }
      console.log(element);
      // Listen to the click event on the remove button
      removeButton.addEventListener("click", function(e) {
        console.log("STERGETE");
        e.preventDefault();
        e.stopPropagation();

        // Remove the file preview
        _this.removeFile(file);
      });
    })
  }
};
function setActionValue(value, category){
  document.getElementById("addRetetaModalLabel").innerText= "Adauga produs in \"" + value+"\"";
  document.getElementById("action_value").value = value;
  console.log(category);
  document.getElementById("category_name").value = category;
}

var filtru = document.getElementById('link');
var filtruText = document.getElementById('filtru_value');
if (filtru && filtruText){
  filtru.addEventListener('input', function() {
    console.log("A scris");
    var currentValue = filtru.value;
    var lowerCaseValue = currentValue.toLowerCase();
    // Replace characters not allowed in URLs
    var urlSafeValue = lowerCaseValue.replace(/[^a-z0-9]/g, '');
    filtru.value = urlSafeValue;
    console.log(filtruText.innerText);
    filtruText.innerText = "url: https:meniuepic.com/" + urlSafeValue;
    console.log(filtruText.innerText);

  });
};

function setShowAll(){
  const categories = document.querySelectorAll('.card');
  categories.forEach( category => {
    console.log("apasa");
    category.style.display = '';
  })
}

var searchBar = document.getElementById('search-input');
if (searchBar){
  searchBar.addEventListener('input', function() {
    console.log("apasa");
    const query = this.value.toLowerCase();
    const categories = document.querySelectorAll('.subcategory');
    
    categories.forEach(category => {
        const recipes = category.querySelectorAll('.card');
        let categoryHasVisibleRecipes = false;

        recipes.forEach(recipe => {
            const title = recipe.querySelector('.card-title').textContent.toLowerCase();
            if (title.includes(query)) {
                recipe.style.display = '';
                categoryHasVisibleRecipes = true;
            } else {
                recipe.style.display = 'none';
            }
        });

        // Show or hide the entire category
        if (categoryHasVisibleRecipes) {
            category.style.display = '';
        } else {
            category.style.display = 'none';
        }
    });
  });
}



/*
const ids = ['Nou', 'Vegetarian', 'Vegan', 'Picant','Contine ingredient(e) dezghetate'];
document.getElementById("buttonContainer").addEventListener('click', function(event){
  const id = event.target.id;
  if (ids.includes(id)){
    console.log(id);
  }
});*/
// TODO: DUPA CE TERMINI REVINO SI ADAUGA CULORI DIFERITE BLA BLA CHESTII DE FRONTEND
// TODO: In caz ca te plictisesti adauga filtrare live si conectare cu baza de date a linkului