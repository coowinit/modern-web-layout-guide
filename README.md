# 现代网页布局与组件设计指南

Modern Web Layout & Component Design Guide · 2026–2030

> 从理解设计到独立创造。研究网页布局、视觉设计、现代 CSS、组件工程化与商业应用。

**当前版本：v0.9.0 · 发布前验收候选版（60 / 60 页，8 / 8 实验）**

## 快速开始

解压后打开 `index.html`，推荐在项目目录运行 `python -m http.server 8000`，访问 `http://localhost:8000/`。静态站点无需构建依赖。

## 四个学习入口

- [知识幻灯片](presentation/index.html)：P01–P60 完整章节、章节目录、知识详情、代码复制、阅读与演示切换。
- [布局图鉴](index.html#patterns)：首页静态线框预览，禁用 JavaScript 仍可访问入口。
- [交互实验室](playground/index.html)：Grid、Flexbox、Bento、Container Queries、流体字号、图片比例、Design Tokens、图片对比。
- [开发参考手册](docs/index.html)：设计规范与维护路线。

另有 [B2B 官网概念案例](examples/index.html)，未接入真实业务表单。

## 文件组织

```text
index.html                 项目首页
presentation/index.html    知识幻灯片
playground/index.html      八个交互实验
examples/index.html        B2B 概念案例
assets/css/                tokens、base、components、playground、presentation、print
assets/js/                 幻灯片导航、知识抽屉、实验逻辑
assets/images/             原创建筑 SVG 插画
docs/                      规划、设计、质量与参考资料
```

## 维护与项目边界

知识库负责原理与实验，成熟组件可迁移到 [responsive-html-templates](https://github.com/coowinit/responsive-html-templates)，再服务 WordPress。本站未引入 Bootstrap；组件迁移前仍需进行样式隔离和多实例测试。

- [路线图](docs/roadmap.md)
- [设计规范](docs/design-system.md)
- [质量清单](docs/quality-checklist.md)
- [参考资料](docs/references.md)
- [本版检查记录](docs/review-v0.9.0.md)

## 限制

60 页知识体系已补齐，八个实验已实现。知识图解并非每页都是独立可交互组件。图片为原创概念插画，并非真实摄影或网站截图。桌面以 16:9 为参考，内容过多可自然伸展；打印分页、跨浏览器及完整无障碍仍需验收。尚未选定开源许可证。


### 本地文件预览

直接打开根目录 `index.html` 即可。所有内部页面入口显式使用 `index.html`，兼容 `file://`、本地 HTTP 服务与 GitHub Pages。

## 开发测试

- [Subgrid 完整示例](examples/subgrid.html)
- [回归测试说明](tests/README.md)
- 下一阶段：完成待验收项并确认许可证，再正式发布 v1.0.0。

## 视觉素材

采用 [本地原创 SVG 与 HTML/CSS](docs/visual-sources.md)，支持适用图解放大查看，不引入真实摄影。

## v0.6.0 深度学习与调试

首页支持关键词、页码及章节筛选；禁用 JS 时保留全部静态链接。60 页详情均新增专属选型、常见错误及验收任务。

- [盒模型](examples/box-model.html) · [RTL](examples/rtl.html) · [层叠排查](examples/cascade.html) · [多实例](examples/multi-instance.html) · [Subgrid](examples/subgrid.html)
- [技术选型与浏览器兼容](docs/browser-compatibility.md) · [布局调试指南](docs/debugging-guide.md)
- [本轮测试说明](docs/review-v0.6.0.md)

## v0.7.0 专题学习与综合实战

- [布局选型](docs/layout-selection-guide.md) · [设计原则](docs/design-principles.md) · [CSS 尺寸](docs/css-sizing-guide.md)
- [组件工程化](docs/component-development-guide.md) · [B2B 网站设计](docs/b2b-website-design-guide.md)
- [五项实战任务](docs/practical-exercises.md) · [技术趋势](docs/technology-trends.md)
- [产品组件综合案例](examples/product-component.html) · [瀑布流比较](examples/masonry.html)

## 教学体系

- [三条学习路线](docs/learning-path.html) · [20 道自测](docs/self-check.html) · [五项实战解析](docs/practical-exercises.html)
- [自动网格自测](examples/grid-study.html) · [六种响应式策略](examples/responsive-strategies.html) · [产品数据与状态](examples/product-component.html)
- Markdown 为专题文档源，修改后运行 `python tools/build-docs.py`（开发期依赖 `mistune` 3.x）。已生成的 HTML 无需依赖即可阅读。
- 发布候选阶段：完成本地静态检查和 Chromium 内联回归；实际部署、跨浏览器、打印及宿主验收仍待完成。
