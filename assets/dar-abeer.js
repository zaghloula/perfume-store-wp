/**
 * Dar Abeer - storefront motion.
 *
 * Three jobs, all small and dependency-free:
 *   1. wrap product images so the hover zoom is clipped by the card radius,
 *   2. toggle the sticky header's scrolled state,
 *   3. stagger sections in on scroll with IntersectionObserver.
 *
 * If anything fails, or the visitor asks for reduced motion, the html
 * class is dropped and the storefront is the plain static design.
 */
(function () {
	'use strict';

	var doc = document.documentElement;
	window.__pfMotion = true;

	var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
	var canObserve = 'IntersectionObserver' in window;

	function onReady(fn) {
		if (document.readyState !== 'loading') {
			fn();
			return;
		}
		document.addEventListener('DOMContentLoaded', fn);
	}

	/* 1. product images: <a><span class="pf-thumb"><img></span> ... */
	function wrapProductImages() {
		var items = document.querySelectorAll('.woocommerce ul.products li.product');
		for (var i = 0; i < items.length; i++) {
			var img = items[i].querySelector('a img');
			if (!img || !img.parentNode || img.parentNode.classList.contains('pf-thumb')) {
				continue;
			}
			var box = document.createElement('span');
			box.className = 'pf-thumb';
			img.parentNode.insertBefore(box, img);
			box.appendChild(img);
		}
	}

	/* 2. header: add a shadow and a blur once the page has moved */
	function headerScroll() {
		var header = document.querySelector('.site-header');
		if (!header) {
			return;
		}
		var ticking = false;
		function apply() {
			var y = window.pageYOffset || doc.scrollTop || 0;
			if (y > 12) {
				header.classList.add('pf-scrolled');
			} else {
				header.classList.remove('pf-scrolled');
			}
			ticking = false;
		}
		window.addEventListener('scroll', function () {
			if (!ticking) {
				ticking = true;
				window.requestAnimationFrame(apply);
			}
		}, { passive: true });
		apply();
	}

	/* 3. reveal blocks as they come into view */
	function gridColumns(selector) {
		var grid = document.querySelector(selector);
		if (!grid) {
			return 1;
		}
		var cols = window.getComputedStyle(grid).gridTemplateColumns;
		if (!cols || cols === 'none') {
			return 1;
		}
		return Math.max(1, cols.trim().split(/\s+/).length);
	}

	function reveal() {
		var productCols = gridColumns('.woocommerce ul.products');
		var rules = [
			{ sel: '.pf-hero__text > *', step: 90 },
			{ sel: '.pf-hero__media', step: 0 },
			{ sel: '.pf-strip__item', step: 80 },
			{ sel: '.pf-head', step: 0 },
			{ sel: '.woocommerce ul.products li.product', step: 90, cols: productCols },
			{ sel: '.pf-cat', step: 90, cols: 3 },
			{ sel: '.pf-story > *', step: 110 },
			{ sel: '.pf-quote', step: 90, cols: 3 },
			{ sel: '.pf-cta > *', step: 90 },
			{ sel: '.pf-more', step: 0 }
		];

		var targets = [];
		rules.forEach(function (rule) {
			var nodes = document.querySelectorAll(rule.sel);
			for (var i = 0; i < nodes.length; i++) {
				var el = nodes[i];
				if (el.classList.contains('pf-reveal')) {
					continue;
				}
				el.classList.add('pf-reveal');
				if (rule.step) {
					var slot = rule.cols ? (i % rule.cols) : i;
					el.style.setProperty('--pf-d', (slot * rule.step) + 'ms');
				}
				targets.push(el);
			}
		});

		if (!targets.length) {
			return;
		}

		var io = new IntersectionObserver(function (entries) {
			for (var i = 0; i < entries.length; i++) {
				if (entries[i].isIntersecting) {
					show(entries[i].target);
				}
			}
		}, { threshold: 0.12, rootMargin: '0px 0px -6% 0px' });

		function show(el) {
			el.classList.add('is-in');
			io.unobserve(el);
		}

		var pending = targets.slice();
		var ticking = false;

		// A jump (an in-page link, a restored scroll position) can move past a
		// block before the observer ever sees it, which would leave that section
		// invisible. This catches anything already at or above the fold.
		function sweep() {
			ticking = false;
			var h = window.innerHeight || doc.clientHeight;
			pending = pending.filter(function (el) {
				if (el.getBoundingClientRect().top < h * 0.92) {
					show(el);
					return false;
				}
				return true;
			});
			if (!pending.length) {
				window.removeEventListener('scroll', onScroll);
			}
		}

		function onScroll() {
			if (!ticking) {
				ticking = true;
				window.requestAnimationFrame(sweep);
			}
		}

		targets.forEach(function (el) { io.observe(el); });
		window.addEventListener('scroll', onScroll, { passive: true });
		window.setTimeout(sweep, 150);
	}

	onReady(function () {
		try {
			wrapProductImages();
			headerScroll();
			if (reduce || !canObserve) {
				doc.classList.remove('pf-motion');
				return;
			}
			reveal();
		} catch (e) {
			doc.classList.remove('pf-motion');
		}
	});
})();
