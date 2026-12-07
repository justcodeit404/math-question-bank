# 考研数学题库

本地静态数学题库系统，支持题目浏览、搜索、练习、抽检和质检。

已收录：**3549 道题目** · **7 本题册** · **118 个章节**

## 在线预览

部署在 GitHub Pages（如已开启）：https://justcodeit404.github.io/math-question-bank

本地使用：双击 `启动题库.bat`。

## 功能

- 按章节、题型、特征筛选题目
- 搜索题干、公式、章节
- 练习模式 + 进度记录
- 题目详情页查看原图
- 自动质量检查（KaTeX 错误、图片缺失、重复 ID 等）
- 单题/多题人工抽检

## 跨设备同步

从平台 `/banks/math/` 打开时，掌握标记按「平台最新覆盖」同步：先补推本地队列，再拉取平台；未推送的本地标记优先，不会被平台旧值覆盖。同步队列落盘，刷新/断网不丢；切回标签页会自动再拉一次。后端同步条目可带真实 `is_correct`，掌握标记与作答对错分开存储。

## 快速开始

```bash
# 1. 安装依赖
pip install -r requirements.txt

# 2. 启动本地服务器
python scripts/server.py

# 3. 浏览器打开 http://localhost:8123
```

Windows 用户也可以直接双击：

- `启动题库.bat` — 打开首页（等同 `python scripts/server.py`）

## 项目结构

```
.
├── index.html                      # 首页
├── stats.js                        # 首页统计数据源
├── 660题/                          # 《数学基础过关660题》
├── 880题/                          # 《李林880题》
├── 1000题/                         # 《张宇1000题》
├── 大学深埋/                        # 《大学深埋做题本》
├── 李永乐六套卷/                    # 《2027数学决胜冲刺6套卷·数学二》（答案源缺印刷18-19页）
│   └── math-bank/
├── 李林六套卷/                      # 《2027李林数学冲刺预测6套卷·数学二》
│   └── math-bank/
│       ├── data.js                 # 题库数据（由脚本生成）
│       └── images/                 # 题目/答案图片
├── 张宇四套卷/                      # 《2027张宇考研数学预测四套卷·数学二》（88 题）
│   └── math-bank/
│       ├── data.js                 # 题库数据（由脚本生成）
│       └── answer_crops/           # 逐题答案裁图
├── 历年真题/                        # 数学二历年真题（2010–2026，17 套；2022 年 6 题原书缺解析，由 AI 解答补齐）
│   └── math-bank/
├── templates/
│   └── math-bank.html              # 统一 viewer 模板（唯一源码）
├── scripts/                        # 核心脚本
│   ├── normalize_schema.py         # 统一 questions.json schema
│   ├── generate_data_js.py         # 生成 math-bank/data.js
│   ├── generate_viewer.py          # 从模板生成 math-bank/index.html（静态部署用）
│   ├── quality_check.py            # 生成质量报告
│   ├── migrate_660_images.py       # 迁移 660 图片到题库目录
│   ├── detect_question_boxes_660.py# 检测 660 题号色块
│   ├── extract_660_minimax.py      # 用 MiniMax 视觉模型提取题目
│   ├── fix_quality_issues.py       # 批量修复数据质量问题
│   └── server.py                   # 本地 HTTP 服务器（运行时从模板渲染 viewer）
├── schemas/
│   └── question-v1.md              # 统一 JSON schema 说明
├── vendor/katex/                   # 本地 KaTeX（离线可用）
├── temp/                           # 临时文件、报告、备份
└── requirements.txt                # Python 依赖
```

## 核心脚本用法

### 统一数据格式

```bash
python scripts/normalize_schema.py
```

把题册的 `questions.json` 转成统一格式，并补齐 `uid`、`question_count` 等字段（李永乐六套卷由 `build_liyongle6.py` 直接生成统一格式）。

### 生成 viewer 数据

```bash
python scripts/generate_data_js.py --bank all
```

从 `questions.json` 生成各题库的 `math-bank/data.js`，并自动更新缓存戳。

### 生成 viewer 页面（静态部署用）

```bash
python scripts/generate_viewer.py --bank all
```

本地 `scripts/server.py` 会从 `templates/math-bank.html` 动态渲染，无需运行本脚本；但平台 `/banks/math` 是静态挂载、服务的是生成的 `math-bank/index.html`——**改模板后必须跑本脚本重出各册**（自动按内容 hash 打 `data.js?v=` 缓存戳），GitHub Pages 等静态托管同理。

### 质量检查

```bash
python scripts/quality_check.py --book 660题
python scripts/quality_check.py --book 880题
python scripts/quality_check.py --book 1000题
python scripts/quality_check.py --book 大学深埋
```

生成 `temp/reports/quality_report_*.html`，可检测：

- KaTeX 语法错误
- 未闭合 `$`
- Unicode 数学符号
- 图片文件缺失
- 重复 ID

## 新增题库流程

1. 在根目录新建题库文件夹，例如 `新题库/`
2. 准备 `新题库/questions.json`，格式见 `schemas/question-v1.md`
3. 如有原图，放入 `新题库/pdf_images/`；如有裁剪图，放入 `新题库/math-bank/images/`
4. 在 `scripts/generate_data_js.py` 的 `BANK_CONFIG` 里添加配置
5. 生成数据（本地 server 会自动渲染 viewer）：
   ```bash
   python scripts/generate_data_js.py --bank 新题库
   ```
   如需静态部署，再运行 `python scripts/generate_viewer.py --bank 新题库`。
6. 更新 `index.html` 首页中的书卡片
7. 更新 `stats.js`（由 `generate_data_js.py` 自动生成；同一命令会把首页的 `stats.js?v=<内容哈希>` 戳一起刷新，不要手改成裸 `stats.js`，否则浏览器会沿旧统计显示“数据加载失败”）

李永乐六套卷的重建入口为 `scripts/build_liyongle6.py`，行框缓存由通用 `exam-paper-bank-intake/scripts/ocr_layout.py` 生成。答案源 PDF 缺印刷第 18–19 页，模拟三第 4–9 题无答案图，第 10 题仅有续页解析；这 7 题会由 `enhanced_quality_audit.py` 标记为 `answer_incomplete`，不能用其他题答案补齐。

张宇四套卷的重建入口为 `scripts/build_zhangyu4.py`：题面来自 `tools/ocr_gpu.py` 逐页 OCR，答案裁图用 `exam-paper-bank-intake/scripts/ocr_layout.py` 行框。解析册套标题写作「数学（二）预测卷（三）试题答案及评分参考」而不是「第三套」，标题定位和裁图截断都按这个写法；第三套第 14 题的「答 应填」行被行框识别成乱码，脚本按预期纵坐标回填（`MARKER_OVERRIDES`），重跑行框后若该页版式变化会直接报错，不会静默裁错。

李林六套卷的重建入口为 `scripts/build_linliu6.py`，答案行框由通用 `exam-paper-bank-intake/scripts/ocr_layout.py` 生成。原书每套 5 页，解析套标题页不按固定页距排列；第 37 页同时含第三套尾题和第四套开头，生成脚本会按标题坐标截断，不能按“每套 12 页”硬编码。

历年真题（2010–2026）的重建入口为 `scripts/build_zhenti.py`：真题走 `tools/ocr_gpu.py` 页面 OCR，答案裁图按来源分流（03 详解/2023 速查/2024 合册/2026 iqihang 用 PDF 文字层坐标，jingwei 扫描详解用 `ocr_layout.py` 行框）。2022 年详解源（03 文件夹版）第 2、3、5、13、14、15 题无内联答案，由 AI 解答补齐（`AI_ANSWERED`，解答图由 `temp/zhenti-math2/answer-gen.html` 渲染，不走原书裁图）。注意：jingwei 的 2016 详解实为 2014 内容（贴错标签）、2022 详解实为多年混编分类解析，这两年的详解都必须用 03 文件夹版本。

## 从 PDF 提取题目（以 660 为例）

```bash
# 1. PDF 转页面图
python scripts/pdf_to_images_660.py

# 2. 检测题号色块
python scripts/detect_question_boxes_660.py --subject math

# 3. 用 MiniMax-M3 视觉模型提取题目
set MINIMAX_API_KEY=你的key
python scripts/extract_660_minimax.py --subject math --build-questions
```

> 660 高数/线代共用同一套脚本，通过 `--subject math|linear` 区分。

## 数据规范

统一后的 `questions.json` 主要字段：

| 字段 | 说明 |
|---|---|
| `uid` | 全局唯一标识 |
| `id` | 原始显示题号 |
| `type` | 选择题 / 填空题 / 计算题 / 证明题 |
| `content` | 题干，数学公式用 `$...$` 包裹 |
| `options` | 选择题选项 `{A, B, C, D}` |
| `sub_questions` | 子问题数组 |
| `page` | PDF 页码 |
| `chapter` | 章节名 |
| `has_image` | 是否含图 |
| `image_ref` | 图片引用 `{cropped, page, note}` |

完整规范见 `schemas/question-v1.md`。

## 技术栈

- 前端：原生 HTML / CSS / JavaScript + KaTeX（本地 vendor，离线可用）
- 数据：JSON + 自研 Python 脚本流水线
- OCR / 视觉提取：MiniMax-M3
- 本地服务器：`scripts/server.py`（8123，动态渲染 viewer）

## 贡献与备份

- 关键脚本写入 `questions.json` 前会先写临时文件再原子替换，降低数据损坏风险
- 数据修改会自动备份到 `temp/backups/`
- PDF 文件、原始页面图、裁剪图已加入 `.gitignore`，不进入 Git 仓库
- 提交前请运行 `quality_check.py` 确保 0 问题

## License

仅供个人学习使用。
