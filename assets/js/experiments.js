'use strict';
(() => {
    for (const root of document.querySelectorAll('[data-lab]')) {
        const form = root.querySelector('form');
        const target = root.querySelector('.x-target');
        const code = root.querySelector('[data-code]');
        const value = key => form.querySelector(`[data-key="${key}"]`).value;
        function update() {
            let css;
            switch (root.dataset.lab) {
                case '2':
                    Object.assign(target.style, {flexDirection:value('direction'), justifyContent:value('justify'), alignItems:value('align')});
                    css = `.x-flex { display: flex; flex-direction: ${value('direction')}; justify-content: ${value('justify')}; align-items: ${value('align')}; }`;
                    break;
                case '3':
                    target.firstElementChild.style.gridColumn = `span ${value('span')}`;
                    target.firstElementChild.style.gridRow = `span ${value('rows')}`;
                    target.style.gap = value('gap') + 'px';
                    css = `.x-bento { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: ${value('gap')}px; }\n.x-bento > :first-child { grid-column: span ${value('span')}; grid-row: span ${value('rows')}; }`;
                    break;
                case '5':
                    target.style.width = value('width') + 'px';
                    target.style.setProperty('--min-font', value('min') + 'px');
                    target.style.setProperty('--max-font', value('max') + 'px');
                    css = `.x-fluid { container-type: inline-size; }\n.x-fluid strong { font-size: clamp(${value('min')}px, 16px + 2cqi, ${value('max')}px); }`;
                    root.querySelector('[data-measure]').textContent = `实际宽度：${Math.round(target.getBoundingClientRect().width)}px · 字号：${getComputedStyle(target.firstElementChild).fontSize}`;
                    break;
                case '6':
                    target.style.aspectRatio = value('ratio'); target.style.objectFit = value('fit');
                    css = `.x-image { width: 100%; aspect-ratio: ${value('ratio')}; object-fit: ${value('fit')}; }`;
                    break;
                case '7':
                    target.style.setProperty('--accent', value('color')); target.style.setProperty('--space', value('gap') + 'px'); target.style.setProperty('--round', value('radius') + 'px');
                    css = `.x-tokens { --accent: ${value('color')}; --space: ${value('gap')}px; --round: ${value('radius')}px; }\n.x-tokens article { padding: var(--space); border-radius: var(--round); }\n.x-tokens span { background: var(--accent); }`;
                    break;
                case '8':
                    target.style.setProperty('--position', value('position') + '%');
                    css = `.x-compare { --position: ${value('position')}%; }\n.x-before { clip-path: inset(0 calc(100% - var(--position)) 0 0); }`;
                    break;
            }
            code.textContent = css;
        }
        form.addEventListener('input', update);
        form.addEventListener('reset', () => requestAnimationFrame(update));
        form.addEventListener('submit', event => event.preventDefault());
        root.querySelector('[data-copy]').addEventListener('click', async () => {
            const status = root.querySelector('[data-feedback]');
            try { await navigator.clipboard.writeText(code.textContent); status.textContent = '已复制'; }
            catch { const range = document.createRange(); range.selectNodeContents(code); const selection = getSelection(); selection.removeAllRanges(); selection.addRange(range); status.textContent = '请手动复制'; }
        });
        if (root.dataset.lab === '5' && window.ResizeObserver) new ResizeObserver(update).observe(target);
        update();
    }
})();
