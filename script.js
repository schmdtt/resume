// Год в футере
document.getElementById('year').textContent = new Date().getFullYear();

// Прогресс прокрутки + тень навигации
const progress = document.getElementById('scrollProgress');
const nav = document.getElementById('nav');
function onScroll() {
  const h = document.documentElement;
  const scrolled = h.scrollTop / (h.scrollHeight - h.clientHeight);
  progress.style.width = (scrolled * 100) + '%';
  nav.classList.toggle('is-scrolled', h.scrollTop > 8);
}
window.addEventListener('scroll', onScroll, { passive: true });
onScroll();

// Мобильное меню
const toggle = document.getElementById('navToggle');
const links = document.getElementById('navLinks');
toggle.addEventListener('click', () => {
  const open = links.classList.toggle('is-open');
  toggle.setAttribute('aria-expanded', String(open));
});
links.querySelectorAll('a').forEach((a) =>
  a.addEventListener('click', () => {
    links.classList.remove('is-open');
    toggle.setAttribute('aria-expanded', 'false');
  })
);

// Активная ссылка + появление секций
const sections = document.querySelectorAll('main section[id]');
const navLinkMap = {};
document.querySelectorAll('.nav__links a').forEach((a) => {
  navLinkMap[a.getAttribute('href').slice(1)] = a;
});

const spy = new IntersectionObserver(
  (entries) => {
    entries.forEach((e) => {
      const link = navLinkMap[e.target.id];
      if (e.isIntersecting && link) {
        document.querySelectorAll('.nav__links a').forEach((a) => a.classList.remove('is-active'));
        link.classList.add('is-active');
      }
    });
  },
  { rootMargin: '-45% 0px -50% 0px' }
);
sections.forEach((s) => spy.observe(s));

// Анимация появления блоков
const revealEls = document.querySelectorAll(
  '.section__title, .about__grid, .edu-card, .skill-group, .exp-card, .project, .contact-card'
);
revealEls.forEach((el) => el.classList.add('reveal'));
const revealObs = new IntersectionObserver(
  (entries, obs) => {
    entries.forEach((e) => {
      if (e.isIntersecting) {
        e.target.classList.add('is-visible');
        obs.unobserve(e.target);
      }
    });
  },
  { threshold: 0.12 }
);
revealEls.forEach((el) => revealObs.observe(el));
