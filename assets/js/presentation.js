'use strict';
(() => {
    const $ = selector => document.querySelector(selector);
    const slides = [...document.querySelectorAll('.slide')];
    let current = 0;
    function show(index, updateHash = true) {
        current = Math.max(0, Math.min(slides.length - 1, index));
        slides.forEach((slide, i) => { slide.hidden = i !== current; });
        const slide = slides[current];
        $('#counter').textContent = `${current + 1} / ${slides.length} · ${slide.id.toUpperCase()}`;
        $('#progress').style.width = `${(current + 1) / slides.length * 100}%`;
        $('#prev').disabled = current === 0;
        $('#next').disabled = current === slides.length - 1;
        if (updateHash && location.hash !== '#' + slide.id) history.pushState(null, '', '#' + slide.id);
        document.title = slide.dataset.title + ' · Modern Web Layout';
        document.dispatchEvent(new CustomEvent('slidechange', { detail: slide }));
        window.scrollTo(0, 0);
        scheduleFit();
    }
    function fromHash() {
        const index = slides.findIndex(slide => '#' + slide.id === location.hash);
        if (index < 0) history.replaceState(null, '', '#' + slides[0].id);
        show(Math.max(index, 0), false);
    }
    $('#prev').onclick = () => show(current - 1);
    $('#next').onclick = () => show(current + 1);
    $('#print').onclick = () => window.print();
    $('#mode').onclick = () => {
        const enabled = document.body.classList.toggle('presentation-mode');
        $('#mode').setAttribute('aria-pressed', String(enabled));
        $('#mode').textContent = enabled ? '阅读模式' : '演示模式';
        scheduleFit();
    };
    $('#fullscreen').disabled = !document.fullscreenEnabled;
    $('#fullscreen').onclick = async () => {
        try {
            if (document.fullscreenElement) await document.exitFullscreen();
            else await document.documentElement.requestFullscreen();
        } catch { alert('当前环境无法进入全屏。'); }
    };
    document.addEventListener('fullscreenchange', () => {
        $('#fullscreen').textContent = document.fullscreenElement ? '退出全屏' : '全屏';
    });
    window.addEventListener('hashchange', fromHash);
    document.addEventListener('keydown', event => {
        if (document.querySelector('dialog[open]') || event.altKey || event.ctrlKey || event.metaKey || event.target.closest('input, textarea, select, button, a, [contenteditable]')) return;
        const targets = { ArrowRight: current + 1, ArrowLeft: current - 1, Home: 0, End: slides.length - 1 };
        if (event.key in targets) { event.preventDefault(); show(targets[event.key]); }
    });
    function initResponsive(root) {
        const range = root.querySelector('input');
        const preview = root.querySelector('.preview');
        function update() {
            preview.style.width = range.value + 'px';
            root.querySelector('output').value = range.value + 'px';
            const actual = Math.round(preview.getBoundingClientRect().width);
            if (actual) root.querySelector('[data-status]').textContent = `实际宽度：${actual}px · ${getComputedStyle(preview.querySelector('.product')).gridTemplateColumns.split(' ').length === 2 ? '双列' : '单列'}`;
        }
        range.addEventListener('input', update);
        if (window.ResizeObserver) new ResizeObserver(update).observe(preview);
        update();
    }
    document.querySelectorAll('[data-responsive]').forEach(initResponsive);
    const compare = $('#compare-range');
    function updateCompare() {
        $('#compare-width').value = compare.value + 'px';
        document.querySelectorAll('.compare-shell').forEach(shell => { shell.style.width = compare.value + 'px'; });
        const grid = $('.auto-grid');
        if (grid.clientWidth) $('#compare-status').textContent = `实际网格宽度：${grid.clientWidth}px · 自动列数：${getComputedStyle(grid).gridTemplateColumns.split(' ').length}`;
    }
    compare.addEventListener('input', updateCompare);
    if (window.ResizeObserver) new ResizeObserver(updateCompare).observe($('.auto-grid'));
    let fitFrame;
    function scheduleFit() {
        cancelAnimationFrame(fitFrame);
        fitFrame = requestAnimationFrame(() => {
            document.body.classList.remove('fit-overflow');
            if (!document.body.classList.contains('presentation-mode') || !matchMedia('(min-width: 901px) and (min-height: 620px)').matches) return;
            const slide = slides[current];
            const content = slide.children[1];
            const footer = slide.children[2];
            const bottom = Math.max(content.getBoundingClientRect().bottom, ...[...content.querySelectorAll('*')].map(el => el.getBoundingClientRect().bottom));
            if (bottom > footer.getBoundingClientRect().top - 2 || slide.scrollHeight > slide.clientHeight + 2) document.body.classList.add('fit-overflow');
        });
    }
    window.addEventListener('resize', scheduleFit);
    window.addEventListener('popstate', fromHash);
    document.addEventListener('fullscreenchange', scheduleFit);
    compare.addEventListener('input', scheduleFit);
    document.querySelectorAll('[data-responsive] input').forEach(input => input.addEventListener('input', scheduleFit));
    fromHash();
    updateCompare();
})();
