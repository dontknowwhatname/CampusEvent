document.getElementById("login-form").addEventListener("submit", function(e) {
  e.preventDefault();

  const form = e.target;
  const email = form.email.value;
  const password = form.password.value;

  const payload = {
    email,
    password
  };

  fetch('/api/users/login/', {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json'
    },
    body: JSON.stringify(payload)
  })
  .then(res => {
    if (!res.ok) throw new Error("Login failed");
    return res.json();
  })
  .then(data => {
    alert("Login successful!");
    window.location.href = "/dashboard.html"; 
  })
  .catch(err => {
    alert("Error: " + err.message);
  });
});
