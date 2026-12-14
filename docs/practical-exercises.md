# 五项综合实战任务

每项先写需求、约束、方案比较，再实现最小版本。不要先复制完整答案；记录预测、实际结果与最小修复。

## 01 产品卡片系统
需求：六个不同标题长度的产品，支持窄屏。约束：不依赖框架、规格不截断。比较 Flex/Grid/Subgrid；先实现 Grid，再尝试共享标题和描述轨道。验收：320px 无页面横向溢出，同行按钮合理对齐，长型号可读。常见错误：固定卡片高度裁切。参考 [Subgrid](../examples/subgrid.html)。

## 02 企业首页
需求：品牌、产品、差异化、案例和询盘入口。约束：仅 SVG，静态原型。先画两个方案，按采购任务选 Hero、Grid、Bento。验收：三种屏宽、键盘操作、禁用 JS 后核心内容仍可读；CTA 不冒充真实提交。参考 [商业案例](../examples/index.html)。

## 03 产品配置器
需求：四种颜色与两种规格，至少一种不兼容组合。约束：状态与数据分离。使用稳定 ID，先验证组合再修改 SVG。验收：每种有效组合更新预览与名称；无效组合提示并保持有效状态。常见错误：仅改变按钮颜色而未更新业务状态。

## 04 国际化组件
需求：同一产品组件支持 LTR/RTL 和窄容器。约束：不复制两套结构。比较逻辑属性和物理属性；切换 dir，处理混合方向型号。验收：两种方向、419/420/421px、长文字、键盘顺序。参考 [RTL](../examples/rtl.html)。

## 05 WordPress 迁移
需求：将产品组件嵌入两个区块，独立配置。约束：不影响宿主主题，不引入重复库。比较 shortcode 与区块（按项目选择），PHP 负责数据校验与转义，JS 负责局部事件。验收：两个实例、重复初始化、销毁、异常数据、Bootstrap 宿主、键盘。真实环境自行测试，不属于静态示例已通过范围。参考 [综合组件](../examples/product-component.html)。

# 分阶段提示与参考方案

先独立完成，再对照以下方案。参考片段不是五套生产级应用。

## 实战 01 · 产品卡片

阶段一：使用 `article` 包含标题、规格、图片与按钮，先用六条不同长度的数据验证 DOM 顺序。阶段二：外层 Grid 自动排布；阶段三：卡片内部 Grid 或 Flex 保持操作区域对齐。阶段四：引入设计变量、验证窄屏。

```css
.products { display: grid; gap: 16px; grid-template-columns: repeat(auto-fit, minmax(min(100%, 220px), 1fr)); }
.product { display: flex; flex-direction: column; min-width: 0; overflow-wrap: anywhere; }
.product button { margin-block-start: auto; }
```

解析：Flex 适合将按钮推到底部；若标题、规格也要跨卡片共享轨道，再使用 Subgrid。参考 [可运行示例](../examples/subgrid.html)。分别以两个和六个项目测试，并记录实际列宽。

## 实战 02 · 企业首页

阶段一：画品牌、产品发现、信任、询盘四个区块；阶段二：设计 Hero 和等宽产品列表；阶段三：只将明确具有主次关系的优势放进 Bento；阶段四：验证手机端阅读顺序和 CTA。

参考方案：`header → main → hero → product-list → advantages → applications → contact → footer`。每个 section 有语义标题；产品入口采用实际链接，询盘原型不模拟已提交成功。参考 [独立商业案例](../examples/index.html)。用三种宽度比较模块顺序，邀请他人完成查找产品任务。

## 实战 03 · 产品配置器

阶段一：定义合法组合；阶段二：以 ID 保存当前选择；阶段三：更新 SVG 与文本；阶段四：验证无效组合不会破坏当前状态。

```js
const combinations = { oak: ['standard', 'wide'], grey: ['standard'] };
let state = { color: 'oak', size: 'standard' };
function select(color, size) {
    if (!Object.hasOwn(combinations, color) || !combinations[color].includes(size)) return false;
    state = { color, size };
    return true;
}
```

解析：调用者收到 false 时显示原因，并保留原有有效组合；返回 true 后才渲染场景。将颜色和规格按钮的选中状态与 state 同步。参考 [P22](../presentation/index.html#p22) 和 [数据驱动组件](../examples/product-component.html)。逐一测试四种组合及未知 ID。

## 实战 04 · 国际化组件

阶段一：编写一份语义 HTML；阶段二：以 `dir` 切换阅读方向；阶段三：以容器宽度决定图文排列；阶段四：测试长型号与混合方向。

```css
.preview { container: product / inline-size; }
.product { display: grid; padding-inline: 12px; text-align: start; }
@container product (min-width: 420px) {
    .product { grid-template-columns: repeat(2, minmax(0, 1fr)); }
}
```

解析：父容器 `.preview` 与被查询元素 `.product` 必须分开；型号可用 `bdi` 隔离方向。参考 [RTL 示例](../examples/rtl.html) 与 [P42](../presentation/index.html#p42)。分别测试 419、420、421px 的容器内容宽度。

## 实战 05 · WordPress 迁移

阶段一：将纯前端组件拆为独立资源；阶段二：PHP 校验产品字段并输出数据；阶段三：JS 按根节点初始化；阶段四：在真实主题与 Bootstrap 宿主验收。

```php
// 示例：在实际 shortcode / block render callback 中，$products 已完成字段校验。
$json = wp_json_encode( $products );
if ( false !== $json ) {
    echo '<div class="wem-products" data-products="' . esc_attr( $json ) . '"></div>';
}
```

解析：通过 enqueue 管理资源，避免每实例重复加载；JS 读取 dataset 后再次校验，使用 textContent 安全渲染。参考 [综合组件](../examples/product-component.html) 和 [宿主验收步骤](host-testing.html)。实际 WordPress PHP 代码需在站点环境验证，本示例未执行 PHP 或接入询盘服务。
