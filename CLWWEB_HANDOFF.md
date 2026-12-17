# CLWWEB 交付说明

> 交接对象：Antigravity
> 项目根目录：`clw-site/`
> 状态：布局与文案冻结，图片待替换

---

## 1. 技术栈与启动方式

| 项 | 说明 |
|---|---|
| 站点类型 | **纯静态 HTML + CSS**，无框架、无打包工具、无 npm 依赖 |
| 页面生成 | `scripts/build_site.py`（Python 3，仅标准库）— 改文案/结构后重新运行即可生成 22 个 HTML |
| 样式方案 | `style.css`（主样式）+ `type-tight.css`（排版微调覆盖） |
| 字体 | 自托管：Inter 300/400/500、Instrument Serif，位于 `fonts/` |
| 交互 | 无 JS 依赖。移动端菜单用原生 `<details>`，语言切换为静态文本 |

**本地运行**

```bash
python -m http.server 8081 --directory clw-site
# 打开 http://127.0.0.1:8081
```

**重新生成页面**

```bash
python scripts/build_site.py
```

**部署**

把 `clw-site/` 目录内容上传 Netlify（Drag & Drop 即可）。联系表单已接 Netlify Forms：`name="contact"`，提交后跳 `thanks.html`。

> 注意：仓库内**没有 `package.json`、没有 `.env.example`**，因为整站无 npm 依赖、无运行时环境变量。
> `scripts/` 下的图片处理脚本（`build_web_images.py`、`fill_from_library.py` 等）需要 Python `Pillow`，**仅离线处理图片时使用**，不影响站点运行。

---

## 2. 模块进度清单

### 【已完成】

| 页面 | 文件 | 说明 |
|---|---|---|
| 首页 | `index.html` | 首屏面板 + 品牌九宫格 + 服务 + 数据条 + 展厅 + 联系 |
| 关于 | `about.html` | 标题 + 双图 + 简介 + 数据条 + 团队墙 |
| 品牌列表 | `brands.html` | 3 列 × 3 行，卡片带品牌色标 |
| 服务列表 | `services.html` | 5 张上图下文卡片 |
| 展厅 | `showroom.html` | 双图 + 信息 + 6 图画廊 |
| 联系 | `contact.html` | 表单（Netlify）+ 联系信息 |
| 品牌详情 ×9 | `brand-<slug>.html` | 4 区块精简版：banner / 简介 / 三图 / 系列+参数 |
| 服务详情 ×5 | `service-<slug>.html` | banner / 简介 / 三图 / 流程 / 交付物 / 引言 / 为什么 |
| 辅助页 | `thanks.html`、`404.html` | — |

品牌 slug：`sabre` `studiom` `moutet` `opinel` `filt` `lagaline` `roger` `pillivuyt` `cuivre`
服务 slug：`events` `social` `ecommerce` `b2b` `showroom`

### 【进行中】

| 模块 | 停在哪一步 |
|---|---|
| 品牌页配图 | 目前用的是品牌图库里的**首图 + 3 张横排**，尚未按「热卖款」重新挑选 |
| 品牌色块 | 九个品牌已各有专属色（写在 `style.css` 末尾 `.b-<slug>`），色值目前是**人工调的**，未按产品图自动取色 |
| 服务页配图 | 首图与三图已用实体店照片，但每页另有 **3 处空白占位**（共 15 处）未填 |
| 社媒图 | `img/social/sabre/` 已有 5 张处理好的小红书截图（已去掉状态栏与关注按钮），**尚未接入页面** |

### 【未开始】

- 语言切换真实逻辑（现为「中 / EN」静态文字）
- 新闻 / 动态模块（首页无此区块）
- 隐私政策 / 使用条款页（页脚有链接文字，无页面）
- 品牌产品线详细页（现在只有品牌级详情）
- 表单收件邮箱配置（Netlify 后台设置）
- 域名与 ICP 备案

---

## 3. 图片资产核查表

**总原则：全站已不含任何 Pexels / Unsplash 图库图（已全部移除）。**

### 3.1 本地真实产品图（来自 `Z:\Home\1HOME-品牌图片分类`）

| 模块 | 代码位置 | 容器尺寸 | 文件 | 实际尺寸 |
|---|---|---|---|---|
| 品牌页 banner 大图 | `build_site.py → build_brand_page()` | 50% 宽 × 16:10 | `img/brands/<slug>-hero.jpg` | 2400×1000 |
| 品牌页 三图横排 | 同上 | 3 等分 × 3:2 | `img/brands/<slug>.jpg`、`<slug>-2.jpg`、`<slug>-3.jpg` | 1400×933 / 1200×800 |
| 品牌列表卡图 | `build_brands()` | 3 列 × 3:2 | `img/brands/<slug>.jpg` | 1400×933 |
| 首页品牌卡图 | `build_index()` | 同列表卡 | 同上 | 1400×933 |
| 首页首屏图 | `build_index()` | 面板右侧 3:2 | `img/brands/pillivuyt.jpg` | 1400×933 |

### 3.2 本地真实场景图（来自实体店 `Z:\Home\1-渠道组\...\Sabrepariss`）

| 模块 | 代码位置 | 容器尺寸 | 文件 | 实际尺寸 |
|---|---|---|---|---|
| 服务页 banner | `build_service_page()` | 50% 宽 × 16:10 | `img/store/*.jpg`（每服务 1 张） | 2000×1125 |
| 服务页 三图 | 同上 | 3 等分 × 1:1 | `img/store/*.jpg` | 2000×1125 |
| 服务列表 5 张缩略图 | `build_services()` | 3 列 × 3:2 | `img/store/*.jpg` | 2000×1125 |
| 展厅页 双图 | `build_showroom()` | 2 列 × 3:2 | `img/store/storefront.jpg`、`interior-wide.jpg` | 2000×1125 |
| 展厅页 画廊 | 同上 | 3 列 × 3:2 | `img/store/*.jpg` 6 张 | 2000×1125 |
| 关于页 双图 | `build_about()` | 2 列 × 3:2 | `img/store/interior-room.jpg`、`img/brands/opinel.jpg` | 2000×1125 / 1400×933 |

### 3.3 空缺待补

| 模块 | 代码位置 | 容器尺寸 | 数量 | 现状 |
|---|---|---|---|---|
| 服务页「流程旁」 | `build_service_page()` | 3:2 | 5 | `<figure class="media-blank"><span>流程配图待定</span>` |
| 服务页「引言旁」 | 同上 | 4:3 | 5 | `media-blank`，标签「客户/场景图待定」 |
| 服务页「为什么是我们」 | 同上 | 4:3 | 5 | `media-blank`，标签「图片待定」 |

### 3.4 已处理但未接入

| 素材 | 路径 | 尺寸 | 用途 |
|---|---|---|---|
| 小红书截图 ×5 | `img/social/sabre/sabre-1…5.jpg` | 1206×2472 | 可接入「社交内容」服务页 banner 与三图 |

### 3.5 Logo

| 品牌 | 文件 | 状态 |
|---|---|---|
| Sabre / Studio M' / Opinel / FILT / Roger | `img/logos/{sabre.png, studiom.png, opinel.svg, filt.png, roger.png}` | 图形标，可用 |
| Pillivuyt | `img/logos/pillivuyt.png` | **仅 129×29px**，高清需补 |
| Moutet / La Galine / Cuivres de France | — | **无图形标**，用文字替代（`.brand-wordmark`） |

### 3.6 团队照片

`img/team/*.jpg` 11 张，720×720，容器 4:5 裁切。**公司实为 13 人，缺 2 人照片。**

---

## 4. 遗留问题与下一步任务

### 当前状态

- **无 JS 报错**、无控制台错误（页面不加载 JS）
- 22 个 HTML 内部链接 **0 缺失**
- 唯一的占位是服务页的 **15 处 `media-blank`**（虚线框 + 文字标注）

### Antigravity 接手后最优先的 3 件事

1. **补服务页 15 处配图**
   把 `<figure class="media-blank">…</figure>` 替换为
   `<figure><img src="./img/store/xxx.jpg" alt="…" loading="lazy" /></figure>`
   容器比例：流程位 3:2，引言位与「为什么」位 4:3。

2. **品牌页换图 + 色块按产品取色**
   热卖款参考（已调研）：Sabre→Bistrot、Studio M'→Early Bird、Moutet→茶巾、Opinel→No.8、FILT→棉网兜 cabas、La Galine→蘑菇筷架、Roger→椭圆面包篮、Pillivuyt→Plissé、Cuivres→果酱锅 bassine。
   换图只需覆盖 `img/brands/<slug>.jpg` 与 `<slug>-hero.jpg`；色值改 `style.css` 末尾 `.b-<slug> { --tint: …; }`。

3. **补联系方式与团队信息**
   `contact.html` 目前只有表单，缺邮箱 / 电话 / 详细地址；团队缺 2 人（资料表 13 人，站点 11 人）及 2 人职位。

### 其它待办（优先级较低）

- 接入 `img/social/sabre/` 5 张社媒图到「社交内容」页
- 语言切换真实实现（需英文/法文文案）
- 隐私政策与条款页
- 表单收件邮箱在 Netlify 后台配置
