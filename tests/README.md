# 回归测试

运行 `python tests/check-links.py`（Python 标准库）。浏览器测试需 `pip install playwright` 和 `python -m playwright install chromium`；也可通过环境变量 `CHROMIUM_PATH` 指定 Chromium 路径。

- `python tests/check-layout.py`：四种视口逐页输出布局测量值，检查横向溢出、桌面纵向滚动、页脚及 fit-overflow。
- `python tests/check-interactions.py`：八个实验的代表性操作、P42 临界值与导航。

浏览器脚本采用内联资源运行，不能替代本地文件协议、真实部署、打印或跨浏览器验收。
- `python tests/check-knowledge.py`：搜索、章节、无结果、重置以及四个新增独立示例，使用内联资源。

`python tests/check-comprehensive.py`：产品状态、生命周期、四种瀑布流模式及回退。

- `check-learning.py`：自测、自动网格、响应式堆叠、独立 JSON 数据、异常恢复及生命周期。

- `python tests/check-detail-content.py`：防止知识详情标题后缺失正文（标准库）。此检查不能替代知识准确性审核。
