'use strict';
(() => {
    const $ = selector => document.querySelector(selector);
    const toc = $('#toc');
    const detail = $('#detail');
    const chapters = [[1,5,'01 · 设计认知'],[6,11,'02 · 经典布局'],[12,17,'03 · 现代布局'],[18,29,'04 · 功能交互'],[30,34,'05 · 视觉风格'],[35,39,'06 · 基本原理'],[40,44,'07 · 响应式'],[45,50,'08 · 现代 CSS'],[51,55,'09 · 工程化'],[56,60,'10 · 商业应用']];
    const slideIds = [...document.querySelectorAll('.slide')].map(slide => slide.id);
    const groups = chapters.map(([start,end,title]) => [title, ...slideIds.filter(id => Number(id.slice(1)) >= start && Number(id.slice(1)) <= end)]).filter(group => group.length > 1);
    for (const [title, ...ids] of groups) {
        const group = document.createElement('details');
        const summary = document.createElement('summary');
        summary.textContent = title;
        group.append(summary);
        for (const id of ids) {
            const link = document.createElement('a');
            link.href = '#' + id;
            link.textContent = id.toUpperCase() + ' · ' + document.getElementById(id).dataset.title;
            link.onclick = () => toc.close();
            group.append(link);
        }
        $('#toc-list').append(group);
    }
    function activeSlide() { return document.querySelector('.slide:not([hidden])'); }
    function highlight() {
        for (const link of toc.querySelectorAll('a')) {
            const active = link.hash === '#' + activeSlide().id;
            if (active) { link.setAttribute('aria-current', 'page'); link.closest('details').open = true; }
            else link.removeAttribute('aria-current');
        }
    }
    function addCopy(block) {
        const tools = document.createElement('div');
        tools.className = 'code-tools no-print';
        const button = document.createElement('button');
        button.textContent = '复制代码';
        button.onclick = async () => {
            try { await navigator.clipboard.writeText(block.textContent); button.textContent = '已复制'; }
            catch { const range = document.createRange(); range.selectNodeContents(block); const selection = getSelection(); selection.removeAllRanges(); selection.addRange(range); button.textContent = '请手动复制'; }
        };
        tools.append(button);
        block.before(tools);
    }
    document.querySelectorAll('.slide .code').forEach(addCopy);
    $('#toc-open').onclick = () => { highlight(); toc.showModal(); };
    $('#detail-open').onclick = () => {
        const slide = activeSlide();
        $('#detail-title').textContent = slide.dataset.title;
        const body = $('#detail-body');
        body.replaceChildren(document.getElementById('detail-' + slide.id).content.cloneNode(true));
        body.querySelectorAll('.code').forEach(addCopy);
        body.querySelectorAll('a[href^="#p"]').forEach(link => link.addEventListener('click', () => detail.close()));
        for (const code of slide.querySelectorAll('.code')) {
            const copy = code.cloneNode(true);
            body.append(copy);
            addCopy(copy);
        }
        detail.showModal();
    };
    for (const dialog of [toc, detail]) {
        dialog.querySelector('.close').onclick = () => dialog.close();
        dialog.addEventListener('click', event => { if (event.target === dialog) dialog.close(); });
    }
    document.addEventListener('slidechange', highlight);
    highlight();
})();
