const entries = [...document.querySelectorAll('#index a')];
const viewer = document.querySelector('#viewer');
const preview = viewer.querySelector('iframe');
const source = 'https://github.com/ivantang26/24-CSS-Project/blob/main/';
let current = 0;

function show(index) {
    entries[current].removeAttribute('aria-current');
    current = (index + entries.length) % entries.length;
    const entry = entries[current];
    entry.setAttribute('aria-current', 'true');

    const file = entry.getAttribute('href');
    if (preview.getAttribute('src') !== file) preview.src = file;
    preview.title = entry.textContent;
    document.querySelector('#name').textContent = entry.textContent;
    document.querySelector('#number').textContent = String(current + 1).padStart(2, '0');
    document.querySelector('#tip').textContent = entry.dataset.tip;
    document.querySelector('#open').href = file;
    document.querySelector('#html').href = source + file;
    document.querySelector('#css').href = source + entry.dataset.css;
    const script = document.querySelector('#js');
    script.hidden = !entry.dataset.js;
    if (entry.dataset.js) script.href = source + entry.dataset.js;
}

entries.forEach((entry, index) => {
    entry.addEventListener('click', event => {
        if (event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
        event.preventDefault();
        show(index);
        if (getComputedStyle(viewer.parentElement).position !== 'sticky') {
            viewer.scrollIntoView({ block: 'start' });
            document.querySelector('#open').focus({ preventScroll: true });
        }
    });
});

document.querySelector('.stepper').hidden = false;
document.querySelector('#prev').addEventListener('click', () => show(current - 1));
document.querySelector('#next').addEventListener('click', () => show(current + 1));
show(0);
