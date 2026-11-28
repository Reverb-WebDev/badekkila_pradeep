const menu = document.querySelector('.menu');
const nav = document.querySelector('#site-nav');
const mobile = matchMedia('(width < 640px)');
const background = document.querySelectorAll('.skip, .brand, .book, main, .footer, .mini');

function setMenu(open) {
  menu.setAttribute('aria-expanded', String(open));
  menu.textContent = open ? 'Close menu' : 'Menu';
  nav.classList.toggle('open', open);
  background.forEach(element => { element.inert = open; });
}

function syncMenu() {
  const focused = document.activeElement;
  menu.hidden = !mobile.matches;
  setMenu(false);
  if (mobile.matches && nav.contains(focused)) menu.focus();
  if (!mobile.matches && focused === menu) nav.querySelector('a').focus();
}

menu.addEventListener('click', () => setMenu(menu.getAttribute('aria-expanded') === 'false'));
nav.addEventListener('click', event => {
  const link = event.target.closest('a');
  if (!link?.hash || link.pathname !== location.pathname || !nav.classList.contains('open')) return;
  setMenu(false);
  const target = document.getElementById(link.hash.slice(1));
  target?.setAttribute('tabindex', '-1');
  target?.focus({ preventScroll: true });
});
document.addEventListener('keydown', event => {
  if (!nav.classList.contains('open')) return;
  const last = nav.querySelector('a:last-child');
  if (event.key === 'Escape') {
    event.preventDefault();
    setMenu(false);
    menu.focus();
  } else if (event.key === 'Tab' && event.shiftKey && document.activeElement === menu) {
    event.preventDefault();
    last.focus();
  } else if (event.key === 'Tab' && !event.shiftKey && document.activeElement === last) {
    event.preventDefault();
    menu.focus();
  }
});
mobile.addEventListener('change', syncMenu);
document.documentElement.classList.add('menu-ready');
syncMenu();

const mini = document.querySelector('.mini');
const player = mini.querySelector('audio');
const title = mini.querySelector('.mini-title');
let trigger;

document.addEventListener('click', event => {
  const link = event.target.closest('[data-play]');
  if (!link || event.button !== 0 || event.metaKey || event.ctrlKey || event.altKey || event.shiftKey) return;
  event.preventDefault();
  if (trigger !== link || mini.hidden) {
    trigger = link;
    player.src = link.dataset.play;
    title.textContent = link.dataset.title;
    mini.hidden = false;
    document.body.classList.add('playing-demo');
  } else if (!player.paused) {
    player.pause();
    return;
  }
  player.play().catch(() => { title.textContent = link.dataset.title + ' — playback unavailable'; });
});

mini.querySelector('.mini-close').addEventListener('click', () => {
  player.pause();
  player.removeAttribute('src');
  player.load();
  mini.hidden = true;
  document.body.classList.remove('playing-demo');
  trigger?.focus();
});

document.addEventListener('play', event => {
  if (!(event.target instanceof HTMLAudioElement)) return;
  document.querySelectorAll('audio').forEach(audio => {
    if (audio !== event.target) audio.pause();
  });
}, true);

// Play each vertical reveal once, when its image enters the viewport.
if ('IntersectionObserver' in window && matchMedia('(prefers-reduced-motion: no-preference)').matches) {
  const reveal = new IntersectionObserver((entries, observer) => {
    for (const entry of entries) {
      if (!entry.isIntersecting) continue;
      entry.target.classList.add('has-entered');
      observer.unobserve(entry.target);
    }
  }, { threshold: 0.2 });
  document.querySelectorAll('.story-image, .studio-mark').forEach(element => reveal.observe(element));
}

function autoScroll(gallery) {
  const controls = gallery.previousElementSibling;
  const toggle = controls.querySelector('button');
  const motion = matchMedia('(prefers-reduced-motion: reduce)');
  let paused = false, visible = false, frame = 0, last = 0, position = 0, direction = 1;

  function tick(now) {
    const end = gallery.scrollWidth - gallery.clientWidth;
    if (last) position += direction * Math.min(now - last, 50) * .031;
    if (position >= end || position <= 0) direction = position >= end ? -1 : 1;
    position = Math.max(0, Math.min(end, position));
    gallery.scrollLeft = position;
    last = now;
    frame = requestAnimationFrame(tick);
  }

  function syncGallery() {
    cancelAnimationFrame(frame);
    last = 0;
    position = gallery.scrollLeft;
    const overflows = gallery.scrollWidth > gallery.clientWidth + 1;
    controls.hidden = motion.matches || !overflows;
    if (visible && overflows && !motion.matches && !paused && !document.hidden &&
        !gallery.matches(':hover, :focus-within')) frame = requestAnimationFrame(tick);
  }

  function setPaused(value) {
    paused = value;
    toggle.textContent = paused ? 'Resume scrolling' : 'Pause scrolling';
    syncGallery();
  }

  toggle.addEventListener('click', () => setPaused(!paused));
  gallery.addEventListener('touchstart', () => setPaused(true), { passive: true });
  for (const event of ['mouseenter', 'mouseleave', 'focusin', 'focusout']) {
    gallery.addEventListener(event, () => requestAnimationFrame(syncGallery));
  }
  new IntersectionObserver(([entry]) => { visible = entry.isIntersecting; syncGallery(); }).observe(gallery);
  motion.addEventListener('change', syncGallery);
  window.addEventListener('resize', syncGallery);
  document.addEventListener('visibilitychange', syncGallery);
}

if ('IntersectionObserver' in window) document.querySelectorAll('[data-auto-scroll]').forEach(autoScroll);
