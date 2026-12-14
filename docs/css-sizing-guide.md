# CSS 尺寸与空间分配指南

## 约束链

视口提供页面可用空间，父容器扣除 padding/border 后给布局分配内容盒，Grid/Flex 再分配轨道，内容自身尺寸反向约束轨道。百分比宽度一般相对包含块；vw 相对视口；cqi 相对查询容器的 inline-size（无可用查询容器时采用小视口对应尺寸）。

## 可计算示例

1200px 内容宽、12 列、24px gap：单列 (1200−11×24)/12=78px；跨六列 6×78+5×24=588px。容器 760px、最小列宽 220px、gap 24px：理想列数 floor(784/244)=3；auto-fit 在内容较少时折叠空轨道。

`width:200px;padding:20px;border:4px solid` 的 content-box 外宽 248px；border-box 外宽 200px、内容宽 152px（不含 margin）。当 padding/border 已超过指定宽度时，内容盒不能为负。见 [盒模型实验](../examples/box-model.html)。

## 内在尺寸与常见故障

- `min-content` 与断行机会有关；`max-content` 是无主动折行时的理想尺寸。
- `1fr` 在普通 Grid 中可受自动最小值限制，`minmax(0,1fr)` 可允许轨道收缩，但内容仍可能溢出。
- Flex 子项 `min-width:0` 可解除自动最小宽限制；长字符串用 `overflow-wrap:anywhere` 等适当处理。
- 图片 `aspect-ratio` 提供首选比例，`object-fit` 控制替换内容的适配方式。
- sticky 依赖滚动祖先、阈值及足够可用空间；z-index 不能跨层叠上下文直接比较。

## 响应机制

Media Queries 处理页面级断点；Container Queries 处理复用组件。通过实际内容测量决定断点，测试临界值前后 1px。查询尺寸条件不提高选择器优先级。`clamp(24px, calc(16px + 2vw), 48px)` 在 400px 以下受下限、1600px 以上受上限约束。

参考：[MDN CSS sizing](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Box_sizing)、[MDN Subgrid](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Grid_layout/Subgrid)、[web.dev Baseline](https://web.dev/baseline)。专题链接除本轮标注核查项外尚未逐条在线验证。
