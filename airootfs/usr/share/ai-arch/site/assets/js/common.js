document.documentElement.classList.add('js');
const dugme = document.querySelector('.menu-ac'), menu = document.getElementById('menu');
dugme.addEventListener('click', () => dugme.setAttribute('aria-expanded', menu.classList.toggle('acik')));
const izle = new IntersectionObserver(liste => liste.forEach(o => { if (o.isIntersecting) { o.target.classList.add('geldi'); izle.unobserve(o.target); } }), { threshold: .12 });
document.querySelectorAll('.gel').forEach(o => izle.observe(o));
