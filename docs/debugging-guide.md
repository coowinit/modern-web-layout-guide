# 布局排查与组件验收

先复现，再定位规则，再最小修改，最后回归。不要先加 !important 或 overflow:hidden。

| 症状 | 排查顺序 | 验收 |
|---|---|---|
| 卡片超宽 | Computed 尺寸 → box-sizing → padding/border → min-width → 长字符串 | 320px 无页面横滚 |
| 图解超出幻灯片 | 视口可用高度 → Grid 轨道 → 图片比例 → 页脚 | 桌面无裁切，手机自然滚动 |
| 容器查询不生效 | 祖先 container-name/type → 内容盒宽度 → 匹配规则 → 层叠 | 419/420/421px 实际行为 |
| sticky 无效 | 祖先 overflow → inset → 容器高度 → 滚动范围 | 首末内容可达 |
| 浮层被遮挡 | 祖先层叠上下文 → z-index → overflow → top layer | 焦点与关闭行为 |
| RTL 异常 | dir/lang → 逻辑属性 → JS 初始化与方向更新 | 双方向、长译文、键盘 |
| 本地打开目录 | 检查相对链接是否包含 index.html | file:// 和 HTTP 均可打开 |
| 多实例互相干扰 | 全局 ID、查询作用域、重复监听、销毁 | 两实例独立、销毁后无更新 |

## 开发流程
1. 写出用户任务、输入、输出、异常状态。
2. 优先语义 HTML 和正常文档流；再选择 Grid/Flexbox 等。
3. 使用 DevTools 的 Grid/Flex overlay 与 Computed 检查实际尺寸。
4. 核对设计变量与作用域；不要将命名空间误认为完整隔离。
5. 测试空数据、长内容、键盘、RTL、窄屏及真实主题环境。
6. 保存复现条件、修复、回归脚本和 README。

## 官方依据
- [WCAG 2.2](https://www.w3.org/WAI/WCAG22/Understanding/)，[Reflow](https://www.w3.org/WAI/WCAG22/Understanding/reflow)
- [Google 生成式搜索优化指南](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide)：基础 SEO、有价值内容和清晰技术结构优先；没有专门的生成式搜索 schema 要求。
- [Web Vitals](https://web.dev/articles/vitals)：区分实验室测量与真实用户数据。
