'use strict';
(() => {
    const panel = document.querySelector('#guide-filter');
    if (!panel) return;
    const search = panel.querySelector('#guide-search');
    const chapter = panel.querySelector('#guide-chapter');
    const count = panel.querySelector('#guide-count');
    const cards = [...document.querySelectorAll('.gallery-item')];
    function update() {
        const terms = search.value.trim().toLowerCase().split(/\s+/).filter(Boolean);
        let visible = 0;
        for (const card of cards) {
            const haystack = (card.textContent + ' ' + card.dataset.keywords).toLowerCase();
            card.hidden = !(terms.every(term => haystack.includes(term)) && (!chapter.value || chapter.value === card.dataset.chapter));
            if (!card.hidden) visible++;
        }
        count.textContent = visible ? `显示 ${visible} / ${cards.length} 项` : '没有匹配结果，请调整搜索或章节。';
    }
    search.addEventListener('input', update);
    chapter.addEventListener('change', update);
    panel.querySelector('#guide-reset').addEventListener('click', () => {
        search.value = ''; chapter.value = ''; update(); search.focus();
    });
    panel.hidden = false; update();
})();
