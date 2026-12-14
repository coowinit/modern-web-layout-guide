# 可复用组件开发指南

贯穿 P51–P55：[产品组件综合案例](../examples/product-component.html)。

| 阶段 | 交付 | 验收 |
|---|---|---|
| 需求 | 产品列表、选择行为、异常说明 | 明确不接真实采购 |
| 结构 | 标题、SVG、规格、按钮、反馈区 | 键盘可操作 |
| 样式 | 根节点命名空间、响应式 Grid | 不改宿主全局样式 |
| 数据 | 稳定 ID、文本字段、禁用标志 | 校验类型与重复 ID |
| 状态 | 请求状态与产品选择集合分离 | 空、错、加载可恢复 |
| 生命周期 | init、render、destroy、重建 | 两实例独立，重复初始化无重复事件 |

## 状态设计

请求状态 ready/loading/empty/error 互斥；selected 和 disabled 属于条目状态，可与 ready 共存。教学案例通过按钮模拟状态，不发送网络请求。真实请求需 AbortController 或请求版本号避免旧响应覆盖新结果；销毁时清理计时器、观察器、监听器。

使用 textContent 输出不可信文本，不直接拼接 innerHTML。配置决定规则，数据是业务记录，状态是当前运行结果。组件事件可暴露选中 ID，宿主决定如何处理询盘。真实 WordPress 迁移需要服务端权限、nonce（适用时）、输入校验和输出转义。

## 隔离与验证

根类约束向外污染但无法完全阻止外部选择器与继承。Bootstrap 的 .card、.row 等通用类需避免。独立静态案例不能替代真实主题兼容测试。通过 [层叠实验](../examples/cascade.html) 重现同优先级后置覆盖，再通过 [多实例](../examples/multi-instance.html) 理解监听清理。

参考：[Atomic Design](https://atomicdesign.bradfrost.com/)、[WCAG 2.2](https://www.w3.org/TR/WCAG22/)、[MDN Cascade](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Cascade/Introduction)。
