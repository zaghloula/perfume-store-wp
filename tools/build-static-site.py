#!/usr/bin/env python3
"""
Build the static export of the Dar Abeer storefront.

The WordPress build renders these pages from seed/seed-content.php and the
Astra child theme. This script renders the same storefront as plain HTML for
GitHub Pages: same copy, same markup classes, same child-theme CSS and the same
motion script, so the design and the animations are identical.

Usage:  python3 tools/build-static-site.py      (writes docs/)

docs/assets/theme.css and docs/assets/dar-abeer.js are copies of the child
theme's files, regenerated here so they cannot drift. docs/assets/base.css and
docs/assets/site.js are hand-written source and are left alone.
"""

import re
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
OUT = HERE.parent / "docs"

# --------------------------------------------------------------------------
# Data: mirrors the $products array in seed/seed-content.php
# --------------------------------------------------------------------------

PRODUCTS = [
    dict(
        slug="mask-al-layl", name="مسك الليل", sku="PF-1", price="850", sale=None,
        cat="مسك وعود", img="p1", alt="عطر مسك الليل", featured=True,
        short="مسك أبيض دافئ يفتح بالعود والزعفران، وينتهي بقاعدة عنبرية ناعمة.",
        long="تركيبة مسكية شرقية تُفتح بالزعفران والورد، ثم يظهر قلبها العودي بعد نصف ساعة، لتستقر على مسك أبيض دافئ. مناسبة للسهرات وللشتاء، وتدوم من ٨ إلى ١٠ ساعات.",
    ),
    dict(
        slug="oud-malaki", name="عود ملكي", sku="PF-2", price="1450", sale="1250",
        cat="مسك وعود", img="p2", alt="عطر عود ملكي", featured=True,
        short="عود كمبودي معتّق مع ورد وعنبر. تركيز ٢٥٪، ويأتي في زجاجة ٥٠ مل.",
        long="أقوى تركيبات الدار: عود كمبودي معتّق ثلاث سنوات، مع قلب من الورد الطائفي وقاعدة عنبرية. نقطتان تكفيان لليوم كامل.",
    ),
    dict(
        slug="yasmin-dimashqi", name="ياسمين دمشقي", sku="PF-3", price="690", sale=None,
        cat="عطور نسائية", img="p3", alt="عطر ياسمين دمشقي", featured=False,
        short="ياسمين ندي مع برغموت في البداية وفانيليا خفيفة في النهاية.",
        long="ياسمين دمشقي طبيعي بنسبة عالية، يمنح إحساسًا نديًا صباحيًا. خفيف ومناسب للعمل والجو الحار.",
    ),
    dict(
        slug="anbar-dhahabi", name="عنبر ذهبي", sku="PF-4", price="1100", sale=None,
        cat="عطور نسائية", img="p4", alt="عطر عنبر ذهبي", featured=True,
        short="عنبر ومسك حريري بقاعدة خشبية دافئة. زجاجة ١٠٠ مل.",
        long="مزيج من العنبر والمسك الحريري فوق قاعدة من خشب الصندل. عطر مسائي دافئ، يلتصق بالملابس ويبقى لأيام.",
    ),
    dict(
        slug="ward-taifi", name="ورد طائفي", sku="PF-5", price="980", sale="890",
        cat="عطور نسائية", img="p5", alt="عطر ورد طائفي", featured=False,
        short="ورد طائفي مركّز مع ليتشي ومسك أبيض في النهاية.",
        long="ورد طائفي مقطّر على البارد، يفتح بحلاوة الليتشي ثم يستقر على مسك أبيض نظيف. من أنثى التركيبات وأكثرها طلبًا في الصيف.",
    ),
    dict(
        slug="sandal-abyad", name="صندل أبيض", sku="PF-6", price="760", sale=None,
        cat="عطور رجالية", img="p6", alt="عطر صندل أبيض", featured=True,
        short="صندل كريمي مع حبق ومسك أبيض. نظيف ومناسب للنهار.",
        long="عطر رجالي هادئ: صندل كريمي، حبق طازج، ومسك أبيض. يناسب المكتب والجامعة، ولا يزعج من حولك.",
    ),
    dict(
        slug="bergamot-itali", name="برغموت إيطالي", sku="PF-7", price="820", sale=None,
        cat="عطور رجالية", img="p7", alt="عطر برغموت إيطالي", featured=False,
        short="برغموت إيطالي مع جريب فروت وحبق، قاعدة أرز ومسك.",
        long="انطلاقة حمضية حادة من البرغموت والجريب فروت، تهدأ إلى قلب من الحبق وقاعدة من خشب الأرز. عطر صيفي منعش.",
    ),
]

def motion_js():
    """The child theme's motion script, inlined into each page.

    Loading it as a separate file means a slow first fetch can beat the 2.5s
    no-motion fallback in the head, which would drop the reveal class and show
    the storefront with no animation at all. Inlined, it runs before first
    paint and the animations are always there.
    """
    return (HERE.parent / "astra-child" / "assets" / "dar-abeer.js").read_text(encoding="utf-8")


BRAND = "دار عَبير"
TAGLINE = "عطور شرقية وفرنسية فاخرة"
YEAR = "2026"

# --------------------------------------------------------------------------
# Partials
# --------------------------------------------------------------------------

NAV = [
    ("index.html", "الرئيسية"),
    ("shop.html", "المتجر"),
    ("shop.html", "عطور نسائية"),
    ("shop.html", "عطور رجالية"),
    ("about.html", "من نحن"),
    ("contact.html", "تواصل معنا"),
]

HEADER = """<header id="masthead" class="site-header">
  <div class="pf-header">
    <div class="site-branding">
      <p class="site-title"><a href="index.html" rel="home">%s</a></p>
      <p class="site-description">%s</p>
    </div>
    <nav class="main-navigation" aria-label="القائمة الرئيسية">
      <ul class="main-header-menu">
%s
      </ul>
    </nav>
    <div class="pf-header__cart">
      <a class="ast-header-cart-title" href="shop.html"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 6h2l2.2 9.2a2 2 0 0 0 2 1.6h6.4a2 2 0 0 0 2-1.6L20 9H7"/><circle cx="10.5" cy="20" r="1.2"/><circle cx="17.5" cy="20" r="1.2"/></svg>السلة</a>
    </div>
    <button class="pf-menu-toggle" type="button" aria-label="القائمة" aria-expanded="false">
      <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg>
    </button>
  </div>
</header>
""" % (BRAND, TAGLINE, "\n".join(
    '        <li class="menu-item"><a class="menu-link" href="%s">%s</a></li>' % (href, label)
    for href, label in NAV))

FOOTER = """<footer class="pf-footer">
  <div class="pf-footer__grid">
    <div>
      <span class="pf-brand">دار عَبير</span>
      <p style="margin:0 0 10px">عطور شرقية وفرنسية تُركّب وتُعبّأ في القاهرة، وتوصل لكل محافظات مصر.</p>
      <p style="margin:0">القاهرة، مصر<br>info@dar-abeer.example</p>
    </div>
    <div>
      <h4>تسوّق</h4>
      <a href="shop.html">كل العطور</a>
      <a href="shop.html">عطور نسائية</a>
      <a href="shop.html">عطور رجالية</a>
      <a href="shop.html">مسك وعود</a>
    </div>
    <div>
      <h4>المساعدة</h4>
      <a href="shop.html">سلة المشتريات</a>
      <a href="contact.html">تواصل معنا</a>
      <a href="about.html">من نحن</a>
      <a href="shop.html">الشحن والاسترجاع</a>
    </div>
  </div>
  <div class="pf-footer__bottom">© %s دار عَبير — متجر تجريبي لأغراض العرض. جميع الحقوق محفوظة.</div>
</footer>
""" % YEAR

HEAD = """<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>__TITLE__</title>
<meta name="description" content="__DESC__">
<meta property="og:title" content="__TITLE__">
<meta property="og:description" content="__DESC__">
<meta property="og:type" content="website">
<meta property="og:locale" content="ar_EG">
<meta property="og:image" content="assets/img/hero.jpg">
<script>
__MOTION__
</script>
<script>document.documentElement.classList.add("pf-motion");setTimeout(function(){if(!window.__pfMotion){document.documentElement.classList.remove("pf-motion");}},2500);</script>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Tajawal:wght@300;400;500;700;800&family=Amiri:wght@400;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/base.css">
<link rel="stylesheet" href="assets/theme.css">
</head>
<body class="__BODY__">
"""

TAIL = """<div class="pf-toast" id="pf-toast" role="status" aria-live="polite"></div>
<script src="assets/site.js" defer></script>
</body>
</html>
"""

# --------------------------------------------------------------------------
# Product markup (same classes WooCommerce + Astra produce)
# --------------------------------------------------------------------------


def money(value):
    return "{:,}".format(int(value))


def price_html(p):
    cur = '<span class="woocommerce-Price-currencySymbol">ج.م</span>'

    def amount(v):
        return ('<span class="woocommerce-Price-amount amount"><bdi>%s&nbsp;%s</bdi></span>'
                % (money(v), cur))

    if p["sale"]:
        return ('<span class="price"><del aria-hidden="true">%s</del> <ins aria-hidden="true">%s</ins>'
                '<span class="screen-reader-text">السعر الأصلي: %s ج.م، السعر الحالي: %s ج.م</span></span>'
                % (amount(p["price"]), amount(p["sale"]), money(p["price"]), money(p["sale"])))
    return '<span class="price">%s</span>' % amount(p["price"])


def card(p):
    classes = ["product", "type-product", "status-publish", "instock",
               "has-post-thumbnail", "shipping-taxable", "purchasable", "product-type-simple"]
    if p["sale"]:
        classes.append("sale")
    if p["featured"]:
        classes.append("featured")
    badge = '<span class="onsale">خصم</span>' if p["sale"] else ""
    return """      <li class="%s">
        <a href="%s.html" class="woocommerce-LoopProduct-link woocommerce-loop-product__link">%s
          <img width="800" height="800" src="assets/img/%s.jpg" class="attachment-woocommerce_thumbnail size-woocommerce_thumbnail" alt="%s" loading="lazy" decoding="async">
          <span class="ast-woo-product-category">%s</span>
          <h2 class="woocommerce-loop-product__title">%s</h2>
          %s
        </a>
        <a href="%s.html" data-quantity="1" class="button product_type_simple add_to_cart_button ajax_add_to_cart" aria-label="أضف إلى السلة: %s" rel="nofollow">أضف إلى السلة</a>
      </li>""" % (" ".join(classes), p["slug"], badge, p["img"], p["alt"],
                   p["cat"], p["name"], price_html(p), p["slug"], p["name"])


def grid(items):
    return '<ul class="products columns-3">\n%s\n      </ul>' % "\n".join(card(p) for p in items)


def page(title, desc, body_class, main):
    # WooCommerce adds its own body class on every page of a store; the child
    # theme's product-grid CSS is scoped to it.
    body_class = "woocommerce " + body_class
    head = (HEAD.replace("__TITLE__", title).replace("__DESC__", desc)
            .replace("__BODY__", body_class).replace("__MOTION__", motion_js()))
    return (head
            + HEADER + '\n<main id="primary" class="site-main">\n' + main
            + '\n</main>\n' + FOOTER + TAIL)


# --------------------------------------------------------------------------
# Home (verbatim from seed/seed-content.php)
# --------------------------------------------------------------------------

HOME_HTML = """<section class="pf-hero">
  <div class="wrap pf-hero__grid">
    <div class="pf-hero__text">
      <span class="pf-eyebrow">مجموعة ٢٠٢٦</span>
      <h1>عطر يبقى في الذاكرة</h1>
      <p>عطور شرقية وفرنسية مركّزة، نُعدّها بأيدي عطّارين في القاهرة، ونوصّلها لبابك في كل المحافظات.</p>
      <div class="pf-hero__cta">
        <a class="pf-btn" href="%%SHOP%%">تسوّق المجموعة</a>
        <a class="pf-btn pf-btn--ghost" href="%%ABOUT%%">قصة الدار</a>
      </div>
      <div class="pf-hero__meta"><span>شحن مجاني فوق ١٠٠٠ ج.م</span><span>الدفع عند الاستلام</span><span>ضمان الأصالة</span></div>
    </div>
    <div class="pf-hero__media">
      <img src="%%HERO%%" alt="عطر من مجموعة دار عبير">
      <div class="pf-hero__badge"><b>٤.٩ / ٥</b>من ٢١٤ تقييمًا</div>
    </div>
  </div>
</section>

<section class="pf-strip">
  <div class="wrap pf-strip__grid">
    <div class="pf-strip__item"><svg viewBox="0 0 24 24"><path d="M3 7h11v9H3zM14 10h4l3 3v3h-7z"/><circle cx="7" cy="18" r="1.6"/><circle cx="17.5" cy="18" r="1.6"/></svg><span>شحن مجاني للطلبات فوق ١٠٠٠ ج.م</span></div>
    <div class="pf-strip__item"><svg viewBox="0 0 24 24"><path d="M12 3l7 3v6c0 4-3 7-7 9-4-2-7-5-7-9V6z"/><path d="M9 12l2 2 4-4"/></svg><span>منتجات أصلية ١٠٠٪ مع ضمان الاسترجاع</span></div>
    <div class="pf-strip__item"><svg viewBox="0 0 24 24"><rect x="3" y="6" width="18" height="12" rx="2"/><circle cx="12" cy="12" r="2.5"/></svg><span>الدفع عند الاستلام في كل المحافظات</span></div>
  </div>
</section>

<section class="pf-sec">
  <div class="wrap">
    <div class="pf-head">
      <span class="pf-eyebrow">الأكثر طلبًا</span>
      <h2>عطور يطلبها عملاؤنا كل أسبوع</h2>
      <p>ست تركيبات من أكثر ما يُطلب في المتجر، جاهزة للتوصيل من القاهرة خلال ٤٨ ساعة.</p>
    </div>
    %%PRODUCTS%%
    <div class="pf-more"><a class="pf-btn pf-btn--ghost" href="%%SHOP%%">عرض كل العطور</a></div>
  </div>
</section>

<section class="pf-sec pf-sec--ivory">
  <div class="wrap">
    <div class="pf-head">
      <span class="pf-eyebrow">تصفّح</span>
      <h2>اختر عائلتك العطرية</h2>
      <p>ثلاث عائلات تغطي أغلب الأذواق، من الورد الطائفي إلى العود المعتّق.</p>
    </div>
    <div class="pf-cats">
      <a class="pf-cat" href="%%CAT1%%"><img src="%%P3%%" alt="عطور نسائية"><span>عطور نسائية<small>ورد، ياسمين، عنبر</small></span></a>
      <a class="pf-cat" href="%%CAT2%%"><img src="%%P6%%" alt="عطور رجالية"><span>عطور رجالية<small>صندل، برغموت، حبق</small></span></a>
      <a class="pf-cat" href="%%CAT3%%"><img src="%%P2%%" alt="مسك وعود"><span>مسك وعود<small>عود كمبودي ومسك أبيض</small></span></a>
    </div>
  </div>
</section>

<section class="pf-sec">
  <div class="wrap pf-story">
    <div>
      <span class="pf-eyebrow">من نحن</span>
      <h2>من القاهرة، إلى كل محافظة</h2>
      <p>بدأت دار عَبير في ٢٠١٩ كورشة صغيرة لتركيب العطور، واليوم نعبّئ أكثر من ٤٠ تركيبة في ورشتنا بالقاهرة، ونشحن لكل محافظات مصر.</p>
      <ul>
        <li>تركيز EDP يتراوح بين ٢٠٪ و٢٥٪، يدوم من ٨ إلى ١٠ ساعات.</li>
        <li>تعبئة وتغليف يدوي، وزجاجات قابلة لإعادة الملء.</li>
        <li>استبدال أو استرجاع مجاني خلال ١٤ يومًا من الاستلام.</li>
      </ul>
      <p style="margin-top:26px"><a class="pf-btn" href="%%ABOUT%%">اعرف أكثر عن الدار</a></p>
    </div>
    <div><img src="%%STORY%%" alt="ورشة دار عبير"></div>
  </div>
</section>

<section class="pf-sec pf-sec--ivory">
  <div class="wrap">
    <div class="pf-head">
      <span class="pf-eyebrow">آراء العملاء</span>
      <h2>ماذا يقول من جرب؟</h2>
    </div>
    <div class="pf-quotes">
      <div class="pf-quote"><span class="pf-stars">★★★★★</span><p>«عود ملكي بجد يستاهل. ثبت على التيشيرت يومين، والريحة مش تقليدية.»</p><cite>منى ع. — القاهرة</cite></div>
      <div class="pf-quote"><span class="pf-stars">★★★★★</span><p>«طلبت صندل أبيض للشغل، خفيف ونضيف ومحدش زهق منه في المكتب.»</p><cite>أحمد س. — الإسكندرية</cite></div>
      <div class="pf-quote"><span class="pf-stars">★★★★☆</span><p>«الطلب وصل في يومين والدفع عند الاستلام، والتغليف كان محترم جدًا.»</p><cite>نور ح. — المنصورة</cite></div>
    </div>
  </div>
</section>

<section class="pf-cta">
  <h2>محتاج مساعدة تختار عطرك؟</h2>
  <p>ابعتلنا المناسبة والميزانية، ونرشّح لك ثلاث تركيبات مناسبة من المتجر.</p>
  <a class="pf-btn" href="%%CONTACT%%">تواصل معنا</a>
</section>"""


def build_home():
    body = HOME_HTML
    for key, value in {
        "%%SHOP%%": "shop.html",
        "%%ABOUT%%": "about.html",
        "%%CONTACT%%": "contact.html",
        "%%HERO%%": "assets/img/hero.jpg",
        "%%STORY%%": "assets/img/story.jpg",
        "%%P3%%": "assets/img/p3.jpg",
        "%%P6%%": "assets/img/p6.jpg",
        "%%P2%%": "assets/img/p2.jpg",
        "%%CAT1%%": "shop.html",
        "%%CAT2%%": "shop.html",
        "%%CAT3%%": "shop.html",
        "%%PRODUCTS%%": grid(PRODUCTS[:6]),
    }.items():
        body = body.replace(key, value)
    return page("%s — %s" % (BRAND, TAGLINE),
                "متجر دار عَبير: عطور شرقية وفرنسية مركّزة تُعبّأ في القاهرة، شحن لكل محافظات مصر والدفع عند الاستلام.",
                "home page", body)


# --------------------------------------------------------------------------
# Shop
# --------------------------------------------------------------------------


def build_shop():
    main = """<section class="pf-sec">
  <div class="wrap">
    <div class="pf-head">
      <span class="pf-eyebrow">المتجر</span>
      <h2>كل العطور</h2>
      <p>سبع تركيبات، تعبئة يدوية، وتوصيل لكل محافظات مصر خلال ٢ إلى ٤ أيام عمل.</p>
    </div>
    %s
  </div>
</section>""" % grid(PRODUCTS)
    return page("المتجر — %s" % BRAND,
                "كل عطور دار عَبير: مسك وعود، عطور نسائية وعطور رجالية بأسعار بالجنيه المصري.",
                "archive post-type-archive woocommerce-page", main)


# --------------------------------------------------------------------------
# Single product
# --------------------------------------------------------------------------


def build_product(p):
    related = [q for q in PRODUCTS if q["slug"] != p["slug"]][:3]
    main = """<div class="wrap">
  <div class="pf-single">
    <div class="pf-single__media">
      <img width="800" height="800" src="assets/img/%(img)s.jpg" alt="%(alt)s">
    </div>
    <div class="pf-single__summary">
      <p class="pf-single__cat">%(cat)s</p>
      <h1 class="product_title entry-title">%(name)s</h1>
      %(price)s
      <div class="woocommerce-product-details__short-description">
        <p class="pf-single__short">%(short)s</p>
      </div>
      <button type="button" class="single_add_to_cart_button button alt" data-pf-demo="1">أضف إلى السلة</button>
      <table class="pf-meta">
        <tr><th>رقم المنتج (SKU)</th><td>%(sku)s</td></tr>
        <tr><th>القسم</th><td>%(cat)s</td></tr>
        <tr><th>الحالة</th><td>متوفر في المخزون</td></tr>
        <tr><th>الشحن</th><td>مجاني للطلبات فوق ١٠٠٠ ج.م — وإلا ٦٠ ج.م لكل المحافظات</td></tr>
        <tr><th>الدفع</th><td>الدفع عند الاستلام</td></tr>
      </table>
    </div>
  </div>
  <div class="pf-single__desc">
    <h2>الوصف</h2>
    <p>%(long)s</p>
    <h2>آراء العملاء</h2>
    <p>لا توجد مراجعات بعد. كن أول من يراجع «%(name)s».</p>
  </div>
</div>
<section class="pf-sec pf-sec--ivory">
  <div class="wrap">
    <div class="pf-head">
      <span class="pf-eyebrow">من نفس العائلة</span>
      <h2>منتجات مشابهة</h2>
    </div>
    %(related)s
  </div>
</section>""" % dict(p, price=price_html(p), related=grid(related))
    return page("%s — %s" % (p["name"], BRAND),
                "%s: %s" % (p["name"], p["short"]),
                "single-product woocommerce-page", main)


# --------------------------------------------------------------------------
# About / contact (verbatim from seed/seed-content.php)
# --------------------------------------------------------------------------

ABOUT = """<div class="pf-page"><div class="wrap">
<h1>من نحن</h1>
<p>دار عَبير ورشة عطور مصرية بدأت في ٢٠١٩، متخصصة في تركيب العطور الشرقية والفرنسية وتعبئتها محليًا.</p>
<h2>كيف نعمل؟</h2>
<p>نستورد الزيوت العطرية المركّزة من موردين معتمدين، ثم نركّبها ونخففها بنسب محددة داخل ورشتنا في القاهرة، ونعبّئها يدويًا في زجاجات قابلة لإعادة الملء.</p>
<h2>التركيز والثبات</h2>
<p>كل تركيبة من تركيباتنا بتركيز EDP بين ٢٠٪ و٢٥٪، وهي نسبة أعلى من المتوسط في السوق المصري، وتدوم من ٨ إلى ١٠ ساعات على البشرة.</p>
<h2>الشحن والاسترجاع</h2>
<p>نشحن لكل محافظات مصر خلال ٢ إلى ٤ أيام عمل، والشحن مجاني للطلبات فوق ١٠٠٠ ج.م. لو العطر مش مناسب، تقدر تستبدله أو ترجعه خلال ١٤ يومًا من الاستلام.</p>
<p><a class="pf-btn" href="shop.html">تسوّق المجموعة</a></p>
</div></div>"""

CONTACT = """<div class="pf-page"><div class="wrap">
<h1>تواصل معنا</h1>
<p>فريق الدار متاح من السبت للخميس، من ١٠ صباحًا إلى ٧ مساءً.</p>
<h2>بيانات التواصل</h2>
<p>البريد: info@dar-abeer.example<br>الواتساب: ‎+20 100 000 0000<br>العنوان: ١٥ شارع الجلاء، وسط البلد، القاهرة</p>
<h2>استفسارات الجملة</h2>
<p>لو عندك محل أو صالون وعايز تعرف أسعار الجملة، ابعتلنا على البريد وفريق المبيعات هيتواصل معاك.</p>
</div></div>"""


def sync_theme_assets():
    """Copy the child theme's stylesheet and motion script into the export."""
    root = HERE.parent
    css = (root / "astra-child" / "style.css").read_text(encoding="utf-8")
    # The Google Fonts @import is loaded from the page head instead, so the
    # fonts start downloading before this stylesheet is parsed.
    css = re.sub(r"^@import url\('https://fonts\.googleapis\.com[^\n]*\n", "", css, flags=re.M)
    (OUT / "assets" / "theme.css").write_text(css, encoding="utf-8")
    stale = OUT / "assets" / "dar-abeer.js"
    if stale.exists():
        stale.unlink()


def main():
    (OUT / "assets" / "img").mkdir(parents=True, exist_ok=True)
    sync_theme_assets()
    written = []

    def write(name, text):
        path = OUT / name
        path.write_text(text, encoding="utf-8")
        written.append((name, len(text.encode("utf-8"))))

    write("index.html", build_home())
    write("shop.html", build_shop())
    write("about.html", page("من نحن — %s" % BRAND,
                             "دار عَبير: ورشة عطور مصرية منذ ٢٠١٩، تركيز EDP بين ٢٠٪ و٢٥٪، شحن لكل المحافظات واسترجاع خلال ١٤ يومًا.",
                             "page", ABOUT))
    write("contact.html", page("تواصل معنا — %s" % BRAND,
                               "بيانات التواصل مع دار عَبير، مواعيد العمل، واستفسارات الجملة.",
                               "page", CONTACT))
    for p in PRODUCTS:
        write("%s.html" % p["slug"], build_product(p))
    (OUT / ".nojekyll").write_text("", encoding="utf-8")

    for name, size in written:
        print("%-28s %6.1f KB" % (name, size / 1024))
    print("\n%d pages in %s" % (len(written), OUT))


if __name__ == "__main__":
    main()
