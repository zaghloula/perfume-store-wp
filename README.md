> النسخة الإنجليزية في نفس الصفحة تحت: [English](#english)

# متجر «دار عَبير» — ووردبريس + ووكومرس

متجر عطور عربي (RTL) مبني على ووردبريس وووكومرس، مع قالب ابن (Child Theme) فوق Astra فيه كل التصميم المخصص: الهوية البصرية العاجية والذهبية، الخطوط العربية، الهيرو، شبكة المنتجات، كروت الأقسام، آراء العملاء، والفوتر.

مشروع عرض (Demo) جاهز أفتحه وأوريه لأي عميل، من غير استضافة ولا حساب.

## المعاينة

اللينك يفتح ووردبريس حقيقي + ووكومرس في المتصفح على WordPress Playground، ويبني المتجر من الملفات اللي في الريبو ده:

https://playground.wordpress.net/?blueprint-url=https://raw.githubusercontent.com/zaghloula/perfume-store-wp/main/playground/blueprint.json

أول فتحة بتاخد من دقيقة لدقيقتين (بينزّل ووردبريس وووكومرس و Astra ويعمل استيراد المحتوى). اللينك بيبني المتجر من الأول كل مرة، فأي تعديل في لوحة التحكم مش بيتحفظ بعد ما تقفل الصفحة. دخول لوحة التحكم: `admin` / `password`.

## نسخة ثابتة (GitHub Pages)

نسخة HTML ثابتة من نفس التصميم، تفتح على طول من غير ووردبريس ومن غير أي ريفريش — دي اللي تبعتها للعميل:

https://zaghloula.github.io/perfume-store-wp/

- الملفات في `docs/`، ومتولّدة بـ `python3 tools/build-static-site.py` من نفس محتوى `seed/seed-content.php`، وبنفس كلاسات ووكومرس وأسترا، فالـ CSS والأنيميشن هو هو.
- الصفحات: الرئيسية، المتجر، ٧ صفحات منتجات، من نحن، تواصل معنا.
- السلة وإتمام الطلب مش موجودين في النسخة الثابتة: لو حد ضغط «أضف إلى السلة» جوه صفحة منتج بتظهر له رسالة صغيرة توضح كده.
- جيت هاب بيخدم الموقع من فرع `gh-pages` (root)، فبعد أي تعديل في القالب أو المحتوى: `python3 tools/build-static-site.py` ثم `git subtree push --prefix docs origin gh-pages`.

## لقطات الشاشة

| سطح المكتب | الموبايل |
| --- | --- |
| ![سطح المكتب](screenshots/desktop.png) | ![الموبايل](screenshots/mobile.png) |

## التقنيات

- WordPress (أحدث إصدار) + WooCommerce
- Astra كقالب أساسي، و`astra-child` قالب ابن فيه التصميم كله
- CSS مخصص فقط، من غير أي بلجن تصميم أو Elementor، عشان يبقى سريع وسهل التعديل
- خطوط Google Fonts: Tajawal للنصوص و Amiri للعناوين

## اللي اتعمل في القالب

- ألوان المتجر كمتغيرات CSS (`--ink` و`--gold` و`--ivory` …) في مكان واحد.
- الهيرو بتاع الصفحة الرئيسية: عنوان كبير، زرارين، شريط تقييم، وصورة بشكل قوس.
- شريط مزايا (شحن مجاني / ضمان أصالة / دفع عند الاستلام) بأيقونات SVG.
- شبكة منتجات ووكومرس: ٣ أعمدة على الديسكتوب، ٢ على الموبايل، صور مربعة بحواف مدورة، سعر بالجنيه، وزرار «أضف إلى السلة» أسود على شكل كبسولة.
- كروت الأقسام الثلاثة بصور وتدرّج غامق تحت النص.
- بلوك «من نحن» + آراء عملاء + بانر CTA غامق.
- فوتر مخصص بالكامل من `functions.php` (Astra's own footer is hidden).
- صفحة المنتج، السلة، وإتمام الطلب: نفس الهوية، من غير Sidebar.
- RTL كامل، وعلامة الجنيه المصري `ج.م` على يمين السعر.
- ووكومرس: ٣ منتجات في الصف، ٩ في الصفحة، شحن مجاني لمصر، ودفع عند الاستلام.

## الحركة والتفاعل

الأنيميشن كله CSS + ملف JS صغير (`astra-child/assets/dar-abeer.js`، متحمّل `defer` من غير jQuery ولا أي مكتبة):

- كارت المنتج: الصورة بتزوم جوه إطار مدوّر، الكارت بيرتفع بظل خفيف، وزرار «أضف إلى السلة» بيطلع من تحت بشفافية.
- الأزرار: انتقال ناعم عند الهوفر وضغطة بسيطة عند الضغط، من غير أي إزاحة في التخطيط.
- الهيدر: ثابت فوق، ولما تنزل في الصفحة بياخد ظل وبلور خفيف، وأيقونات الحساب والسلة بتتحرك عند الهوفر.
- الأقسام: بتظهر بتدرّج (fade + slide) مع السكرول عن طريق IntersectionObserver، بترتيب متتابع.
- الموبايل: بدل الهوفر فيه تفاعل عند اللمس.
- `prefers-reduced-motion`: لو المستخدم مقفّل الحركة في النظام، الأنيميشن بيتوقف والمتجر بيرجع ثابت عادي. ولو الجافاسكريبت مش اتحمّل، المحتوى بيظهر عادي من غير ما يتخبى.

## المحتوى التجريبي

`seed/seed-content.php` بيعمل:

- ٧ منتجات عطور بأسماء ووصف عربي وأسعار بالجنيه (اثنين عليهم خصم)، وSKU من `PF-1` لـ `PF-7`.
- ٣ أقسام: عطور نسائية، عطور رجالية، مسك وعود.
- صفحة رئيسية + «من نحن» + «تواصل معنا»، وقائمة تنقّل كاملة.
- إعدادات المتجر: العملة EGP، الدفع عند الاستلام، شحن مجاني لمصر، واللغة العربية.

الاسكريبت بيشتغل مرة واحدة بس (بيتوقف لو لقى SKU `PF-1` موجود).

الصور كلها من Unsplash كصور مؤقتة، مجانية الاستخدام تحت Unsplash License. مش جزء من الشغل اللي يتسلّم لعميل حقيقي، ولازم تتغير بصور المنتج الفعلية.

## التشغيل على ووردبريس عندك

محتاج WordPress + WooCommerce + Astra. بعد كده:

```bash
# جوه مجلد ووردبريس
cp -r astra-child wp-content/themes/
wp theme activate astra-child
wp eval-file seed/seed-content.php
```

أو تجهيز كامل من الصفر:

```bash
wp core download
wp config create --dbname=perfume --dbuser=root --dbpass=root
wp core install --url=http://localhost:8080 --title="دار عَبير" --admin_user=admin --admin_password=password --admin_email=admin@example.com
wp plugin install woocommerce --activate
wp theme install astra --activate
cp -r astra-child wp-content/themes/
wp theme activate astra-child
wp eval-file seed/seed-content.php
```

لو عدّلت `astra-child/style.css` أو `functions.php` أو `seed/seed-content.php`، أعد بناء ملف الـ blueprint اللي بيشغّل لينك المعاينة:

```bash
python3 tools/build-blueprint.py --url
```

## هيكل الريبو

```
astra-child/            قالب الابن
  style.css             هوية المتجر كلها (CSS)
  functions.php         تحميل الستايلات، علامة الجنيه، إعدادات المتجر، الفوتر
seed/
  seed-content.php      استيراد المحتوى التجريبي
playground/
  blueprint.json        وصفة WordPress Playground (مبنية من الملفات فوق)
tools/
  build-blueprint.py    بيبني blueprint.json من الملفات الفعلية
screenshots/            لقطات سطح المكتب والموبايل
```

## الترخيص

كود القالب تحت GPL v2 أو أحدث (زي Astra وووردبريس). الصور من Unsplash تحت Unsplash License. أسماء المنتجات والنصوص والعلامة «دار عَبير» محتوى تجريبي متخيّل.

---

## English

# دار عَبير · Dar Abeer — Arabic RTL perfume store on WordPress

**Stack:** WordPress · WooCommerce · Astra child theme · PHP · CSS · vanilla JavaScript · Arabic (RTL)
**Live demo:** https://zaghloula.github.io/perfume-store-wp/

A demo / portfolio project: an Arabic right-to-left perfume storefront built on WordPress and WooCommerce, with a custom Astra child theme that carries all of the design — ivory and gold palette, Arabic display fonts, hero, product grid, category cards, testimonials, a custom footer, and a small CSS + JS motion layer.

The brand "دار عَبير", the products and the copy are fictional demo content, and the photos are Unsplash placeholders. The point of the repo is the theme work.

## Live demo

Two ways to look at it:

- **Static copy (no WordPress needed):** https://zaghloula.github.io/perfume-store-wp/
  11 HTML pages generated from the same seed content, using the child theme's own `style.css` and `dar-abeer.js`, so the design and the motion are the same code rather than a lookalike. There is no cart or checkout here: the add-to-cart button on a product page shows a short Arabic note saying so.
- **The real WordPress + WooCommerce store**, built from this repo's `playground/blueprint.json` in WordPress Playground:
  https://playground.wordpress.net/?blueprint-url=https://raw.githubusercontent.com/zaghloula/perfume-store-wp/main/playground/blueprint.json

  First open takes one to two minutes, because Playground installs WordPress, WooCommerce and Astra and then imports the demo content. It rebuilds the store on every reload, so anything changed in wp-admin is not saved. Admin login: `admin` / `password`.

## Screenshots

Home page hero — arched product image, Arabic display type, rating badge:

![Home page hero](screenshots/hero-desktop.png)

A product card on hover — the card lifts, the photo zooms inside its rounded frame, and "أضف إلى السلة" fades in:

![Product card on hover](screenshots/product-card-hover.png)

Mobile at 390px — stacked hero, 2-column product grid:

<img src="screenshots/mobile-390.png" width="330" alt="Mobile layout at 390px">

Full-page captures:

| Desktop (1440px) | Mobile |
| --- | --- |
| ![Full desktop page](screenshots/desktop.png) | ![Full mobile page](screenshots/mobile.png) |

## What the theme does

- Every store colour as a CSS variable in one place (`--ink`, `--gold`, `--ivory`, …).
- Home hero: large headline, two buttons, a rating line, and the arched product image.
- Feature strip (free shipping / authenticity guarantee / cash on delivery) with inline SVG icons.
- WooCommerce product grid: three columns on desktop, two on mobile, square images with rounded corners, EGP prices with the Egyptian pound mark on the right, and a black pill-shaped add-to-cart button.
- Three category cards with photos and a dark gradient behind the text.
- About block, customer testimonials, dark CTA banner.
- Footer built entirely in `functions.php` (Astra's own footer is hidden).
- Product, cart and checkout pages keep the same identity, with no sidebar.
- Full RTL, with WooCommerce set to 3 products per row and 9 per page, free shipping to Egypt, and cash on delivery.

## Motion and interaction

All of it is CSS plus one small dependency-free script (`astra-child/assets/dar-abeer.js`, loaded with `defer`, no jQuery, no animation library):

- Product card: the photo zooms inside the rounded frame, the card lifts with a soft shadow, and the add-to-cart button fades up from below.
- Buttons: a smooth colour transition on hover and a small press on click, with no layout shift.
- Header: sticky, and it picks up a shadow and a light blur once you scroll; the account and cart icons move on hover.
- Sections fade and slide in on scroll through `IntersectionObserver`, in a staggered order.
- Touch devices get a touch state instead of hover.
- `prefers-reduced-motion` stops the animation and leaves a plain static storefront. If the script never loads, the content still shows: a `pf-motion` class is set before first paint and dropped again after 2.5s when the script is missing.

## Demo content

`seed/seed-content.php` imports:

- 7 perfume products with Arabic names, descriptions and EGP prices (two of them on sale), SKUs `PF-1` to `PF-7`.
- 3 categories: عطور نسائية, عطور رجالية, مسك وعود.
- Home, About and Contact pages, plus a full navigation menu.
- Store settings: currency EGP, price symbol on the right, cash on delivery, free shipping to Egypt, and Arabic as the site language.

The script runs once: it stops if the SKU `PF-1` already exists.

All photos are Unsplash placeholders under the Unsplash License. They are not product shots and would be replaced with real ones for a real store.

## Run it locally

Needs WordPress + WooCommerce + Astra. Then:

```bash
# inside a WordPress install
cp -r astra-child wp-content/themes/
wp theme activate astra-child
wp eval-file seed/seed-content.php
```

Or from nothing:

```bash
wp core download
wp config create --dbname=perfume --dbuser=root --dbpass=root
wp core install --url=http://localhost:8080 --title="دار عَبير" --admin_user=admin --admin_password=password --admin_email=admin@example.com
wp plugin install woocommerce --activate
wp theme install astra --activate
cp -r astra-child wp-content/themes/
wp theme activate astra-child
wp eval-file seed/seed-content.php
```

## Rebuilding the static copy

The pages in `docs/` are generated from `seed/seed-content.php` and the theme, and GitHub Pages serves them from the `gh-pages` branch (root):

```bash
python3 tools/build-static-site.py
git subtree push --prefix docs origin gh-pages
```

If you change `astra-child/style.css`, `astra-child/functions.php` or `seed/seed-content.php`, rebuild the Playground blueprint as well:

```bash
python3 tools/build-blueprint.py --url
```

## Repo structure

```
astra-child/            child theme
  style.css             the whole store identity (CSS)
  functions.php         stylesheet loading, motion script, pound symbol, shop settings, footer
  assets/dar-abeer.js   motion layer (hover, sticky header, scroll reveals)
seed/
  seed-content.php      demo content import (products, categories, pages, settings)
playground/
  blueprint.json        WordPress Playground recipe, built from the files above
docs/                   static copy of the storefront (GitHub Pages source)
screenshots/            desktop, hover and mobile captures
tools/
  build-blueprint.py    builds playground/blueprint.json from the real files
  build-static-site.py  builds the static pages in docs/
```

## Credits and license

Theme code is GPL v2 or later, like Astra and WordPress. Photos are from Unsplash under the Unsplash License. Product names, copy and the "دار عَبير" brand are fictional demo content.
