> النسخة الإنجليزية من هذا الملف: [README.md](README.md)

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

A bilingual, RTL-first Arabic perfume storefront built on WordPress, WooCommerce and an Astra child theme. All custom styling lives in `astra-child/style.css`; `astra-child/functions.php` handles style loading, the EGP price symbol, shop grid settings and the custom footer. `seed/seed-content.php` imports the demo content (7 products, 3 categories, home/about/contact pages, menu, currency and cash-on-delivery settings). `playground/blueprint.json` is generated by `tools/build-blueprint.py` and spins the whole store up in WordPress Playground from the demo link above.

Products, brand name and copy are fictional demo content. Photos are Unsplash placeholders (Unsplash License), not real product shots. Theme code is GPL v2 or later.
