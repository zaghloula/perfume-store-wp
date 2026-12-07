/**
 * Dar Abeer - static storefront helpers.
 *
 * Two small jobs on top of the theme's own motion script: the mobile menu
 * toggle, and a plain notice when someone presses add-to-cart on a product
 * page, because a static copy has no cart behind it.
 */
(function () {
	'use strict';

	function ready(fn) {
		if (document.readyState !== 'loading') {
			fn();
			return;
		}
		document.addEventListener('DOMContentLoaded', fn);
	}

	ready(function () {
		var header = document.querySelector('.site-header');
		var toggle = document.querySelector('.pf-menu-toggle');
		if (header && toggle) {
			toggle.addEventListener('click', function () {
				var open = header.classList.toggle('pf-nav-open');
				toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
			});
		}

		var toast = document.getElementById('pf-toast');
		var timer = null;

		function say(message) {
			if (!toast) {
				return;
			}
			toast.textContent = message;
			toast.classList.add('is-on');
			window.clearTimeout(timer);
			timer = window.setTimeout(function () {
				toast.classList.remove('is-on');
			}, 4500);
		}

		document.addEventListener('click', function (event) {
			var target = event.target.closest ? event.target.closest('[data-pf-demo]') : null;
			if (!target) {
				return;
			}
			event.preventDefault();
			say('دي نسخة عرض ثابتة من المتجر. السلة وإتمام الطلب شغالين في نسخة ووردبريس.');
		});
	});
})();
