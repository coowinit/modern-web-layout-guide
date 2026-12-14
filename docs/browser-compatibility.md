# 浏览器兼容性与技术选型

维护日期：2026-12-14。此表是选型策略，不是最低浏览器版本认证；发布前按目标浏览器重新核对 MDN compatibility tables，并实际测试。当前仅有 Chromium 回归记录。

| 技术 | 推荐用途 | 回退与检查 |
|---|---|---|
| Flexbox / Grid | 主布局 | 正常文档流；长文本与轨道收缩 |
| CSS variables | 设计变量 | 必要的静态默认值；前景与背景成对 |
| clamp / aspect-ratio | 流体尺寸、媒体占位 | 普通字号、明确图片宽高 |
| Logical properties | 多语言 | 根据目标浏览器决定物理属性回退；测试 RTL |
| Container queries | 组件响应式 | 默认单列；测试实际内容宽度临界点 |
| Subgrid | 共享轨道 | 普通 Grid 或 Flexbox；不要在回退中保留多余跨行 |
| :has / nesting / layers | 样式组织 | 明确状态类、展开选择器、核对层优先级 |
| Scroll snap | 横滑 | 普通 overflow 滚动和导航 |
| Dialog / Popover | 浮层 | 保留可访问的普通内容或替代交互 |
| Anchor positioning | 浮层增强 | 常规定位；使用 @supports |
| View transitions / scroll-driven animation | 体验增强 | 直接切换状态；尊重 reduced motion |
| Grid Lanes / scroll-state queries | 研究 | 不作为默认依赖；核查当前语法和支持情况 |

参考：[MDN Container Queries](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Containment/Container_queries)、[MDN Subgrid](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Grid_layout/Subgrid)、[Chrome CSS layout guidance](https://developer.chrome.com/docs/modern-web-guidance/guides/css/css-layout)。本轮核查了这三项参考资料的相关内容，未逐项核实最低版本及所有新增链接。

2026-12-14 核查：[Grid Lanes](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Grid_layout/Grid_lanes) 有限可用；[Baseline](https://web.dev/baseline) 记录尺寸容器查询与 Subgrid 在2023年达到 Newly available。
