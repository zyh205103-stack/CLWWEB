# CLW 官网项目交付包（Handover to Codex）

> 生成日期：2026-12-17  
> 项目名称：成都常陆屋商贸有限公司官方网站（`CLW · ARTS DE LA TABLE · DEPUIS 2015`）  
> 项目根目录：`C:\Users\zyh\Documents\deepseek-harness\default-workspace\clw-site`  
> 历史交接参考：`C:\Users\zyh\Documents\deepseek-harness\default-workspace\clw-site\CLWWEB_HANDOFF.md`

---

## 1. 工作区边界与绝对铁律（必读）

1. **当前所有开发与修改只在预览版中进行**：
   - 预览首页：`C:\Users\zyh\Documents\deepseek-harness\default-workspace\clw-site\layout-fiskars.html`
   - 预览二级页目录：`C:\Users\zyh\Documents\deepseek-harness\default-workspace\clw-site\wireframe-preview\`
2. **严禁擅自覆盖根目录正式站锁定文件**：
   - 未获用户明确指令“同步正式站”前，**不要修改**根目录 `index.html`、`brands.html`、`about.html`、`services.html`、`showroom.html`、`contact.html`、`brand-*.html`、`service-*.html`、`style.css`、`scripts/build_site.py`。
3. **本地预览启动命令**（Windows PowerShell，Python 命令为 `py`）：
   ```powershell
   py -m http.server 8081 --bind 127.0.0.1 --directory "C:\Users\zyh\Documents\deepseek-harness\default-workspace\clw-site"
   ```
   - 预览首页：`http://127.0.0.1:8081/layout-fiskars.html`
   - 预览二级页示例：`http://127.0.0.1:8081/wireframe-preview/service-events.html`
4. **Windows 工具链提示**：
   - 本机为 Python 3.14（`py`），**未安装 Pillow (`PIL`)**。
   - 图像裁剪、无损缩放、合成请直接使用 PowerShell `.NET System.Drawing`（`Add-Type -AssemblyName System.Drawing`）。

---

## 2. 老板与需求方的审美 / 选图 / 文案铁律（避坑清单）

### 视觉与排版
- **全站顶栏必须严格对称**：酒红顶栏（`#7c242d`）+ 圆形 CLW 徽章 Logo + 5 列等宽居中导航（`display: grid; grid-template-columns: repeat(5, minmax(0, 1fr))`）+ 底部法式藏蓝/浅米双栏等高页脚。新建任何二级页都必须复用此顶栏和页脚，严禁破坏对称性。
- **严禁网图 / 拉伸 / 截断**：只用公司真实品牌与展会素材；按容器比例精准裁剪，**严禁拉伸变形，严禁截断产品（尤其是刀尖、手柄、器皿边缘）**。
- **严禁廉价装饰**：不要用 CSS 手画黑色手机边框、悬浮胶囊标签等（老板明确评价“太丑太不专业”）。

### 选图逻辑
- 突出产品主体，有专业展柜/射灯打光最佳。
- 展陈图尽量**无人**；如果出现人物，**只能是公司两位老板或 CLW 员工**（如 `exhibition zhu\03dea9aa7a904e465ed5a00bcfa92007.jpg`）。
- **Hero 主图与流程配图**：优先**正平拍**，不要大斜角俯拍。
- **三联图机位对称规则**：要么 3 张全平拍、要么 3 张全斜拍、要么「**2 斜 1 平，平拍在中间**」。
- **绝对禁用黑名单（已明确否决）**：
  - ❌ **TY 兄弟公司展位 / Design Shanghai 水印图**（位于 `exhibition zhu\`）：
    - `cd03aced9775af4ce6afaf615bead9bc.jpg`（TY 展位，老板明确指出“中间展位是 TY 的，乱的”）
    - `21ca3aea88bad5031e2d8ac8a9f2e953.jpg`（TY 墙面 + Design Shanghai 水印）
    - `90731f145be4b144b8546d7c07add23c.jpg`（Design Shanghai 水印）
  - ❌ **大面积绿色 Sabre 领事馆 / 绿底图**（老板与需求方明确否决）：
    - `fa8321325276a2b69e567ee2cf810946.jpg`（全绿领事馆圆台）
    - `4ace4070b0ccf3c4195a92bdc8def5b0.jpg`（绿波纹背板）
    - `04700c049d0d0adb178cd0d5f7753b9a.jpg`（绿托盘）
    - `85988359f4c8b18cc3c170f6f35f72d8.jpg`（绿叶桌布平拍）
  - ❌ **其他已否决**：
    - `d25d2f0066ad0e32d529b8c776930672.jpg`（带 Business France 水印）
    - `c77fa886ae8800ca8f24c67c9d921525.jpg`（大斜角长桌）

### 文案与口径
- **定位**：面向欧洲/日本品牌原厂 + 国内 B 端高端百货（如 SKP）、买手店、星级酒店的专业餐桌美学代理商。
- **风格**：克制、策展感、中英双语标题并列（如 `服务流程 / Our Approach`、`服务交付标准 / Deliverables`、`核心优势 / Why CLW`）。
- **禁用词**：严禁使用「我们怎么做」等偏口语标题；严禁把兄弟公司 TY 的 `Design Shanghai / 上海设计展` 写进 CLW 履历。
- **确认机制**：任何对外展会名称、数据、合作履历均需标明为初稿，整理清单供老板最终审核确认。

---

## 3. 当前已完成进度（请保留，勿回退）

| 模块 | 文件路径 | 状态与说明 |
|---|---|---|
| **全局顶栏对称 & 双栏页脚** | `layout-fiskars.html` + 全部 `wireframe-preview/*.html` | ✅ 已完成并像素级验收 |
| **首页 9 品牌网格 & 品牌总览** | `layout-fiskars.html`、`wireframe-preview/brands.html` | ✅ 固定顺序：`Sabre → Studio M' → Pillivuyt → Opinel → Moutet → FILT 1860 → La Galine → Roger Orfèvre → Cuivres de France`；均用原版 Logo + 无拉伸热卖品主图（`img/brands-bestseller/`） |
| **9 个品牌二级详情页** | `wireframe-preview/brand-sabre.html` ~ `brand-cuivre.html` | ✅ 全部完成，使用用户从 114 图中亲选的 29 张实景图（`img/brand-scenes/`），`Sabre`/`Studio M'`/`Opinel` 已按反馈精修 |
| **服务 02 · Social Media** | `wireframe-preview/service-social.html` | ✅ 已完成：Sabre 2026 圣诞雪球主图（`img/services/social/social-hero-xmas.jpg`）+ 清洗后的小红书实拍图（已去状态栏/关注按钮/角标） |
| **服务 01 · Events & Exhibition** | `wireframe-preview/service-events.html` | ✅ 视觉版式与换图已完成（Hero=`EZ-04`，三联=`EZ-08`/`EZ-07`/`EZ-21` 2斜1平，流程=`EZ-20`，引言=`EZ-03`，团队=`EZ-01`）；⏳ 文案与参展履历待老板最终书面确认 |

---

## 4. 剩余待完成任务清单（Codex 推进路线）

### P0 · 补齐其余 3 个服务二级页（目前 `wireframe-preview/` 中缺失）
参考 `wireframe-preview/service-events.html` 和 `wireframe-preview/service-social.html` 的统一版式、专业 B2B 文案口径与顶栏/页脚，创建并打通：
1. `wireframe-preview/service-showroom.html`（`03 · Showroom & Display` 展厅与陈列）— 素材可取自 `clw-site\img\store\` 与 `Z:\Home\1HOME-品牌图片分类`
2. `wireframe-preview/service-b2b.html`（`04 · B2B & Wholesale` B 端批发与渠道拓展）
3. `wireframe-preview/service-ecommerce.html`（`05 · E-commerce & Retail` 电商与零售运营）
- 完成后同步更新 `layout-fiskars.html` 和 `wireframe-preview/services.html` 的服务卡片封面图与跳转链接。

### P1 · 完善其余核心二级页（去除白框占位，落地真实图文）
1. `wireframe-preview/services.html`（服务总览页：5 项服务卡片图文与各自二级页严格对齐）
2. `wireframe-preview/about.html`（关于 CLW：Depuis 2015 品牌故事、核心优势、团队照片 `clw-site\img\team\`）
3. `wireframe-preview/showroom.html`（成都展厅：实景展示 `clw-site\img\store\`、预约参观流程与地址）
4. `wireframe-preview/contact.html`（商务合作与联系：合作咨询表单、成都办公地址、邮箱、中/英/法三语服务说明）

### P1 · 首页 Hero Banner 与老板终审清单
- **首页 Hero Banner**：当前 `layout-fiskars.html` 使用 Sabre 小酒馆实拍图（`img/brands-bestseller/hero-sabre.jpg`）；已备选 9 品牌法式下午茶方图（`img/brands-bestseller/codex-square-opinel-fixed.jpg`，已修复真实 Opinel N°08），待与用户确认最终采用方案。
- **老板终审文案清单**：汇总所有页面的中文/英文核心文案与参展履历表，供老板逐条勾稽确认。

### P2 · 正式站同步与上线前验收（仅在用户明确确认后执行）
1. 将最终验收通过的 `layout-fiskars.html` 与 `wireframe-preview/*.html` 同步替换根目录正式站页面。
2. 全面检查：全站所有页面与图片 `HTTP 200`（0 裂图、0 死链）、移动端（375px / 768px）排版无溢出、`<title>` / `<meta description>` / `og:image` 完整无误。

---

## 5. 全部素材路径索引

| 素材类别 | 绝对路径 | 说明 |
|---|---|---|
| **项目根目录** | `C:\Users\zyh\Documents\deepseek-harness\default-workspace\clw-site\` | 网站源码与已导出图片 |
| **已导出网页图片** | `clw-site\img\` | `brands-bestseller/`(40)、`brand-scenes/`(29)、`logos/`(21)、`services/`(46)、`store/`(14)、`team/`(11)、`social/`(5) |
| **品牌原图总库** | `Z:\Home\1HOME-品牌图片分类\` | 9 大品牌官方高清原图与场景图 |
| **展会精选图（用户初筛）** | `C:\Users\zyh\Desktop\exhibition zhu\` | 22 张，注意避开第 2 节黑名单 |
| **展会原图全库** | `Z:\Home\1HOME-品牌图片分类\展会照片--汇总\sabre展会照片\` | 进博会、成都 SKP、广州展、杭州展等原图 |
| **小红书已清洗素材** | `Z:\Home\官网搭建\CLW网站搭建材料\clw rednote\sabre\` | 已去关注按钮/状态栏/角标，可直接用于 Social 模块 |

---

## 6. Git 存档与 Netlify 自动部署规范

- **部署方式**：项目已接入 **GitHub + Netlify 自动部署**，无需再打包 `.zip`。
- **Git 可执行路径**：`C:\配置文件\Git\cmd\git.exe`
- **分支与远程**：`main` / `origin`
- **指令约定**：
  - 用户说 **「存档」**：使用上述 `git.exe` 执行 `add` + `commit`（仅本地提交）。
  - 用户说 **「更新线上预览」**：使用上述 `git.exe` 执行 `add` + `commit` + `push origin main`（触发 Netlify 线上自动更新）。

