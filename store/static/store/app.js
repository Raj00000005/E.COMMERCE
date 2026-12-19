// Add to cart without page reload + toast message
const toast = document.getElementById('toast');
function showToast(text) {
  toast.textContent = text;
  toast.classList.add('show');
  setTimeout(() => toast.classList.remove('show'), 2000);
}

document.querySelectorAll('.add-form').forEach(form => {
  form.addEventListener('submit', async e => {
    e.preventDefault();
    try {
      const res = await fetch(form.action, {
        method: 'POST',
        body: new FormData(form),
        headers: { 'X-Requested-With': 'XMLHttpRequest' },
      });
      if (!res.ok) throw new Error();
      const data = await res.json();
      document.getElementById('cart-count').textContent = data.count;
      showToast(data.name + ' added to cart');
    } catch {
      form.submit(); // fallback to normal submit
    }
  });
});
