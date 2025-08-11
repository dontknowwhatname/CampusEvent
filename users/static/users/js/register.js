document.getElementById("register-form").addEventListener("submit", function(e) {
  e.preventDefault();

  const form = e.target;
  const email = form.email.value;
  const password = form.password.value;
  const full_name = form.full_name.value;
  const role = form.role.value;

  const interests = [];
  form.querySelectorAll('input[name="interests"]:checked').forEach(input => {
    interests.push(input.value);
  });

  const payload = {
    email,
    password,
    full_name,
    role,
    interests
  };

  fetch('/api/users/register/', {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json'
    },
    body: JSON.stringify(payload)
  })
  .then(res => {
    if (!res.ok) throw new Error("Registration failed");
    return res.json();
  })
  .then(data => {
    alert("Registration successful!");
    window.location.href = "/login.html"; // redirect to login page
  })
  .catch(err => {
    alert("Error: " + err.message);
  });
});
