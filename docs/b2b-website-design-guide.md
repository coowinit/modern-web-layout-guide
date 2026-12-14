# B2B 网站布局与业务决策

设计以采购任务而非布局潮流驱动。下表是建议，不是已验证的转化率结论。

| 页面 | 任务 | 布局 | 验收 |
|---|---|---|---|
| 首页 | 定位与信任 | Hero+Bento+Grid | 能找到产品入口 |
| 分类 | 筛选型号 | Sidebar+Grid | 能重置筛选 |
| 详情 | 理解规格 | Split+Gallery+Table | 规格可查 |
| 工程案例 | 建立信任 | Masonry+Editorial | 案例有真实证据 |
| 技术专题 | 理解工艺 | Sticky+Zigzag | 无动画可读 |
| 参数比较 | 比较选型 | Table | 单位与字段一致 |
| 博客列表 | 发现内容 | Grid | 分类可达 |
| 博客详情 | 阅读 | 单列+TOC | 标题语义正确 |
| 安装指南 | 完成操作 | 文档+Stepper | 步骤完整 |
| 联系询盘 | 联系 | Form+CTA | 错误可修复 |
| 配置器 | 选择组合 | Configurator | 无效组合解释 |
| 客户评价 | 了解体验 | Grid/Masonry | 来源与真实性清楚 |

## 设计与数据

首页并非唯一入口，搜索访问者可能直接进入产品详情。每个页面应具备下一步行动和可访问链接，避免将主要信息仅存在于动画或弹窗。案例 SVG 是概念说明，不应作为真实工程证据。产品参数需要业务审核。

改版前记录任务完成率、有效询盘量及流量来源；改版后按可比周期观察并控制季节、渠道、投放因素。CWV 的 LCP≤2.5s、INP≤200ms、CLS≤0.1 是良好阈值，需看真实访问数据第75百分位，不保证排名或 AI 引用。

参考：[Google Search Central](https://developers.google.com/search/docs)、[web.dev Web Vitals](https://web.dev/articles/vitals)、[独立首页案例](../examples/index.html)。
