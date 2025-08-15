document.getElementById("register-form").addEventListener("submit", function(e) {
  e.preventDefault();

  const form = e.target;
  const username = form.username.value;
  const email = form.email.value;
  const password = form.password.value;
  const password_confirm = form.password_confirm.value;
  const first_name = form.first_name.value;
  const last_name = form.last_name.value;
  const phone = form.phone ? form.phone.value : '';

  // 获取兴趣爱好
  const interests = [];
  form.querySelectorAll('input[name="interests"]:checked').forEach(input => {
    interests.push(input.value);
  });

  // 验证密码匹配
  if (password !== password_confirm) {
    alert("密码不匹配，请重新输入！");
    return;
  }

  // 构建请求数据
  const payload = {
    username,
    email,
    password,
    password_confirm,
    first_name,
    last_name,
    phone,
    interests
  };

  // 显示加载状态
  const submitButton = form.querySelector('button[type="submit"]');
  const originalText = submitButton.textContent;
  submitButton.textContent = '注册中...';
  submitButton.disabled = true;

  // 发送注册请求
  fetch('/api/auth/register/', {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
      'X-CSRFToken': getCsrfToken() // 如果需要CSRF保护
    },
    body: JSON.stringify(payload)
  })
  .then(response => {
    if (!response.ok) {
      return response.json().then(err => Promise.reject(err));
    }
    return response.json();
  })
  .then(data => {
    // 注册成功，保存token
    if (data.tokens) {
      localStorage.setItem('access_token', data.tokens.access);
      localStorage.setItem('refresh_token', data.tokens.refresh);
    }
    
    // 显示成功消息
    alert("注册成功！欢迎加入我们！");
    
    // 跳转到首页或仪表板
    window.location.href = "/users/dashboard/";
  })
  .catch(error => {
    console.error('注册失败:', error);
    
    // 处理具体错误信息
    let errorMessage = "注册失败，请重试！";
    
    if (error.username) {
      errorMessage = "用户名错误: " + error.username.join(', ');
    } else if (error.email) {
      errorMessage = "邮箱错误: " + error.email.join(', ');
    } else if (error.password) {
      errorMessage = "密码错误: " + error.password.join(', ');
    } else if (error.error) {
      errorMessage = error.error;
    }
    
    alert(errorMessage);
  })
  .finally(() => {
    // 恢复按钮状态
    submitButton.textContent = originalText;
    submitButton.disabled = false;
  });
});

// 获取CSRF Token的辅助函数
function getCsrfToken() {
  const cookieValue = document.cookie
    .split('; ')
    .find(row => row.startsWith('csrftoken='))
    ?.split('=')[1];
  return cookieValue || '';
}

// 实时密码匹配验证
document.addEventListener('DOMContentLoaded', function() {
  const passwordField = document.getElementById('password');
  const confirmPasswordField = document.getElementById('password_confirm');
  const matchIndicator = document.getElementById('password-match-indicator');
  
  if (passwordField && confirmPasswordField && matchIndicator) {
    function checkPasswordMatch() {
      const password = passwordField.value;
      const confirmPassword = confirmPasswordField.value;
      
      if (confirmPassword === '') {
        matchIndicator.textContent = '';
        matchIndicator.className = '';
      } else if (password === confirmPassword) {
        matchIndicator.textContent = '✓ 密码匹配';
        matchIndicator.className = 'text-success';
      } else {
        matchIndicator.textContent = '✗ 密码不匹配';
        matchIndicator.className = 'text-danger';
      }
    }
    
    passwordField.addEventListener('input', checkPasswordMatch);
    confirmPasswordField.addEventListener('input', checkPasswordMatch);
  }
});
