'use strict';
(() => {
    const button = document.querySelector('#visual-zoom');
    const dialog = document.querySelector('#visual-dialog');
    const body = document.querySelector('#visual-dialog-body');
    if (!button || !dialog || !body) return;
    const active = () => document.querySelector('.slide:not([hidden])');
    const target = () => active()?.querySelector('.pattern-visual, .case-style-grid, .visual-pair, .site-preview, .bento-study, .case-roadmap');
    function update() { button.hidden = !target(); }
    button.addEventListener('click', () => {
        const source = target();
        if (!source) return;
        const clone = source.cloneNode(true);
        clone.removeAttribute('id');
        clone.querySelectorAll('[id]').forEach(e => e.removeAttribute('id'));
        clone.querySelectorAll('a,button,input,select,textarea').forEach(e => e.setAttribute('inert', ''));
        body.replaceChildren(clone);
        document.querySelector('#visual-dialog-title').textContent = active().dataset.title + ' · 图解预览';
        dialog.showModal();
    });
    document.querySelector('#visual-close').addEventListener('click', () => dialog.close());
    dialog.addEventListener('click', e => { if (e.target === dialog) dialog.close(); });
    dialog.addEventListener('close', () => { body.replaceChildren(); button.focus(); });
    document.addEventListener('slidechange', update);
    update();
})();

/* Product configurator: one state update drives the illustration and label. */
(() => {
    const root = document.querySelector('#p22 .case-config');
    if (!root) return;
    root.addEventListener('click', event => {
        const button = event.target.closest('button[data-color]');
        if (!button || !root.contains(button)) return;
        root.querySelectorAll('button[data-color]').forEach(item => {
            item.setAttribute('aria-pressed', String(item === button));
        });
        root.querySelector('.config-deck').setAttribute('fill', button.dataset.color);
        root.querySelector('.config-name').textContent = button.dataset.name;
    });
})();
