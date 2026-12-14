# 布局选型指南

先明确内容是否同类、顺序是否重要、是否需要比较、用户是否需要操作，再确定布局。下表是设计判断，不是转化率数据。

| 任务 | 首选 | 替代 | 不适用条件 |
|---|---|---|---|
| 同类产品浏览 | Grid | Flex wrap | 不宜随机跨列 |
| 主次卖点 | Bento | 图文分栏 | 所有条目同权重 |
| 工程图片 | Columns / Masonry | Grid | 严格行序时避免 Columns |
| 技术阅读 | 单列 + TOC | 文档三栏 | 移动端侧栏需收纳 |
| 材料配置 | Configurator | 静态色板 | 无可靠组合数据时不做复杂配置 |
| 参数比较 | Table | Grid | 不要用不同字段的卡片假装可比较 |
| 品牌介绍 | Hero + Editorial | Split | 不宜遮挡关键信息 |
| 长技术叙事 | Sticky / Zigzag | 静态章节 | 动画不可阻断阅读 |

## 六种响应式策略

| 策略 | 实现片段 | 验收 |
|---|---|---|
| 重排 | `repeat(auto-fit,minmax(min(100%,220px),1fr))` | 卡片不溢出 |
| 缩放 | `font-size:clamp(1rem,2vw,2rem)` | 放大文字仍可读 |
| 堆叠 | `flex-direction:column` + 宽屏 row | DOM 顺序自然 |
| 重组 | `grid-template-areas` | 键盘与阅读顺序合理 |
| 收纳 | `details` 或原生 `dialog` | 可退出、焦点可恢复 |
| 横滑 | `overflow-x:auto; scroll-snap-type:x proximity` | 所有内容可到达 |

## 瀑布流实现比较

普通 Grid 行轨道共享；Columns 按列排版；JS 最短列算法需处理尺寸变化与焦点顺序；Grid Lanes 由浏览器完成紧凑排列，但支持有限。用 [独立实验](../examples/masonry.html) 比较。不要使用视觉顺序代替 DOM 顺序。

```css
.gallery { display:grid; grid-template-columns:repeat(3,minmax(0,1fr)); gap:12px; }
@supports (display:grid-lanes) {
    .gallery { display:grid-lanes; }
}
```

此为片段，生产版需补充响应式列数。参考 [MDN Grid Lanes](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Grid_layout/Grid_lanes)（2026-12-14 核查）。
