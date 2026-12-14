# 2027–2030 技术趋势研究

核查日期：2026-12-14。以下区分事实、判断与预测，不提供未经验证的市场份额排名。

| 事实 | 依据 | 开发决策 |
|---|---|---|
| 尺寸容器查询 2023年2月达到 Baseline Newly available | [web.dev Baseline](https://web.dev/baseline) | 组件级适配，仍看目标浏览器 |
| Subgrid 2023年9月达到 Baseline Newly available | 同上 | 对应内容轨道对齐，保留回退 |
| Grid Lanes 使用 display:grid-lanes，有限可用 | [MDN](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Grid_layout/Grid_lanes)、[WebKit](https://webkit.org/blog/17660/introducing-css-grid-lanes/) | 渐进增强，勿作为唯一方案 |

Baseline Newly available 是核心浏览器互操作里程碑，不等于所有存量设备支持。支持语法也不等同于完整行为无缺陷。

## 长期规律与判断

信息层级、语义、性能、可访问性、任务完成和模块复用是长期设计约束。浏览器原生布局与交互增强可能减少部分手写 JS，但需要验证真实使用场景。

## 预测及验证

生成式 UI、对话式选型、任务驱动界面可能扩展，但未来采用率不确定。观察实际用户任务完成率、错误率、延迟、维护成本及数据可靠性；不以演示效果代替业务验证。普通导航、内容与表单需保留。每半年复核官方资料，并记录技术状态改变、回退方案与是否实际采用。
