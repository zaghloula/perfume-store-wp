<?php
/**
 * Dar Abeer - Astra child theme.
 *
 * Everything the storefront design needs that is not plain CSS lives here:
 * stylesheet loading, the motion script, the Egyptian pound symbol, the shop
 * grid settings, WooCommerce theme support, and the custom footer markup.
 *
 * @package Dar_Abeer
 */

defined( 'ABSPATH' ) || exit;

/**
 * Load the Astra parent stylesheet and this theme's stylesheet.
 */
add_action(
	'wp_enqueue_scripts',
	function () {
		wp_enqueue_style(
			'dar-abeer-parent',
			get_template_directory_uri() . '/style.css',
			array(),
			wp_get_theme( get_template() )->get( 'Version' )
		);
		wp_enqueue_style(
			'dar-abeer',
			get_stylesheet_uri(),
			array( 'dar-abeer-parent' ),
			wp_get_theme()->get( 'Version' )
		);
		wp_enqueue_script(
			'dar-abeer',
			get_stylesheet_directory_uri() . '/assets/dar-abeer.js',
			array(),
			wp_get_theme()->get( 'Version' ),
			array(
				'in_footer' => true,
				'strategy'  => 'defer',
			)
		);
		// Set before first paint so reveal blocks start hidden without a flash,
		// and drop the class again if the script itself never lands.
		wp_add_inline_script(
			'dar-abeer',
			'document.documentElement.classList.add("pf-motion");setTimeout(function(){if(!window.__pfMotion){document.documentElement.classList.remove("pf-motion");}},2500);',
			'before'
		);
	},
	20
);

/**
 * WooCommerce theme support.
 */
add_action(
	'after_setup_theme',
	function () {
		add_theme_support( 'woocommerce' );
		add_theme_support( 'wc-product-gallery-zoom' );
		add_theme_support( 'wc-product-gallery-lightbox' );
		add_theme_support( 'wc-product-gallery-slider' );
	}
);

/**
 * Prices in Egyptian pounds, written the way customers here write them: 850 ج.م
 */
add_filter(
	'woocommerce_currency_symbol',
	function ( $symbol, $currency ) {
		return 'EGP' === $currency ? 'ج.م' : $symbol;
	},
	10,
	2
);

/**
 * Three products per row, nine per page.
 */
add_filter( 'loop_shop_columns', function () { return 3; } );
add_filter( 'loop_shop_per_page', function () { return 9; } );

/**
 * Arabic store strings.
 *
 * WooCommerce ships Arabic translations, but a fresh install does not always
 * have the plugin language pack yet, so the buttons and the sale badge can fall
 * back to English. These filters keep the storefront Arabic either way.
 */
add_filter( 'woocommerce_product_add_to_cart_text', function () { return 'أضف إلى السلة'; }, 10 );
add_filter( 'woocommerce_product_single_add_to_cart_text', function () { return 'أضف إلى السلة'; }, 10 );
add_filter( 'woocommerce_sale_flash', function () { return '<span class="onsale">خصم</span>'; }, 10 );

/**
 * Custom store footer. Astra's own footer is hidden in style.css.
 */
add_action(
	'wp_footer',
	function () {
		$shop = function_exists( 'wc_get_page_permalink' ) ? wc_get_page_permalink( 'shop' ) : home_url( '/shop/' );
		$cart = function_exists( 'wc_get_cart_url' ) ? wc_get_cart_url() : home_url( '/cart/' );
		?>
		<footer class="pf-footer">
			<div class="pf-footer__grid">
				<div>
					<span class="pf-brand">دار عَبير</span>
					<p style="margin:0 0 10px">عطور شرقية وفرنسية تُركّب وتُعبّأ في القاهرة، وتوصل لكل محافظات مصر.</p>
					<p style="margin:0">القاهرة، مصر<br>info@dar-abeer.example</p>
				</div>
				<div>
					<h4>تسوّق</h4>
					<a href="<?php echo esc_url( $shop ); ?>">كل العطور</a>
					<a href="<?php echo esc_url( $shop ); ?>">عطور نسائية</a>
					<a href="<?php echo esc_url( $shop ); ?>">عطور رجالية</a>
					<a href="<?php echo esc_url( $shop ); ?>">مسك وعود</a>
				</div>
				<div>
					<h4>المساعدة</h4>
					<a href="<?php echo esc_url( $cart ); ?>">سلة المشتريات</a>
					<a href="<?php echo esc_url( home_url( '/contact/' ) ); ?>">تواصل معنا</a>
					<a href="<?php echo esc_url( home_url( '/about/' ) ); ?>">من نحن</a>
					<a href="<?php echo esc_url( $shop ); ?>">الشحن والاسترجاع</a>
				</div>
			</div>
			<div class="pf-footer__bottom">© <?php echo esc_html( gmdate( 'Y' ) ); ?> دار عَبير — متجر تجريبي لأغراض العرض. جميع الحقوق محفوظة.</div>
		</footer>
		<?php
	},
	5
);
