<?php
/**
 * Dar Abeer - demo content importer.
 *
 * Creates the 7 products, the 3 product categories, the home / about / contact
 * pages, the navigation menu and the store settings (currency, cash on delivery,
 * free shipping) for the demo store.
 *
 * Run it once on a fresh install, either way:
 *   wp eval-file seed/seed-content.php
 *   (or the Playground blueprint, which calls this file for you)
 *
 * The script is idempotent: if the demo SKU PF-1 already exists it stops.
 * Product photos are Unsplash placeholders, downloaded into the media library.
 * They are free to use under the Unsplash License, not part of the demo content
 * you would ship to a real client.
 *
 * @package Dar_Abeer
 */

if ( ! defined( 'ABSPATH' ) ) {
	fwrite( STDERR, "Run this file through WordPress: wp eval-file seed/seed-content.php\n" );
	exit( 1 );
}

if ( ! class_exists( 'WooCommerce' ) ) {
	echo "WooCommerce is not active. Activate it first.\n";
	return;
}

if ( function_exists( 'wc_get_product_id_by_sku' ) && wc_get_product_id_by_sku( 'PF-1' ) ) {
	echo "Demo content is already imported. Nothing to do.\n";
	return;
}

require_once ABSPATH . 'wp-admin/includes/file.php';
require_once ABSPATH . 'wp-admin/includes/image.php';
require_once ABSPATH . 'wp-admin/includes/media.php';

/**
 * Download an image into the media library and return its attachment ID.
 */
function dar_abeer_sideload( $url, $name, $alt ) {
	$tmp = download_url( $url, 90 );
	if ( is_wp_error( $tmp ) ) {
		echo "DLFAIL:$name:" . $tmp->get_error_message() . "\n";
		return 0;
	}
	$file = array(
		'name'     => sanitize_file_name( $name ) . '.jpg',
		'tmp_name' => $tmp,
	);
	$up = wp_handle_sideload( $file, array( 'test_form' => false ) );
	if ( ! empty( $up['error'] ) ) {
		echo "UPFAIL:$name:" . $up['error'] . "\n";
		@unlink( $tmp );
		return 0;
	}
	$id = wp_insert_attachment(
		array(
			'post_mime_type' => $up['type'],
			'post_title'     => $alt,
			'post_status'    => 'inherit',
		),
		$up['file']
	);
	if ( is_wp_error( $id ) ) {
		return 0;
	}
	wp_update_attachment_metadata( $id, wp_generate_attachment_metadata( $id, $up['file'] ) );
	update_post_meta( $id, '_wp_attachment_image_alt', $alt );
	return (int) $id;
}

/* Images: Unsplash placeholders, Unsplash License (free to use). */
$src = array(
	'hero'  => array( 'https://images.unsplash.com/photo-1733660227163-01bc46e0d7d7?auto=format&fit=crop&w=900&h=1150&q=80', 'dar-abeer-hero', 'زجاجة عطر عنبرية على حرير' ),
	'p1'    => array( 'https://images.unsplash.com/photo-1615108395437-df128ad79e80?auto=format&fit=crop&w=800&h=800&q=80', 'mask-al-layl', 'عطر مسك الليل' ),
	'p2'    => array( 'https://images.unsplash.com/photo-1608721279136-cd41b752fa41?auto=format&fit=crop&w=800&h=800&q=80', 'oud-malaki', 'عطر عود ملكي' ),
	'p3'    => array( 'https://images.unsplash.com/photo-1543422655-ac1c6ca993ed?auto=format&fit=crop&w=800&h=800&q=80', 'yasmin-dimashqi', 'عطر ياسمين دمشقي' ),
	'p4'    => array( 'https://images.unsplash.com/photo-1638295916768-459f6cf440bc?auto=format&fit=crop&w=800&h=800&q=80', 'anbar-dhahabi', 'عطر عنبر ذهبي' ),
	'p5'    => array( 'https://images.unsplash.com/photo-1720423738890-37689a6f6b95?auto=format&fit=crop&w=800&h=800&q=80', 'ward-taifi', 'عطر ورد طائفي' ),
	'p6'    => array( 'https://images.unsplash.com/photo-1720423514789-15a33e59fc81?auto=format&fit=crop&w=800&h=800&q=80', 'sandal-abyad', 'عطر صندل أبيض' ),
	'p7'    => array( 'https://images.unsplash.com/photo-1733660227168-444e3c751a1e?auto=format&fit=crop&w=800&h=800&q=80', 'bergamot-itali', 'عطر برغموت إيطالي' ),
	'story' => array( 'https://images.unsplash.com/photo-1672848700906-2b8ca62639e4?auto=format&fit=crop&w=1000&h=760&q=80', 'dar-abeer-atelier', 'زجاجات عطر في ورشة الدار' ),
);

$img = array();
foreach ( $src as $key => $item ) {
	$id        = dar_abeer_sideload( $item[0], $item[1], $item[2] );
	$img[ $key ] = $id ? wp_get_attachment_image_url( $id, 'full' ) : $item[0];
	if ( ! $id ) {
		echo "IMG_MISSING:$key\n";
	}
}

/* Categories. */
$cats     = array( 'عطور نسائية', 'عطور رجالية', 'مسك وعود' );
$cat_ids  = array();
foreach ( $cats as $cat ) {
	$term = term_exists( $cat, 'product_cat' );
	if ( ! $term ) {
		$term = wp_insert_term( $cat, 'product_cat' );
	}
	if ( ! is_wp_error( $term ) ) {
		$cat_ids[ $cat ] = (int) $term['term_id'];
	}
}

/*
 * Products: name, regular price, sale price ('' = none), category,
 * image key, menu order, featured, short description, long description.
 */
$products = array(
	array(
		'مسك الليل', '850', '', 'مسك وعود', 'p1', 1, 1,
		'مسك أبيض دافئ يفتح بالعود والزعفران، وينتهي بقاعدة عنبرية ناعمة.',
		'تركيبة مسكية شرقية تُفتح بالزعفران والورد، ثم يظهر قلبها العودي بعد نصف ساعة، لتستقر على مسك أبيض دافئ. مناسبة للسهرات وللشتاء، وتدوم من ٨ إلى ١٠ ساعات.',
	),
	array(
		'عود ملكي', '1450', '1250', 'مسك وعود', 'p2', 2, 1,
		'عود كمبودي معتّق مع ورد وعنبر. تركيز ٢٥٪، ويأتي في زجاجة ٥٠ مل.',
		'أقوى تركيبات الدار: عود كمبودي معتّق ثلاث سنوات، مع قلب من الورد الطائفي وقاعدة عنبرية. نقطتان تكفيان لليوم كامل.',
	),
	array(
		'ياسمين دمشقي', '690', '', 'عطور نسائية', 'p3', 3, 0,
		'ياسمين ندي مع برغموت في البداية وفانيليا خفيفة في النهاية.',
		'ياسمين دمشقي طبيعي بنسبة عالية، يمنح إحساسًا نديًا صباحيًا. خفيف ومناسب للعمل والجو الحار.',
	),
	array(
		'عنبر ذهبي', '1100', '', 'عطور نسائية', 'p4', 4, 1,
		'عنبر ومسك حريري بقاعدة خشبية دافئة. زجاجة ١٠٠ مل.',
		'مزيج من العنبر والمسك الحريري فوق قاعدة من خشب الصندل. عطر مسائي دافئ، يلتصق بالملابس ويبقى لأيام.',
	),
	array(
		'ورد طائفي', '980', '890', 'عطور نسائية', 'p5', 5, 0,
		'ورد طائفي مركّز مع ليتشي ومسك أبيض في النهاية.',
		'ورد طائفي مقطّر على البارد، يفتح بحلاوة الليتشي ثم يستقر على مسك أبيض نظيف. من أنثى التركيبات وأكثرها طلبًا في الصيف.',
	),
	array(
		'صندل أبيض', '760', '', 'عطور رجالية', 'p6', 6, 1,
		'صندل كريمي مع حبق ومسك أبيض. نظيف ومناسب للنهار.',
		'عطر رجالي هادئ: صندل كريمي، حبق طازج، ومسك أبيض. يناسب المكتب والجامعة، ولا يزعج من حولك.',
	),
	array(
		'برغموت إيطالي', '820', '', 'عطور رجالية', 'p7', 7, 0,
		'برغموت إيطالي مع جريب فروت وحبق، قاعدة أرز ومسك.',
		'انطلاقة حمضية حادة من البرغموت والجريب فروت، تهدأ إلى قلب من الحبق وقاعدة من خشب الأرز. عطر صيفي منعش.',
	),
);

foreach ( $products as $p ) {
	$product = new WC_Product_Simple();
	$product->set_name( $p[0] );
	$product->set_regular_price( $p[1] );
	if ( '' !== $p[2] ) {
		$product->set_sale_price( $p[2] );
	}
	$product->set_short_description( $p[6] );
	$product->set_description( '<p>' . $p[7] . '</p>' );
	$product->set_status( 'publish' );
	$product->set_catalog_visibility( 'visible' );
	$product->set_featured( (bool) $p[8] );
	$product->set_menu_order( $p[5] );
	$product->set_stock_status( 'instock' );
	if ( isset( $cat_ids[ $p[3] ] ) ) {
		$product->set_category_ids( array( $cat_ids[ $p[3] ] ) );
	}
	$product->set_sku( 'PF-' . $p[5] );
	$pid = $product->save();
	$att = dar_abeer_sideload( $src[ $p[4] ][0], $src[ $p[4] ][1] . '-product', $p[0] );
	if ( $att ) {
		set_post_thumbnail( $pid, $att );
	}
	echo "PRODUCT:$pid:" . $p[0] . "\n";
}

/* Pages. */
$shop_url = wc_get_page_permalink( 'shop' );
$cat_link = function ( $name ) use ( $cat_ids ) {
	if ( ! isset( $cat_ids[ $name ] ) ) {
		return home_url( '/shop/' );
	}
	$link = get_term_link( $cat_ids[ $name ], 'product_cat' );
	return is_wp_error( $link ) ? home_url( '/shop/' ) : $link;
};

$home_html = <<<'HTML'
<section class="pf-hero">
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
    [products limit="6" columns="3" orderby="menu_order" order="ASC"]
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
</section>
HTML;

$home_html = strtr(
	$home_html,
	array(
		'%%SHOP%%'    => esc_url( $shop_url ),
		'%%ABOUT%%'   => esc_url( home_url( '/about/' ) ),
		'%%CONTACT%%' => esc_url( home_url( '/contact/' ) ),
		'%%HERO%%'    => esc_url( $img['hero'] ),
		'%%STORY%%'   => esc_url( $img['story'] ),
		'%%P3%%'      => esc_url( $img['p3'] ),
		'%%P6%%'      => esc_url( $img['p6'] ),
		'%%P2%%'      => esc_url( $img['p2'] ),
		'%%CAT1%%'    => esc_url( $cat_link( 'عطور نسائية' ) ),
		'%%CAT2%%'    => esc_url( $cat_link( 'عطور رجالية' ) ),
		'%%CAT3%%'    => esc_url( $cat_link( 'مسك وعود' ) ),
	)
);

$about_html = '<div class="pf-page"><div class="wrap">'
	. '<p>دار عَبير ورشة عطور مصرية بدأت في ٢٠١٩، متخصصة في تركيب العطور الشرقية والفرنسية وتعبئتها محليًا.</p>'
	. '<h2>كيف نعمل؟</h2>'
	. '<p>نستورد الزيوت العطرية المركّزة من موردين معتمدين، ثم نركّبها ونخففها بنسب محددة داخل ورشتنا في القاهرة، ونعبّئها يدويًا في زجاجات قابلة لإعادة الملء.</p>'
	. '<h2>التركيز والثبات</h2>'
	. '<p>كل تركيبة من تركيباتنا بتركيز EDP بين ٢٠٪ و٢٥٪، وهي نسبة أعلى من المتوسط في السوق المصري، وتدوم من ٨ إلى ١٠ ساعات على البشرة.</p>'
	. '<h2>الشحن والاسترجاع</h2>'
	. '<p>نشحن لكل محافظات مصر خلال ٢ إلى ٤ أيام عمل، والشحن مجاني للطلبات فوق ١٠٠٠ ج.م. لو العطر مش مناسب، تقدر تستبدله أو ترجعه خلال ١٤ يومًا من الاستلام.</p>'
	. '<p><a class="pf-btn" href="' . esc_url( $shop_url ) . '">تسوّق المجموعة</a></p>'
	. '</div></div>';

$contact_html = '<div class="pf-page"><div class="wrap">'
	. '<p>فريق الدار متاح من السبت للخميس، من ١٠ صباحًا إلى ٧ مساءً.</p>'
	. '<h2>بيانات التواصل</h2>'
	. '<p>البريد: info@dar-abeer.example<br>الواتساب: ‎+20 100 000 0000<br>العنوان: ١٥ شارع الجلاء، وسط البلد، القاهرة</p>'
	. '<h2>استفسارات الجملة</h2>'
	. '<p>لو عندك محل أو صالون وعايز تعرف أسعار الجملة، ابعتلنا على البريد وفريق المبيعات هيتواصل معاك.</p>'
	. '</div></div>';

$pages = array(
	'home'    => array( 'الرئيسية', 'home', $home_html ),
	'about'   => array( 'من نحن', 'about', $about_html ),
	'contact' => array( 'تواصل معنا', 'contact', $contact_html ),
);
$page_ids = array();
foreach ( $pages as $key => $page ) {
	$existing = get_page_by_path( $page[1] );
	$args     = array(
		'post_title'   => $page[0],
		'post_name'    => $page[1],
		'post_content' => $page[2],
		'post_status'  => 'publish',
		'post_type'    => 'page',
	);
	if ( $existing ) {
		$args['ID'] = $existing->ID;
	}
	$id               = wp_insert_post( $args );
	$page_ids[ $key ] = $id;
	echo "PAGE:$key:$id\n";
}

/* Site settings. */
update_option( 'show_on_front', 'page' );
update_option( 'page_on_front', $page_ids['home'] );
update_option( 'blogname', 'دار عَبير' );
update_option( 'blogdescription', 'عطور شرقية وفرنسية فاخرة' );
update_option( 'permalink_structure', '/%postname%/' );
update_option( 'timezone_string', 'Africa/Cairo' );

/* WooCommerce store settings. */
update_option( 'woocommerce_currency', 'EGP' );
update_option( 'woocommerce_price_num_decimals', 0 );
update_option( 'woocommerce_currency_pos', 'right_space' );
update_option( 'woocommerce_default_country', 'EG' );
update_option( 'woocommerce_calc_taxes', 'no' );
update_option( 'woocommerce_enable_guest_checkout', 'yes' );
update_option( 'woocommerce_enable_checkout_login_reminder', 'no' );
update_option(
	'woocommerce_cod_settings',
	array(
		'enabled'      => 'yes',
		'title'        => 'الدفع عند الاستلام',
		'description'  => 'ادفع كاش للمندوب عند وصول الطلب.',
		'instructions' => 'سيتواصل معك المندوب قبل التسليم.',
	)
);
update_option( 'woocommerce_task_list_hidden', 'yes' );
update_option(
	'woocommerce_onboarding_profile',
	array(
		'skipped'   => true,
		'completed' => true,
	)
);

$zone = new WC_Shipping_Zone();
$zone->set_zone_name( 'مصر' );
$zone->add_location( 'EG', 'country' );
$zone->save();
$zone->add_shipping_method( 'free_shipping' );

$shop_id = wc_get_page_id( 'shop' );
if ( $shop_id > 0 ) {
	wp_update_post(
		array(
			'ID'         => $shop_id,
			'post_title' => 'المتجر',
		)
	);
}

/* Navigation menu. */
$menu_name = 'القائمة الرئيسية';
$menu      = wp_get_nav_menu_object( $menu_name );
if ( $menu ) {
	wp_delete_nav_menu( $menu->term_id );
}
$menu_id = wp_create_nav_menu( $menu_name );
$items   = array(
	array( 'الرئيسية', home_url( '/' ) ),
	array( 'المتجر', $shop_url ),
	array( 'عطور نسائية', $cat_link( 'عطور نسائية' ) ),
	array( 'عطور رجالية', $cat_link( 'عطور رجالية' ) ),
	array( 'من نحن', home_url( '/about/' ) ),
	array( 'تواصل معنا', home_url( '/contact/' ) ),
	array( 'السلة', wc_get_cart_url() ),
);
foreach ( $items as $i => $item ) {
	wp_update_nav_menu_item(
		$menu_id,
		0,
		array(
			'menu-item-title'    => $item[0],
			'menu-item-url'      => $item[1],
			'menu-item-status'   => 'publish',
			'menu-item-position' => $i + 1,
		)
	);
}
set_theme_mod( 'nav_menu_locations', array( 'primary' => $menu_id ) );

flush_rewrite_rules( false );
echo "DONE\n";
