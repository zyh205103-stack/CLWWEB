# -*- coding: utf-8 -*-
"""CLW — editorial layout per the TAIYA-based spec (bilingual, light-blue palette)."""
from pathlib import Path
import datetime, re

OUT = Path(r"C:\Users\zyh\Documents\deepseek-harness\default-workspace\clw-site")

NAV = [
    ("about.html", ("关于", "About")),
    ("brands.html", ("品牌", "Brands")),
    ("services.html", ("服务", "Services")),
    ("showroom.html", ("展厅", "Showroom")),
    ("contact.html", ("联系", "Contact")),
]

TEAM = [
    ("bingbing-luo", ("罗冰冰", "Bingbing Luo"), "电商设计"),
    ("alice-li", ("李亚莉", "Alice Li"), "IT 销售"),
    ("isabel-zou", ("邹艳容", "Isabel Zou"), "IT 销售"),
    ("nini-wu", ("吴娅妮", "Nini Wu"), "电商客服"),
    ("daisy-dai", ("代征兰", "Daisy Dai"), "渠道销售"),
    ("ting-liu", ("刘婷", "Ting Liu"), ""),
    ("yabing-dai", ("代雅兵", "Yabing Dai"), ""),
    ("tina-zhong", ("钟婷", "Tina Zhong"), "渠道销售"),
    ("lulu-lu", ("陆世琴", "Lulu Lu"), "小红书运营"),
    ("liang-long", ("龙亮", "Liang Long"), "天猫店长"),
    ("yang-wang", ("王洋", "Yang Wang"), "电商运营"),
]

# slug, name, category zh, category en, desc zh, desc en, range zh, facts
BRANDS = [
    ("sabre", "Sabre", "西餐餐具", "Cutlery",
     "SABRE PARIS 源自法国银匠 Gelb 家族。家族自 1950 年深耕手工餐具与法式银器工艺，1993 年弗朗西斯·盖尔布创立 SABRE。承袭世代匠心，在传统工艺之上持续创新，以手工打磨的多彩餐具，传递浪漫复古的法式餐桌美学。",
     "SABRE PARIS descends from the French silversmith Gelb family; colourful, hand-finished cutlery since 1993.",
     "Bistrot 小酒馆系列 · 刀叉勺",
     [("品类", "西餐餐具"), ("创立", "1993"), ("代表系列", "Bistrot 小酒馆")]),
    ("studiom", "Studio M'", "陶瓷", "Tableware",
     "STUDIO M 始于 1988 年，主打陶瓷器具。作为家庭使用系列，品牌秉承「吃饭很有趣」的创作理念，打造不同于传统的日本陶瓷餐具，设计朴素而温暖，在日本乃至全球获得很高人气。",
     "Studio M' has made warm, everyday Japanese ceramics since 1988 — tableware built around the pleasure of eating.",
     "Early Bird 早鸟系列 · 食器",
     [("品类", "陶瓷"), ("创立", "1988"), ("代表系列", "Early Bird 早鸟")]),
    ("moutet", "Moutet", "餐桌布艺", "Table linen",
     "自 1919 年起，MOUTET 专注正宗巴斯克亚麻织造，以人机协作打造柔软质感与创意提花。2020 年巴斯克亚麻获法国地理标志保护，MOUTET 为法国唯二认证布艺品牌。",
     "Moutet weaves authentic Basque linen; the linen received French geographical indication protection in 2020.",
     "茶巾 / 鸡尾酒垫 · 桌布",
     [("品类", "餐桌布艺"), ("创立", "1874"), ("代表系列", "茶巾、鸡尾酒垫")]),
    ("opinel", "Opinel", "刀具", "Knives",
     "OPINEL 始于 1890 年法国阿尔卑斯山，由约瑟夫·欧皮耐尔打造，经典 8 号刀设计传承百年。1985 年入选世界百大经典设计，入藏维多利亚与阿尔伯特博物馆，被誉为「法国人的第十一根手指」。",
     "Opinel has made its folding knife in the French Alps since 1890; the No.8 is held by the V&A.",
     "户外折叠 8 号刀 · 餐厨刀",
     [("品类", "刀具"), ("创立", "1890"), ("代表系列", "户外折叠 8 号刀")]),
    ("filt", "FILT1860", "收纳配饰", "Net bags",
     "来自 1860 年的法国 FILT，以复古、环保和实用的设计风格闻名。纯棉材质结实环保，做工精细，完美诠释「Less is More」的法式生活哲学；165 年来用简单的网兜传递法式浪漫。",
     "FILT has woven cotton net bags in France since 1860 — less is more, and made to last.",
     "编织渔网包 · 棉线网兜",
     [("品类", "收纳配饰"), ("创立", "1860"), ("代表系列", "编织渔网包")]),
    ("pillivuyt", "Pillivuyt", "餐瓷", "Porcelain",
     "PILLIVUYT 始于 1818 年，法国老牌高端瓷器。传承法式生活艺术，融合传统工艺与现代技术，是米其林餐厅与专业烘焙者的优选，以极简质感诠释餐桌美学。",
     "Pillivuyt has fired porcelain in France since 1818 — the choice of Michelin kitchens and professional bakers.",
     "百褶系列 · 白瓷食器",
     [("品类", "餐瓷"), ("创立", "1818"), ("代表系列", "百褶系列")]),
    ("lagaline", "La Galine", "餐桌摆件", "Table objects",
     "LA GALINE 于 2006 年由法国设计师夫妇创立，灵感来自自然中的蔬果与植物。创始人拥有室内设计与电影布景制作经验，将常用材料与手工绘制工艺结合，呈现富有自然气息的餐桌装饰作品。",
     "La Galine, founded in 2006 by a French designer couple, paints vegetables and fruit by hand for the table.",
     "彩色蘑菇筷架 · 筷枕",
     [("品类", "餐桌摆件"), ("创立", "2006"), ("代表系列", "彩色蘑菇筷架")]),
    ("roger", "Roger Orfèvre", "厨房用具", "Kitchenware",
     "来自法国刀具之都梯也尔，始于 1924 年的三代家族工坊 Roger Orfèvre。以百年金属锻造与木作手艺见长，持有梯也尔匠心认证，坚持「既是制造者，也是创造者」，用法式克制美学打造耐得住日常的餐桌厨用器物。",
     "Roger Orfèvre has forged metal and worked wood in Thiers since 1924 — makers as well as creators.",
     "不锈钢面包篮 · 厨房用具",
     [("品类", "厨房用具"), ("创立", "1924"), ("代表系列", "不锈钢面包篮")]),
    ("cuivre", "Cuivre de France", "高端餐厨", "Copper cookware",
     "来自法国阿尔萨斯，1971 年诞生的专业铜器品牌 Cuivres de France，隶属于 Baumalu 集团。坚持法国本土手工打造实心红铜锅，内壁手工镀锡，导热精准，是法式果酱、焦糖与甜品料理的经典选择。",
     "Cuivres de France has hammered solid copper cookware in Alsace since 1971, tin-lined by hand.",
     "法国铜锅 · 铜制锅具",
     [("品类", "高端餐厨"), ("创立", "1971"), ("代表系列", "法国铜锅")]),
]

SERVICES = [
    ("01", "Events & Exhibition", "展览与活动",
     "从展览方案、搭建到现场执行，负责品牌在中国落地的每一次线下出现。",
     "img/store/event-table.jpg", "events", "img/brands/sabre.jpg",
     [("方案", "根据品牌定位与预算，给出展陈形式、物料清单与动线设计。"),
      ("搭建", "对接搭建商与场地方，负责图纸、进场、撤场与现场安全。"),
      ("执行", "活动期间的陈列维护、人员安排与媒体接待。")],
     ["展览方案与效果图", "物料清单与预算表", "现场执行与复盘报告"],
     "「一场展览要让人记住的，往往不是展台，而是某个细节。」"),
    ("02", "Social Media", "社交内容",
     "按品牌分别运营小红书、微信与 Instagram，负责选题、拍摄、发布与数据复盘。",
     "img/store/flatlay.jpg", "social", "img/brands/filt.jpg",
     [("选题", "按品牌调性规划月度内容，区分种草、场景与品牌故事。"),
      ("拍摄", "自有摄影与布景，按平台尺寸一次拍完多平台素材。"),
      ("复盘", "按月输出数据复盘，调整下个月的选题与投放。")],
     ["月度内容排期", "图文与短视频素材", "月度数据复盘"],
     "「内容不是发得多，而是每一条都像这个品牌自己发的。」"),
    ("03", "E-Commerce", "电商运营",
     "自有团队运营天猫、京东与淘宝店铺，覆盖上架、页面、活动报名与售后。",
     "img/store/color-cups.jpg", "ecommerce", "img/brands/pillivuyt.jpg",
     [("上架", "商品资料、主图与详情页制作，按平台规范上架。"),
      ("活动", "平台大促报名、页面装修与库存节奏管理。"),
      ("售后", "客服、退换货与评价维护，按周同步品牌方。")],
     ["店铺装修与详情页", "活动报名与页面", "客服与售后 SOP"],
     "「电商拼到最后，是发货速度和客服回复速度。」"),
    ("04", "B2B · Retailers Network", "渠道与买手网络",
     "维护买手店、百货与酒店渠道，负责铺货、陈列标准与补货。",
     "img/store/wall-cutlery.jpg", "b2b", "img/brands/roger.jpg",
     [("开发", "按城市与调性筛选买手店、百货与酒店，建立合作清单。"),
      ("陈列", "提供陈列指引与物料，必要时到店调整。"),
      ("补货", "跟踪动销，按月给出补货与新品建议。")],
     ["渠道合作清单", "陈列指引与物料", "月度动销与补货建议"],
     "「渠道不是铺得多，而是每家店都摆对位置。」"),
    ("05", "Showroom", "成都展厅",
     "成都常设展厅，按预约接待买手、媒体与设计师，可看样、拍摄与选货。",
     "img/store/interior-wide.jpg", "showroom", "img/brands/studiom.jpg",
     [("看样", "九个品牌常设陈列，可按品类或场景组合看货。"),
      ("拍摄", "自然光展厅，可预约拍摄产品与场景图。"),
      ("选货", "现场选货、记录订单，后续由销售跟进。")],
     ["常设样品陈列", "拍摄场地与道具", "选货单与跟进"],
     "「把九个品牌摆在一个房间里，让人一次看完。」"),
]

SERVICE_IMG = {
    "events":    {"hero": "img/store/event-table.jpg",
                  "strip": ["img/store/event-people.jpg", "img/store/event-counter.jpg", "img/store/event-longtable.jpg"],
                  "side": "img/store/interior-room.jpg"},
    "social":    {"hero": "img/store/flatlay.jpg",
                  "strip": ["img/store/color-cups.jpg", "img/store/cup-knife.jpg", "img/store/table-setting.jpg"],
                  "side": "img/store/event-people.jpg"},
    "ecommerce": {"hero": "img/store/color-cups.jpg",
                  "strip": ["img/store/flatlay.jpg", "img/store/table-setting.jpg", "img/store/cup-knife.jpg"],
                  "side": "img/store/wall-cutlery.jpg"},
    "b2b":       {"hero": "img/store/wall-cutlery.jpg",
                  "strip": ["img/store/storefront.jpg", "img/store/interior-wide.jpg", "img/store/wall-cutlery2.jpg"],
                  "side": "img/store/storefront2.jpg"},
    "showroom":  {"hero": "img/store/interior-wide.jpg",
                  "strip": ["img/store/storefront.jpg", "img/store/event-longtable.jpg", "img/store/table-setting.jpg"],
                  "side": "img/store/wall-cutlery2.jpg"},
}

STATS = [
    ("2015", "成立", "Founded", "由一对法中家庭在成都创办"),
    ("9", "品牌", "Houses", "来自不同国家的餐桌品牌"),
    ("13", "团队", "Team", "销售、电商、设计、客服与内容"),
    ("3", "渠道", "Channels", "线下渠道、电商平台与成都展厅"),
]

LOGOS = {
    "sabre": "sabre.png", "studiom": "studiom.png", "moutet": None,
    "opinel": "opinel.svg", "filt": "filt.png", "roger": "roger.png", "pillivuyt": "pillivuyt.png",
}

# brands whose real logo is a wordmark: rendered as type, not an image
WORDMARKS = {"moutet": "Moutet", "lagaline": "La Galine", "cuivre": "Cuivres de France"}

FAVICON = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">
  <rect width="64" height="64" fill="#eee2cf"/>
  <text x="32" y="42" font-family="Helvetica, Arial" font-size="24" text-anchor="middle" fill="#1a1614">C</text>
</svg>
"""



def media_blank(label="图片待定"):
    return f'<figure class="media-blank"><span>{label}</span></figure>'

def logo_html(slug, name):
    f = LOGOS.get(slug)
    if f and (OUT / "img" / "logos" / f).exists():
        return f'<img class="brand-logo" src="./img/logos/{f}" alt="{name}" loading="lazy" />'
    label = WORDMARKS.get(slug, name)
    return f'<span class="brand-wordmark">{label}</span>'


def head(title, desc, og="./img/hero.jpg"):
    return f"""<!doctype html>
<html lang="zh-CN">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<title>{title} — CLW</title>
<meta name="description" content="{desc}" />
<meta property="og:title" content="{title} — CLW" />
<meta property="og:description" content="{desc}" />
<meta property="og:image" content="{og}" />
<link rel="stylesheet" href="./style.css" />
<link rel="icon" href="./favicon.svg" type="image/svg+xml" />
<meta name="theme-color" content="#f7f3ec" />
</head>
<body>
<a class="skip" href="#main">跳到正文 / Skip to content</a>
"""


def header(active):
    links = "\n".join(
        f'      <a href="{href}"{" class=\"is-active\"" if href == active else ""}>'
        f'<span class="zh">{zh}</span><span class="en">{en}</span></a>'
        for href, (zh, en) in NAV
    )
    mobile = "\n".join(
        f'        <a href="{href}"><span class="zh">{zh}</span><span class="en">{en}</span></a>'
        for href, (zh, en) in NAV
    )
    return f"""
<header class="site-header">
  <div class="container header-in">
    <a class="logo" href="index.html"><span class="logo-word">CLW</span><span class="logo-sub">Maison de table · Depuis 2015</span></a>
    <nav class="nav">
{links}
    </nav>
    <div class="header-tools">
      <span class="lang">中 / EN</span>
      <details class="mnav">
        <summary aria-label="菜单">菜单</summary>
        <div class="mnav-panel">
{mobile}
        </div>
      </details>
    </div>
  </div>
</header>
<main id="main">
"""


FOOTER = """
</main>
<footer class="site-footer">
  <div class="container footer-grid">
    <div class="footer-brand">
      <p class="logo"><span class="logo-word">CLW</span><span class="logo-sub">Maison de table · Depuis 2015</span></p>
      <p class="footer-line">成都常陆屋商贸有限公司<br />CLW · 世界餐桌与生活艺术</p>
    </div>
    <div class="footer-col">
      <h5>浏览 Explore</h5>
      <a href="about.html">关于 About</a>
      <a href="brands.html">品牌 Brands</a>
      <a href="services.html">服务 Services</a>
      <a href="showroom.html">展厅 Showroom</a>
      <a href="contact.html">联系 Contact</a>
    </div>
    <div class="footer-col">
      <h5>品牌 Houses</h5>
      <a href="brand-sabre.html">Sabre</a>
      <a href="brand-studiom.html">Studio M'</a>
      <a href="brand-moutet.html">Moutet</a>
      <a href="brand-opinel.html">Opinel</a>
      <a href="brand-filt.html">Filt</a>
      <a href="brand-lagaline.html">La Galine</a>
      <a href="brand-roger.html">Roger Orfèvre</a>
      <a href="brand-pillivuyt.html">Pillivuyt</a>
      <a href="brand-cuivre.html">Cuivre de France</a>
    </div>
    <div class="footer-col">
      <h5>联系 Contact</h5>
      <a href="contact.html">留言 Enquiry</a>
      <a href="showroom.html">预约到访</a>
      <span>成都 Chengdu</span>
      <span>中文 · English · Français</span>
    </div>
  </div>
  <div class="container footer-base">
    <span>© 2026 CLW</span>
    <span>隐私政策 · 条款</span>
  </div>
</footer>
</body>
</html>
"""


def page_hero(zh, en, note_zh="", note_en="", crumb=""):
    note = f'<p class="page-hero-note">{note_zh}<span class="en">{note_en}</span></p>' if note_zh else ""
    crumb_html = f'<p class="crumb">{crumb}</p>' if crumb else ""
    return f"""
<section class="page-hero">
  <div class="container">
    {crumb_html}
    <h1>{zh}<span class="en">{en}</span></h1>
    {note}
  </div>
</section>
"""


# ---------------------------------------------------------------- INDEX
def build_index():
    tiles = "\n".join(
        f"""      <a class="brand-tile b-{b[0]}" href="brand-{b[0]}.html">
        <figure class="brand-tile-media"><img src="./img/brands/{b[0]}.jpg" alt="{b[1]}" loading="lazy" /></figure>
        <span class="brand-tile-bar brand-{b[0]}">{logo_html(b[0], b[1])}<i>›</i></span>
      </a>"""
        for b in BRANDS
    )

    services = "\n".join(
        f"""      <a class="service-row" href="service-{slug}.html">
        <span class="service-no">{no}</span>
        <figure class="service-thumb"><img src="./{img}" alt="" loading="lazy" /></figure>
        <div class="service-copy">
          <h3>{en_title}</h3>
          <p class="service-zh">{zh_title}</p>
          <p class="service-text">{text}</p>
        </div>
        <span class="service-arrow">→</span>
      </a>"""
        for no, en_title, zh_title, text, img, slug, *_ in SERVICES
    )

    stats = "\n".join(
        f"""        <div class="stat">
          <p class="stat-label">{zh} {en}</p>
          <p class="stat-num">{num}</p>
          <p class="stat-desc">{desc}</p>
        </div>"""
        for num, zh, en, desc in STATS
    )

    return (
        head("把世界的餐桌带到中国", "CLW 是一家位于成都的餐桌与生活方式品牌代理公司。")
        + header("index.html")
        + """
<section class="hero">
  <div class="container">
    <div class="hero-panel">
      <h1>把世界的餐桌<br />带到中国</h1>
      <figure class="hero-figure"><img src="./img/brands/pillivuyt.jpg" alt="餐桌器物" /></figure>
    </div>
    <div class="hero-foot">
      <p class="hero-lede">CLW 隶属于成都常陆屋商贸有限公司。以「Life is an art」为宗旨，倡导更多家庭回归厨房和餐桌。主理人为中法家庭，常往返于中法两国，主要从欧洲引进海外设计、海外原产的艺术家居品牌，在制作者与使用者之间建立一座桥。</p>
      <p><a class="text-link" href="brands.html">浏览九个品牌 →</a></p>
    </div>
  </div>
</section>

<section class="section" id="brands">
  <div class="container">
    <h2 class="section-title">品牌 / Our brands</h2>
    <div class="brand-tiles">
""" + tiles + """
    </div>
    <p class="section-more"><a class="text-link" href="brands.html">查看全部九个品牌 →</a></p>
  </div>
</section>

<section class="section section-alt" id="services">
  <div class="container">
    <h2 class="section-title">服务 / What we do</h2>
    <div class="service-list">
""" + services + """
    </div>
  </div>
</section>

<section class="stats-band">
  <div class="container">
    <div class="stats-grid">
""" + stats + """
    </div>
    <p class="stats-more"><a class="text-link" href="about.html">了解更多关于 CLW →</a></p>
  </div>
</section>

<section class="section" id="showroom">
  <div class="container">
    <div class="split-media">
      <figure><img src="./img/store/storefront.jpg" alt="CLW 展厅" loading="lazy" /></figure>
      <figure><img src="./img/store/interior-room.jpg" alt="CLW 展厅陈列" loading="lazy" /></figure>
    </div>
    <blockquote class="split-quote">「把九个品牌摆在一个房间里，让人一次看完。」</blockquote>
    <p class="split-text">成都常设展厅，按预约接待买手、媒体与设计师。可以看样、拍摄、选货，也可以只是坐下来聊聊明年的餐桌。</p>
    <p><a class="btn" href="contact.html">预约到访</a></p>
  </div>
</section>

<section class="section section-alt" id="about">
  <div class="container about-block">
    <h2 class="section-title">我们怎么做 / How we work</h2>
    <div class="about-copy">
      <p class="body-lg">我们不追求把九个品牌摆成国家馆，更关心一件器物在餐桌上能用多久：材料真实、工艺清楚、可以长期使用。</p>
    </div>
    <ol class="commit-list">
      <li><span>01</span><div><h3>选品与进口</h3><p>直接与品牌方或其在中国的代表对接，负责选品、下单、清关与到仓。</p></div></li>
      <li><span>02</span><div><h3>渠道与电商</h3><p>买手店、百货与酒店的分销，以及天猫、京东、淘宝店铺的自营运营。</p></div></li>
      <li><span>03</span><div><h3>内容与影像</h3><p>产品拍摄、社交内容与品牌叙事，按品牌分别执行，不套模板。</p></div></li>
      <li><span>04</span><div><h3>展厅与到访</h3><p>成都常设展厅，承担看样、选货、媒体拍摄与客户接待。</p></div></li>
    </ol>
  </div>
</section>

<section class="contact">
  <div class="container contact-grid">
    <div>
      <h2 class="h1-light">告诉我们，<br />你在布置什么</h2>
    </div>
    <div class="contact-side">
      <p class="body">贸易询价、产品册与展厅预约，都可以从这里开始。</p>
      <a class="btn" href="contact.html">填写询价表</a>
      <p class="contact-meta">成都 Chengdu · 中文 / English / Français</p>
    </div>
  </div>
</section>
"""
        + FOOTER
    )


# ---------------------------------------------------------------- ABOUT
def build_about():
    team = "\n".join(
        f"""        <figure class="team-card">
          <div class="team-photo"><img src="./img/team/{slug}.jpg" alt="{zh_name}" loading="lazy" /></div>
          <figcaption><strong>{zh_name}</strong><span>{en_name}</span>{f'<em>{role}</em>' if role else ''}</figcaption>
        </figure>"""
        for slug, (zh_name, en_name), role in TEAM
    )
    stats = "\n".join(
        f"""        <div class="stat">
          <p class="stat-label">{zh} {en}</p>
          <p class="stat-num">{num}</p>
          <p class="stat-desc">{desc}</p>
        </div>"""
        for num, zh, en, desc in STATS
    )
    return (
        head("关于 CLW", "CLW 是一家位于成都的餐桌与生活方式品牌代理公司。")
        + header("about.html")
        + """
<section class="page-hero">
  <div class="container">
    <p class="crumb">首页 / 关于</p>
    <h1>关于 CLW</h1>
    <p class="page-hero-note">九个品牌，一个成都团队。</p>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="hero-pair">
      <figure><img src="./img/store/interior-room.jpg" alt="CLW 展厅" loading="lazy" /></figure>
      <figure><img src="./img/brands/opinel.jpg" alt="餐桌器物" loading="lazy" /></figure>
    </div>
  </div>
</section>

<section class="section section-alt">
  <div class="container about-block">
    <h2 class="section-title">我们是谁 / Who we are</h2>
    <div class="about-copy">
      <p class="body-lg">CLW 隶属于成都常陆屋商贸有限公司，2015 年成立，总部位于四川成都。以「Life is an art」为宗旨，倡导更多家庭回归厨房和餐桌，共享艺术生活。</p>
      <p class="body">主理人为中法家庭，常往返于中法两国。我们主要从欧洲引进「海外设计、海外原产」、具有工匠精神与美学价值的艺术家居品牌，建立起制作者与使用者之间的桥梁，传递美学生活价值。</p>
      <p class="body">九个品牌分属西餐餐具、陶瓷、餐桌布艺、刀具、餐瓷、餐桌摆件、厨房用具与高端餐厨，共享同一套判断：材料真实、工艺清楚、可以用很多年。</p>
    </div>
  </div>
</section>

<section class="stats-band">
  <div class="container">
    <div class="stats-grid">
""" + stats + """
    </div>
  </div>
</section>

<section class="section">
  <div class="container">
    <h2 class="section-title">团队 / Our team</h2>
    <p class="section-note">十三人团队，覆盖销售、电商运营、设计、客服与内容，全部在成都办公。</p>
    <div class="team-grid team-grid--page">
""" + team + """
    </div>
  </div>
</section>

<section class="contact">
  <div class="container contact-grid">
    <div><h2 class="h1-light">想聊聊<br />合作？</h2></div>
    <div class="contact-side">
      <p class="body">我们在成都，欢迎买手、媒体与设计师来展厅看实物。</p>
      <a class="btn" href="contact.html">联系我们</a>
    </div>
  </div>
</section>
"""
        + FOOTER
    )


# ---------------------------------------------------------------- BRANDS
def build_brands():
    tiles = "\n".join(
        f"""      <a class="brand-tile b-{b[0]}" href="brand-{b[0]}.html">
        <figure class="brand-tile-media"><img src="./img/brands/{b[0]}.jpg" alt="{b[1]}" loading="lazy" /></figure>
        <span class="brand-tile-bar brand-{b[0]}">{logo_html(b[0], b[1])}<i>›</i></span>
      </a>"""
        for b in BRANDS
    )
    return (
        head("品牌", "CLW 代理的九个餐桌品牌。")
        + header("brands.html")
        + """
<section class="page-hero">
  <div class="container">
    <p class="crumb">首页 / 品牌</p>
    <h1>九个品牌</h1>
    <p class="page-hero-note">刀叉、瓷器、铜器、布艺与手绘陶瓷。</p>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="brand-tiles">
""" + tiles + """
    </div>
  </div>
</section>

<section class="contact">
  <div class="container contact-grid">
    <div><h2 class="h1-light">需要<br />产品册？</h2></div>
    <div class="contact-side">
      <p class="body">贸易询价、产品册与样品，都可以通过成都展厅安排。</p>
      <a class="btn" href="contact.html">索取产品册</a>
    </div>
  </div>
</section>
"""
        + FOOTER
    )


# ---------------------------------------------------------------- BRAND PAGE
def build_brand_page(idx):
    b = BRANDS[idx]
    slug, name, kz, ke, dz, de, rz, facts = b
    prev_b = BRANDS[(idx - 1) % len(BRANDS)]
    next_b = BRANDS[(idx + 1) % len(BRANDS)]
    year = next((v for k, v in facts if k == "创立"), "")
    fact_rows = "\n".join(f'          <div><dt>{k}</dt><dd>{v}</dd></div>' for k, v in facts)

    return (
        head(name, f"{name} — {kz}。CLW 在中国代理该品牌。", og=f"./img/brands/{slug}-hero.jpg")
        + header("brands.html")
        + f"""
<section class="brand-top b-{slug}">
  <div class="container brand-top-in">
    <div class="brand-plate">
      {logo_html(slug, name)}
      <p class="brand-plate-crumb">Our brands <span>›</span> {name}</p>
      <p class="brand-plate-meta">{kz} · {ke}</p>
    </div>
    <figure class="brand-top-media"><img src="./img/brands/{slug}-hero.jpg" alt="{name}" /></figure>
  </div>
</section>

<section class="brand-lead">
  <p>{dz}</p>
  <p class="brand-lead-meta">{kz} · 创立 {year} · {rz}</p>
  <a class="text-link" href="contact.html">索取产品册 →</a>
</section>

<section class="brand-strip">
  <div class="container brand-strip-in">
    <figure><img src="./img/brands/{slug}.jpg" alt="{name}" loading="lazy" /></figure>
    <figure><img src="./img/brands/{slug}-2.jpg" alt="{name}" loading="lazy" /></figure>
    <figure><img src="./img/brands/{slug}-3.jpg" alt="{name}" loading="lazy" /></figure>
  </div>
</section>

<section class="brand-facts b-{slug}">
  <div class="container brand-facts-in">
    <div class="brand-facts-copy">
      <h2>{rz}</h2>
      <p class="body">{dz}</p>
      <a class="text-link" href="contact.html">查看系列 →</a>
    </div>
    <dl class="fact-list fact-list--tight">
{fact_rows}
    </dl>
  </div>
</section>

<nav class="brand-nav">
  <a class="brand-nav-item" href="brand-{prev_b[0]}.html"><span>上一个 / Previous</span><strong>← {prev_b[1]}</strong></a>
  <a class="brand-nav-item brand-nav-item--next" href="brand-{next_b[0]}.html"><span>下一个 / Next</span><strong>{next_b[1]} →</strong></a>
</nav>
"""
        + FOOTER
    )


# ---------------------------------------------------------------- SERVICE PAGE
def build_service_page(idx):
    no, en_title, zh_title, text, img, slug, side_img, steps, deliverables, quote = SERVICES[idx]
    prev_s = SERVICES[(idx - 1) % len(SERVICES)]
    next_s = SERVICES[(idx + 1) % len(SERVICES)]
    m = SERVICE_IMG[slug]
    img, picks, side_img = m["hero"], m["strip"], m["side"]
    step_rows = "\n".join(
        f'        <li><span>{i:02d}</span><div><h3>{t}</h3><p>{d}</p></div></li>'
        for i, (t, d) in enumerate(steps, start=1))
    deliver = "\n".join(f"          <li>{d}</li>" for d in deliverables)
    return (
        head(f"{zh_title} · 服务", f"{en_title} — {text}", og=f"./{img}")
        + header("services.html")
        + f"""
<section class="brand-top b-{slug}">
  <div class="container brand-top-in">
    <div class="brand-plate">
      <p class="svc-plate-no">{no}</p>
      <p class="brand-plate-crumb">{en_title}</p>
      <p class="brand-plate-meta">{zh_title} · CLW Service</p>
    </div>
    <figure class="brand-top-media"><img src="./{img}" alt="{zh_title}" /></figure>
  </div>
</section>

<section class="brand-lead">
  <p>{text}</p>
  <p class="brand-lead-meta">{zh_title} · 成都</p>
  <a class="text-link" href="contact.html">聊聊合作 →</a>
</section>

<section class="brand-strip">
  <div class="container brand-strip-in">
    <figure><img src="./{picks[0]}" alt="{zh_title}" loading="lazy" /></figure>
    <figure><img src="./{picks[1]}" alt="{zh_title}" loading="lazy" /></figure>
    <figure><img src="./{picks[2]}" alt="{zh_title}" loading="lazy" /></figure>
  </div>
</section>

<section class="brand-since">
  <div class="container brand-since-in">
    <div class="brand-since-copy">
      <h2>我们怎么做</h2>
      <ol class="svc-steps">
{step_rows}
      </ol>
    </div>
    <figure class="svc-step-media media-blank"><span>流程配图待定</span></figure>
  </div>
</section>

<section class="brand-product">
  <div class="container brand-product-in">
    <div class="svc-deliver">
      <h3>交付物</h3>
      <ul>
{deliver}
      </ul>
    </div>
    <div>
      <h2>{zh_title}</h2>
      <p class="body">{text}</p>
      <a class="text-link" href="services.html">看全部服务 →</a>
    </div>
  </div>
</section>

<section class="brand-quote">
  <div class="container brand-quote-in">
    <div class="brand-quote-copy">
      <blockquote>{quote}</blockquote>
      <p class="brand-quote-by">CLW · {zh_title}</p>
    </div>
    <figure class="media-blank"><span>客户/场景图待定</span></figure>
  </div>
</section>

<section class="brand-why">
  <div class="container brand-why-in">
    <div>
      <h2>为什么是我们</h2>
      <p class="body">九个品牌的进口、渠道、电商与展厅都在同一支团队手里，不需要在代理商、代运营和搭建商之间传话。</p>
      <a class="text-link" href="about.html">关于 CLW →</a>
    </div>
    <figure class="media-blank"><span>图片待定</span></figure>
  </div>
</section>

<nav class="brand-nav">
  <a class="brand-nav-item" href="service-{prev_s[5]}.html"><span>上一个 / Previous</span><strong>← {prev_s[2]}</strong></a>
  <a class="brand-nav-item brand-nav-item--next" href="service-{next_s[5]}.html"><span>下一个 / Next</span><strong>{next_s[2]} →</strong></a>
</nav>
"""
        + FOOTER
    )


# ---------------------------------------------------------------- SERVICES
def build_services():
    rows = "\n".join(
        f"""      <a class="service-row" href="service-{slug}.html">
        <span class="service-no">{no}</span>
        <figure class="service-thumb"><img src="./{img}" alt="" loading="lazy" /></figure>
        <div class="service-copy">
          <h3>{en_title}</h3>
          <p class="service-zh">{zh_title}</p>
          <p class="service-text">{text}</p>
        </div>
        <span class="service-arrow">→</span>
      </a>"""
        for no, en_title, zh_title, text, img, slug, *_ in SERVICES
    )
    return (
        head("服务", "展览活动、社交内容、电商运营、渠道网络与成都展厅。")
        + header("services.html")
        + """
<section class="page-hero">
  <div class="container">
    <p class="crumb">首页 / 服务</p>
    <h1>我们能做什么</h1>
    <p class="page-hero-note">五件事：活动、内容、电商、渠道、展厅。</p>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="service-list">
""" + rows + """
    </div>
  </div>
</section>

<section class="contact">
  <div class="container contact-grid">
    <div><h2 class="h1-light">把一个品牌<br />带进中国</h2></div>
    <div class="contact-side">
      <p class="body">从第一次沟通开始，我们会给出可执行的渠道与内容方案。</p>
      <a class="btn" href="contact.html">聊聊合作</a>
    </div>
  </div>
</section>
"""
        + FOOTER
    )


# ---------------------------------------------------------------- SHOWROOM
def build_showroom():
    gallery = "\n".join(
        f'        <figure class="gallery-item"><img src="./img/store/{name}.jpg" alt="CLW 成都展厅" loading="lazy" /></figure>'
        for name in ("interior-wide", "wall-cutlery", "table-setting", "storefront", "interior-room", "event-longtable")
    )
    return (
        head("展厅", "CLW 成都展厅，九个品牌，一个房间。")
        + header("showroom.html")
        + """
<section class="page-hero">
  <div class="container">
    <p class="crumb">首页 / 展厅</p>
    <h1>九个品牌，一个房间</h1>
    <p class="page-hero-note">成都，常设展厅，预约到访。</p>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="split-media">
      <figure><img src="./img/store/storefront.jpg" alt="CLW 展厅" loading="lazy" /></figure>
      <figure><img src="./img/store/interior-wide.jpg" alt="CLW 展厅陈列" loading="lazy" /></figure>
    </div>
    <blockquote class="split-quote">「把九个品牌摆在一个房间里，让人一次看完。」</blockquote>
    <p class="split-text">买手、媒体、室内设计师与主厨都欢迎。我们把系列摆在桌上，你能看到盘子和杯子挨在一起的样子，摸到柄的手感，看到颜色在自然光下怎么变。</p>
    <dl class="fact-list fact-list--inline">
      <div><dt>公司</dt><dd>成都常陆屋商贸有限公司</dd></div>
        <div><dt>城市</dt><dd>成都 Chengdu</dd></div>
      <div><dt>开放</dt><dd>周一至周五 10:00–18:00</dd></div>
      <div><dt>预约</dt><dd>请提前一天预约</dd></div>
    </dl>
    <p style="margin-top:36px"><a class="btn" href="contact.html">预约到访</a></p>
  </div>
</section>

<section class="section section-alt">
  <div class="container">
    <h2 class="section-title">展厅实景 / Inside</h2>
    <div class="gallery">
""" + gallery + """
    </div>
  </div>
</section>
"""
        + FOOTER
    )


# ---------------------------------------------------------------- CONTACT
def build_contact():
    options = "\n".join(f"          <option>{b[1]}</option>" for b in BRANDS)
    return (
        head("联系", "联系 CLW：贸易询价、产品册与展厅预约。")
        + header("contact.html")
        + """
<section class="page-hero">
  <div class="container">
    <p class="crumb">首页 / 联系</p>
    <h1>告诉我们，你在布置什么</h1>
    <p class="page-hero-note">贸易询价、产品册与展厅预约。成都 Chengdu。</p>
  </div>
</section>

<section class="section">
  <div class="container contact-page-grid">
    <form class="contact-form contact-form--light" name="contact" method="POST" data-netlify="true" netlify-honeypot="bot-field" action="/thanks.html">
      <input type="hidden" name="form-name" value="contact" />
      <p class="hidden"><label>Don't fill this out: <input name="bot-field" /></label></p>

      <label>姓名 NAME<input type="text" name="name" placeholder="您的姓名" required /></label>
      <label>公司 COMPANY<input type="text" name="company" placeholder="公司 / 门店" /></label>
      <label>邮箱 EMAIL<input type="email" name="email" placeholder="you@company.com" required /></label>
      <label>意向品牌 HOUSE
        <select name="house">
          <option>还不确定 Not sure</option>
""" + options + """
          <option>多个品牌 Several</option>
        </select>
      </label>
      <label class="full">留言 MESSAGE<textarea name="message" rows="4" placeholder="你在为什么样的餐桌选货？" required></textarea></label>
      <button class="btn" type="submit">发送 Send</button>
    </form>

    <aside class="contact-aside">
      <h2 class="section-title">联系信息</h2>
      <dl class="fact-list">
        <div><dt>公司</dt><dd>成都常陆屋商贸有限公司</dd></div>
        <div><dt>城市</dt><dd>成都 Chengdu</dd></div>
        <div><dt>展厅</dt><dd>周一至周五，预约制</dd></div>
        <div><dt>语言</dt><dd>中文 · English · Français</dd></div>
      </dl>
      <p class="body" style="margin-top:28px">也可以直接到展厅来，我们把九个品牌都摆在桌上。</p>
      <a class="text-link" href="showroom.html">查看展厅 →</a>
    </aside>
  </div>
</section>
"""
        + FOOTER
    )


THANKS = (
    head("谢谢", "我们已收到你的留言。")
    + """
<header class="site-header"><div class="container header-in"><a class="logo" href="index.html">CLW</a></div></header>
<section class="page-hero">
  <div class="container">
    <h1>谢谢<span class="en">Thank you.</span></h1>
    <p class="page-hero-note">我们已收到你的留言，会在两个工作日内回复。</p>
    <p style="margin-top:36px"><a class="text-link" href="index.html">返回首页 →</a></p>
  </div>
</section>
</body></html>
"""
)

NOT_FOUND = (
    head("页面不存在", "这个页面不存在。")
    + """
<header class="site-header"><div class="container header-in"><a class="logo" href="index.html">CLW</a></div></header>
<section class="page-hero">
  <div class="container">
    <h1>这张桌子<br />没有摆好<span class="en">This table is not set.</span></h1>
    <p class="page-hero-note">页面不存在，或者已经搬家了。</p>
    <p style="margin-top:36px"><a class="text-link" href="index.html">返回首页 →</a></p>
  </div>
</section>
</body></html>
"""
)



def stamp_assets():
    """Append a cache-busting version to local asset URLs so browsers refetch."""
    ver = datetime.datetime.now().strftime("%Y%m%d%H%M")
    pat = re.compile(r'(src|href)="(\./(?:img|fonts)/[^"?#]+|style\.css)"')
    for f in OUT.glob("*.html"):
        html = f.read_text(encoding="utf-8")
        new = pat.sub(lambda m: f'{m.group(1)}="{m.group(2)}?v={ver}"', html)
        if new != html:
            f.write_text(new, encoding="utf-8")
    return ver


def main():
    (OUT / "index.html").write_text(build_index(), encoding="utf-8")
    (OUT / "about.html").write_text(build_about(), encoding="utf-8")
    (OUT / "brands.html").write_text(build_brands(), encoding="utf-8")
    (OUT / "services.html").write_text(build_services(), encoding="utf-8")
    (OUT / "showroom.html").write_text(build_showroom(), encoding="utf-8")
    (OUT / "contact.html").write_text(build_contact(), encoding="utf-8")
    for i in range(len(SERVICES)):
        (OUT / f"service-{SERVICES[i][5]}.html").write_text(build_service_page(i), encoding="utf-8")
    (OUT / "thanks.html").write_text(THANKS, encoding="utf-8")
    (OUT / "404.html").write_text(NOT_FOUND, encoding="utf-8")
    for i in range(len(BRANDS)):
        (OUT / f"brand-{BRANDS[i][0]}.html").write_text(build_brand_page(i), encoding="utf-8")

    (OUT / "favicon.svg").write_text(FAVICON, encoding="utf-8")
    (OUT / "robots.txt").write_text("User-agent: *\nAllow: /\n", encoding="utf-8")
    pages = ["index", "about", "brands", "services", "showroom", "contact"] + [f"service-{x[5]}" for x in SERVICES] + [f"brand-{b[0]}" for b in BRANDS]
    urls = "\n".join(f"  <url><loc>https://clw.example/{p}.html</loc></url>" for p in pages)
    (OUT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + urls + "\n</urlset>\n", encoding="utf-8")
    ver = stamp_assets()
    print("pages:", len(list(OUT.glob("*.html"))), "| assets stamped", ver)


if __name__ == "__main__":
    main()
