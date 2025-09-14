const searchIcon = document.getElementById("searchIcon");
const searchInputBox = document.getElementById("searchInputBox");
const closeSearch = document.getElementById("closeSearch");

searchIcon.addEventListener("click", () => {
  searchInputBox.style.display = "block";
  searchIcon.style.display = "none";
});

closeSearch.addEventListener("click", () => {
  searchInputBox.style.display = "none";
  searchIcon.style.display = "inline";
});



 // Simple JavaScript for newsletter form submission
 document.querySelector('.newsletter-form').addEventListener('submit', function(e) {
    e.preventDefault();
    const email = this.querySelector('input').value;
    alert(`Thank you for subscribing with ${email}! You'll hear from us soon.`);
    this.querySelector('input').value = '';
});

// Add animation to social icons on hover
const socialIcons = document.querySelectorAll('.social-icons a');
socialIcons.forEach(icon => {
    icon.addEventListener('mouseenter', function() {
        this.style.transform = 'translateY(-5px)';
    });
    icon.addEventListener('mouseleave', function() {
        this.style.transform = 'translateY(0)';
    });
});



// Add animation to the "Shop Now" button on hover
const nightToggle = document.getElementById("nightToggle");

nightToggle.addEventListener("click", () => {
  document.body.classList.toggle("night-mode");
});





const scrollTopBtn = document.getElementById("scrollTopBtn");

scrollTopBtn.addEventListener("click", () => {
  window.scrollTo({ top: 0, behavior: 'smooth' });
});

window.addEventListener("scroll", () => {
  if (window.scrollY > 200) {
    scrollTopBtn.style.display = "flex";
  } else {
    scrollTopBtn.style.display = "none";
  }
});




// JavaScript for capturing images from webcam
// This code captures images from the webcam and stores them in an array
let video = document.getElementById('video');
let canvas = document.getElementById('canvas');
let context = canvas.getContext('2d');
let imagesData = [];
let count = 0;

// Access webcam
navigator.mediaDevices.getUserMedia({ video: true })
  .then(stream => {
    video.srcObject = stream;
  });

function captureImage() {
  if (count >= 20) {
    alert("20 images already captured.");
    return;
  }

  context.drawImage(video, 0, 0, 320, 240);
  let data = canvas.toDataURL('image/png');
  imagesData.push(data);
  count++;
  document.getElementById("captureCount").innerText = `Captured: ${count} / 20`;

  if (count === 20) {
    document.getElementById("imagesData").value = JSON.stringify(imagesData);
  }
}