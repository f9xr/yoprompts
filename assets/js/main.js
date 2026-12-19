/* ==========================================================================
   YoPrompts by F9XR Team

   Progressive enhancement only. Every feature below is additive: with
   JavaScript disabled the pages still render, still link, and the prompt
   text is still readable and selectable.

   Modules
     01  Utilities
     02  Copy to clipboard
     03  Sticky header state
     04  Mobile navigation drawer
     05  Scroll reveals
     06  Stories carousel
     07  Archive filtering (search + pill groups)
     08  Analytics consent
     09  Nav dropdown panels
     10  Footer reveal
     11  WebMCP tools (agent exposure, opt-in)
    ========================================================================== */

(function () {
  'use strict';

  /* Analytics identity. Kept here rather than in head.html so that gtag.js is
     never requested until consent has actually been granted. */
  var GA_ID = 'G-SYTFR8FYXC';
  var CONSENT_KEY = 'yoprompts_consent';

  var reduceMotion = window.matchMedia
    ? window.matchMedia('(prefers-reduced-motion: reduce)').matches
    : false;


  /* 01  Utilities ======================================================== */

  function each(list, fn) {
    Array.prototype.forEach.call(list || [], fn);
  }

  function on(target, type, handler, options) {
    if (target) {
      target.addEventListener(type, handler, options);
    }
  }

  /* Resolves a copy target. "body" points at the visible prompt container on
     a prompt detail page; anything else names a hidden prompt-source
     script embedded in a card. */
  function readPrompt(key) {
    if (key === 'body') {
      var shell = document.getElementById('prompt-body');
      return shell ? shell.textContent : '';
    }

    var nodes = document.querySelectorAll(
      'script[type="application/x-prompt"][data-key="' + key + '"]'
    );
    return nodes.length ? nodes[0].textContent : '';
  }

  /* Listing cards no longer embed their prompt body, which had /prompts/
     carrying every prompt twice. The first copy of a card prompt reads the
     build-time search index instead, once per page view. */
  var copyIndex = null;

  function loadCopyIndex() {
    if (copyIndex) {
      return copyIndex;
    }

    var meta = document.querySelector('meta[name="yop-search-index"]');
    var url = meta ? meta.getAttribute('content') : '/search.json';

    copyIndex = fetch(url, { headers: { Accept: 'application/json' } })
      .then(function (response) {
        return response.ok ? response.json() : [];
      })
      .then(function (list) {
        var map = {};

        each(list, function (item) {
          if (item && item.type === 'Prompt' && item.url) {
            var match = /\/prompts\/([^/]+)\/?$/.exec(item.url);
            if (match) {
              map[match[1]] = item.body || '';
            }
          }
        });

        return map;
      })
      .catch(function () {
        return {};
      });

    return copyIndex;
  }

  function readPromptText(key) {
    var inline = readPrompt(key);

    if (inline) {
      return Promise.resolve(inline);
    }

    if (key.indexOf('src-') !== 0) {
      return Promise.resolve('');
    }

    return loadCopyIndex().then(function (map) {
      return map[key.slice(4)] || '';
    });
  }

  function normalise(text) {
    return String(text || '').replace(/\r\n/g, '\n').replace(/[ \t]+$/gm, '').trim();
  }


  /* 02  Copy to clipboard ================================================ */

  /* Clipboard behaviour lives in clipboard.js, which every page loads first,
     so copy, flash and download have one implementation rather than one per
     script. */
  function clipboard() {
    return window.YOPClipboard || {};
  }

  function initCopy() {
    on(document, 'click', function (event) {
      var button = event.target.closest ? event.target.closest('[data-copy]') : null;
      if (!button) {
        return;
      }

      event.preventDefault();

      var key = button.getAttribute('data-copy');

      readPromptText(key).then(function (raw) {
        var text = normalise(raw);

        if (!text) {
          return;
        }

        return clipboard().copy(text).then(
          function () {
            clipboard().flash(button);
          },
          function () {
            // Clipboard blocked (insecure context, denied permission). Select
            // the source instead so the user can copy it by hand.
            selectFallback(key);
          }
        );
      });
    });
  }

  function selectFallback(key) {
    if (key !== 'body') {
      return;
    }

    var shell = document.getElementById('prompt-body');
    if (!shell || !clipboard().select) {
      return;
    }

    clipboard().select(shell);
  }


  /* 03  Sticky header state ============================================== */

  function initHeader() {
    var header = document.querySelector('[data-header]');
    if (!header) {
      return;
    }

    var ticking = false;
    var lastY = window.scrollY;
    var DELTA = 2;

    /* A panel that is open is a reason to keep the header on screen, even if
       the page is scrolling underneath it. */
    function blocked() {
      var drawer = document.querySelector('[data-drawer]');
      if (drawer && !drawer.hidden) {
        return true;
      }

      var openMenu = document.querySelector('[data-nav-menu].is-open');
      return !!openMenu;
    }

    function update() {
      var y = window.scrollY;

      header.classList.toggle('is-scrolled', y > 8);

      if (y <= 80 || blocked() || header.contains(document.activeElement)) {
        header.classList.remove('is-hidden');
      } else if (y > lastY + DELTA) {
        header.classList.add('is-hidden');
      } else if (y < lastY - DELTA) {
        header.classList.remove('is-hidden');
      }

      lastY = y;
      ticking = false;
    }

    on(
      window,
      'scroll',
      function () {
        if (ticking) {
          return;
        }
        ticking = true;
        window.requestAnimationFrame(update);
      },
      { passive: true }
    );

    on(header, 'focusin', function () {
      header.classList.remove('is-hidden');
    });

    update();
  }


  /* 04  Mobile navigation drawer ========================================= */

  function initDrawer() {
    var toggle = document.querySelector('[data-drawer-toggle]');
    var drawer = document.querySelector('[data-drawer]');
    if (!toggle || !drawer) {
      return;
    }

    var FOCUSABLE =
      'a[href], button:not([disabled]), input, select, textarea, [tabindex]:not([tabindex="-1"])';

    function focusables() {
      return Array.prototype.filter.call(
        drawer.querySelectorAll(FOCUSABLE),
        function (node) {
          /* offsetParent is null for display:none subtrees, which is how the
             closed drawer reports its own contents as unfocusable. */
          return node.offsetParent !== null;
        }
      );
    }

    /* While the panel is open, everything the overlay covers goes inert, so
       neither Tab, nor a pointer, nor a screen reader reaches the page behind
       it. The bar stays live: it holds the button that closes the panel.
       Nodes are remembered rather than re-queried on close, so nothing that
       was already inert for its own reasons gets switched back on. */
    var inerted = [];

    function setPageInert(open) {
      if (!open) {
        each(inerted, function (node) {
          node.inert = false;
        });
        inerted = [];
        return;
      }

      each(document.body.children, function (node) {
        /* The drawer itself, and the bar that holds the button closing it,
           stay live. Everything else in the page body is under the panel. */
        if (node === drawer || node.hasAttribute('data-header')) {
          return;
        }
        node.inert = true;
        inerted.push(node);
      });
    }

    function setOpen(open) {
      toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
      drawer.hidden = !open;
      setPageInert(open);

      if (open) {
        /* The panel is an overlay under the bar, so it has to match the bar's
           current height (resting, scrolled or mobile) instead of guessing.
           The bar can also be translated away when the drawer is opened from
           partway down a page, and the toggle lives in it. */
        var bar = document.querySelector('[data-header]');
        if (bar) {
          bar.classList.remove('is-hidden');
          drawer.style.top = Math.round(bar.getBoundingClientRect().height) + 'px';
        }

        drawer.scrollTop = 0;

        var items = focusables();
        if (items.length) {
          /* preventScroll keeps the page where it was; the panel is already
             on screen. */
          items[0].focus({ preventScroll: true });
        }
      }
    }

    on(toggle, 'click', function () {
      setOpen(toggle.getAttribute('aria-expanded') !== 'true');
    });

    on(document, 'keydown', function (event) {
      if (toggle.getAttribute('aria-expanded') !== 'true') {
        return;
      }

      if (event.key === 'Escape') {
        setOpen(false);
        /* The bar is sticky, so its in-flow position is the top of the page.
           Without preventScroll, focusing it drags a scrolled reader upward
           just for closing the menu. */
        toggle.focus({ preventScroll: true });
        return;
      }

      /* Trap Tab inside the drawer while it is open, otherwise focus walks
         out to the page behind it and the open panel becomes a keyboard trap
         of its own. */
      if (event.key !== 'Tab') {
        return;
      }

      var items = focusables();
      if (!items.length) {
        return;
      }

      var first = items[0];
      var last = items[items.length - 1];

      if (event.shiftKey && document.activeElement === first) {
        last.focus();
        event.preventDefault();
      } else if (!event.shiftKey && document.activeElement === last) {
        first.focus();
        event.preventDefault();
      }
    });

    each(drawer.querySelectorAll('a'), function (link) {
      on(link, 'click', function () {
        setOpen(false);
      });
    });

    /* The bar stays live behind the open menu and its search button opens a
       modal dialog, which would be inert on top of the page the menu has
       covered. The menu steps aside so the dialog lands on a live page. */
    each(document.querySelectorAll('[data-search-open]'), function (button) {
      on(button, 'click', function () {
        setOpen(false);
      });
    });

    /* The bar's inline links come back at 1100px (main.css hides its whole
       <nav> below that width), so an open drawer has to close with them:
       left open, the page would carry two "Primary" landmarks and present
       the same navigation twice. */
    var wide = window.matchMedia('(min-width: 1100px)');

    on(wide, 'change', function (event) {
      if (!event.matches || toggle.getAttribute('aria-expanded') !== 'true') {
        return;
      }

      /* Read before closing: hiding the drawer drops focus to <body> on its
         own, which would make the reader's place look untouched afterwards. */
      var hadFocus = drawer.contains(document.activeElement);

      setOpen(false);

      if (!hadFocus) {
        return;
      }

      /* The toggle is display:none now that the bar's links are back, so
         focus follows the navigation to the first link that replaced it. */
      var first = document.querySelector('.nav-bar__links a') || toggle;
      first.focus({ preventScroll: true });
    });

    setOpen(false);
  }


  /* 05  Scroll reveals =================================================== */

  function initReveals() {
    var targets = document.querySelectorAll('.reveal');
    if (!targets.length) {
      return;
    }

    if (reduceMotion || !('IntersectionObserver' in window)) {
      each(targets, function (node) {
        node.classList.add('is-visible');
      });
      return;
    }

    var observer = new IntersectionObserver(
      function (entries) {
        entries.forEach(function (entry) {
          if (entry.isIntersecting) {
            entry.target.classList.add('is-visible');
            observer.unobserve(entry.target);
          }
        });
      },
      { rootMargin: '0px 0px -8% 0px', threshold: 0.08 }
    );

    /* Only now does the stylesheet hide anything. Adding the class last means a
       browser that never got here still renders every card fully visible. */
    each(targets, function (node) {
      observer.observe(node);
    });

    document.documentElement.classList.add('reveal-ready');
  }


  /* 06  Stories carousel ================================================= */

  function initCarousels() {
    each(document.querySelectorAll('[data-carousel]'), function (region) {
      var track = region.querySelector('[data-carousel-track]');
      if (!track) {
        return;
      }

      var step = function () {
        var card = track.firstElementChild;
        if (!card) {
          return track.clientWidth * 0.8;
        }
        var gap = parseFloat(window.getComputedStyle(track).columnGap) || 0;
        return card.offsetWidth + gap;
      };

      var sync = function () {
        var prev = region.querySelector('[data-carousel-prev]');
        var next = region.querySelector('[data-carousel-next]');
        var max = track.scrollWidth - track.clientWidth - 2;

        if (prev) {
          prev.disabled = track.scrollLeft <= 2;
        }
        if (next) {
          next.disabled = track.scrollLeft >= max;
        }
      };

      on(region.querySelector('[data-carousel-prev]'), 'click', function () {
        track.scrollLeft -= step();
      });

      on(region.querySelector('[data-carousel-next]'), 'click', function () {
        track.scrollLeft += step();
      });

      /* The track is a scrollable region, so it has to be reachable and
         operable from the keyboard. Native scrolling only responds to arrow
         keys when the element itself takes focus, which is why the markup
         gives it tabindex="0". */
      on(track, 'keydown', function (event) {
        var distance = step();

        switch (event.key) {
          case 'ArrowLeft':
            track.scrollLeft -= distance;
            break;
          case 'ArrowRight':
            track.scrollLeft += distance;
            break;
          case 'Home':
            track.scrollLeft = 0;
            break;
          case 'End':
            track.scrollLeft = track.scrollWidth;
            break;
          default:
            return;
        }

        event.preventDefault();
        sync();
      });

      on(track, 'scroll', function () {
        window.requestAnimationFrame(sync);
      }, { passive: true });

      on(window, 'resize', sync);
      sync();
    });
  }


  /* 07  Archive filtering ================================================= */

  function initFilters() {
    each(document.querySelectorAll('[data-archive]'), function (archive) {
      var items = archive.querySelectorAll('[data-filter-item]');
      var search = archive.querySelector('[data-filter-search]');
      var clear = archive.querySelector('[data-filter-clear]');
      var counter = archive.querySelector('[data-filter-count]');
      var empty = archive.querySelector('[data-filter-empty]');
      var groups = archive.querySelectorAll('[data-filter-group]');
      var total = items.length;

      if (!items.length) {
        return;
      }

      var state = { search: '', category: 'all', tool: 'all', difficulty: 'all' };
      var unit = archive.getAttribute('data-filter-unit') || 'prompts';

      var haystack = function (item) {
        var cached = item.getAttribute('data-haystack');
        if (cached === null) {
          cached = [
            item.getAttribute('data-title') || '',
            item.getAttribute('data-search') || '',
            item.getAttribute('data-category') || '',
            item.getAttribute('data-tools') || '',
            item.getAttribute('data-difficulty') || ''
          ]
            .join(' ')
            .toLowerCase();
          item.setAttribute('data-haystack', cached);
        }
        return cached;
      };

      var matches = function (item) {
        var terms = state.search.split(' ').filter(Boolean);

        for (var i = 0; i < terms.length; i += 1) {
          if (haystack(item).indexOf(terms[i]) === -1) {
            return false;
          }
        }

      if (
        state.category !== 'all' &&
        (item.getAttribute('data-category') || '').split(' ').indexOf(state.category) === -1
      ) {
        return false;
      }

        if (state.difficulty !== 'all' &&
          item.getAttribute('data-difficulty') !== state.difficulty) {
          return false;
        }

        if (state.tool !== 'all') {
          var tools = (item.getAttribute('data-tools') || '').split(' ');
          if (tools.indexOf(state.tool) === -1) {
            return false;
          }
        }

        return true;
      };

      /* Selects one pill in a filter group, moving the pressed state with it
         and recording the value in `state`. Returns false when the group has
         no such pill, which is how an unknown query value is ignored: the
         groups only render pills that would return at least one prompt. */
      var select = function (group, value) {
        if (value === null || value === undefined || value === '') {
          return false;
        }

        var pills = group.querySelectorAll('[data-filter-value]');
        var target = null;

        each(pills, function (pill) {
          if (pill.getAttribute('data-filter-value') === value) {
            target = pill;
          }
        });

        if (!target) {
          return false;
        }

        state[group.getAttribute('data-filter-group')] = value;

        each(pills, function (pill) {
          pill.setAttribute('aria-pressed', pill === target ? 'true' : 'false');
        });

        return true;
      };

      /* Clears every axis back to its default, so a query string applied on
         top of it - from a link, a reload or the back button - starts from a
         known state instead of the leftovers of the previous one. */
      var resetState = function () {
        state.search = '';

        if (search) {
          search.value = '';
        }

        each(groups, function (group) {
          select(group, 'all');
        });
      };

      /* Picks up ?q= so the WebSite SearchAction in the page's structured data
         describes something the page actually does, plus the ?category=,
         ?tool= and ?difficulty= values that prompt cards and the categories
         page link with. Without this, every tag link landed on the whole
         library because only ?q= was read. */
      var fromQuery = function () {
        if (!window.URLSearchParams) {
          return;
        }

        resetState();

        var params = new URLSearchParams(window.location.search);
        var q = params.get('q');

        if (q) {
          if (search) {
            search.value = q;
          }
          state.search = q.trim().toLowerCase();
        }

        each(groups, function (group) {
          select(group, params.get(group.getAttribute('data-filter-group')));
        });
      };

      /* Mirrors the current filter state into the query string, so a filtered
         view can be bookmarked, shared or reloaded. replaceState, not
         pushState: typing in the search field would otherwise bury the back
         button in one history entry per keystroke. The write is debounced for
         the same reason and skipped where history is restricted. */
      var syncUrl = (function () {
        var timer = null;

        return function () {
          if (!window.URLSearchParams || !window.history || !window.history.replaceState) {
            return;
          }

          window.clearTimeout(timer);
          timer = window.setTimeout(function () {
            var params = new URLSearchParams();
            var term = search ? search.value.trim() : state.search;

            if (term) {
              params.set('q', term);
            }

            each(groups, function (group) {
              var name = group.getAttribute('data-filter-group');
              var value = state[name];

              if (value && value !== 'all') {
                params.set(name, value);
              }
            });

            var query = params.toString();
            var url =
              window.location.pathname +
              (query ? '?' + query : '') +
              window.location.hash;

            try {
              window.history.replaceState(null, '', url);
            } catch (error) {
              /* Restricted history (sandboxed frame, file://): the filters
                 still work, the URL just stays put. */
            }
          }, 180);
        };
      })();

      var apply = function () {
        var shown = 0;

        each(items, function (item) {
          var visible = matches(item);
          item.classList.toggle('is-filtered-out', !visible);
          if (visible) {
            shown += 1;
          }
        });

        if (counter) {
          counter.textContent =
            shown === total
              ? total + ' ' + unit
              : shown + ' of ' + total + ' ' + unit;
        }

        if (empty) {
          empty.classList.toggle('is-visible', shown === 0);
        }

        if (clear) {
          clear.classList.toggle('is-visible', state.search.length > 0);
        }

        syncUrl();
      };

      on(search, 'input', function () {
        state.search = search.value.trim().toLowerCase();
        apply();
      });

      on(clear, 'click', function () {
        search.value = '';
        state.search = '';
        apply();
        search.focus();
      });

      each(groups, function (group) {
        on(group, 'click', function (event) {
          var pill = event.target.closest('[data-filter-value]');
          if (!pill || !group.contains(pill)) {
            return;
          }

          select(group, pill.getAttribute('data-filter-value'));

          apply();
        });
      });

      /* Back and forward re-read the query string, so returning to a filtered
         view restores what the URL says rather than the state the page
         happened to be left in. */
      on(window, 'popstate', function () {
        fromQuery();
        apply();
      });

      fromQuery();
      apply();
    });
  }


  /* 08  Analytics consent ================================================= */

  /* Nothing here runs unless the visitor answers the banner, and the banner
     itself is hidden in the markup. The defaults in head.html already deny
     every storage type, so if this module never executes, analytics is off and
     no Google script is ever requested. */

  function readConsent() {
    try {
      var value = window.localStorage.getItem(CONSENT_KEY);
      return value === 'granted' || value === 'denied' ? value : null;
    } catch (error) {
      /* Private mode or blocked storage. Treat as undecided, which means the
         banner still appears but nothing is persisted. */
      return null;
    }
  }

  function writeConsent(choice) {
    try {
      window.localStorage.setItem(CONSENT_KEY, choice);
    } catch (error) {
      /* Choice applies for this page view only. */
    }
  }

  function loadGA() {
    if (document.getElementById('yoprompts-ga')) {
      return;
    }

    window.gtag('consent', 'update', {
      analytics_storage: 'granted',
      functionality_storage: 'granted',
      personalization_storage: 'granted',
      security_storage: 'granted'
    });

    var script = document.createElement('script');
    script.id = 'yoprompts-ga';
    script.async = true;
    script.src = 'https://www.googletagmanager.com/gtag/js?id=' + GA_ID;
    document.head.appendChild(script);

    window.gtag('js', new Date());
    window.gtag('config', GA_ID);
  }

  function doNotTrack() {
    var dnt =
      navigator.doNotTrack ||
      window.doNotTrack ||
      navigator.msDoNotTrack ||
      null;
    return dnt === '1' || dnt === 'yes';
  }

  function initConsent() {
    if (typeof window.gtag !== 'function') {
      return;
    }

    var banner = document.querySelector('[data-consent-banner]');
    var status = document.querySelector('[data-consent-status]');
    var stored = readConsent();
    var dnt = doNotTrack();

    if (stored === 'granted' && !dnt) {
      loadGA();
    }

    var describe = function () {
      if (!status) {
        return;
      }
      if (dnt) {
        status.textContent =
          'Do Not Track is on in this browser, so analytics stay off even if a choice was saved earlier.';
      } else if (stored === 'granted') {
        status.textContent =
          'Analytics are currently allowed on this device. Google Analytics loads when you visit.';
      } else if (stored === 'denied') {
        status.textContent =
          'Analytics are currently declined on this device. No analytics script is requested.';
      } else {
        status.textContent =
          'No choice saved yet, so no analytics code is running.';
      }
    };

    var apply = function (choice) {
      stored = choice;
      writeConsent(choice);

      if (choice === 'granted' && !dnt) {
        loadGA();
      } else if (choice !== 'granted') {
        /* Nothing to unload: gtag.js is only ever injected after consent, so
           declining means it was never requested in the first place. */
      }

      if (banner) {
        banner.hidden = true;
      }

      describe();
    };

    each(document.querySelectorAll('[data-consent-accept]'), function (button) {
      on(button, 'click', function () {
        apply('granted');
      });
    });

    each(document.querySelectorAll('[data-consent-reject]'), function (button) {
      on(button, 'click', function () {
        apply('denied');
      });
    });

    describe();

    /* Ask only when there is no saved decision, and not at all when the browser
       is already signalling Do Not Track. */
    if (banner && !stored && !doNotTrack()) {
      banner.hidden = false;

      /* Non-modal, so focus is moved to the region rather than trapped. The
         banner itself takes focus, not Accept: landing a keyboard visitor
         straight on the affirmative action would bias the choice. */
      banner.focus();
    }
  }


  /* 09  Nav dropdown panels ============================================== */

  /* The panel itself is CSS driven: `.nav-item:hover` and
     `:focus-within` both open it, so the menu works with JavaScript off and
     with a keyboard before this module ever runs. What it cannot do without
     help is close on Escape or keep `aria-expanded` honest, which is all this
     adds. */
  function initNavMenus() {
    var menus = document.querySelectorAll('[data-nav-menu]');
    if (!menus.length) {
      return;
    }

    var close = function (item) {
      item.classList.remove('is-open');
      var toggle = item.querySelector('[data-nav-menu-toggle]');
      if (toggle) {
        toggle.setAttribute('aria-expanded', 'false');
      }
    };

    var open = function (item) {
      each(menus, close);
      item.classList.add('is-open');
      var toggle = item.querySelector('[data-nav-menu-toggle]');
      if (toggle) {
        toggle.setAttribute('aria-expanded', 'true');
      }
    };

    each(menus, function (item) {
      var toggle = item.querySelector('[data-nav-menu-toggle]');

      on(toggle, 'click', function (event) {
        event.preventDefault();
        if (item.classList.contains('is-open')) {
          close(item);
        } else {
          open(item);
        }
      });

      on(item, 'focusin', function () {
        if (!item.matches(':hover')) {
          open(item);
        }
      });

      on(item, 'mouseleave', function () {
        if (!item.contains(document.activeElement)) {
          close(item);
        }
      });

      on(item, 'focusout', function () {
        window.setTimeout(function () {
          if (!item.contains(document.activeElement)) {
            close(item);
          }
        }, 0);
      });
    });

    on(document, 'keydown', function (event) {
      if (event.key !== 'Escape') {
        return;
      }
      each(menus, function (item) {
        if (item.classList.contains('is-open')) {
          var toggle = item.querySelector('[data-nav-menu-toggle]');
          close(item);
          if (toggle) {
            toggle.focus();
          }
        }
      });
    });

    on(document, 'click', function (event) {
      each(menus, function (item) {
        if (!item.contains(event.target)) {
          close(item);
        }
      });
    });
  }


  /* 10  Footer reveal ==================================================== */

  /* The footer is pinned behind the page and the content slides up off it at
     the end of the scroll. Purely decorative, so it is opt-in: main.js
     measures the footer, publishes the height as a custom property, and only
     then adds the class that switches the footer to fixed. If the footer is
     taller than the viewport the effect would hide part of it for good, so
     it is skipped entirely in that case, as it is under reduced motion. */
  function initFooterReveal() {
    var foot = document.querySelector('[data-footer-reveal]');
    var main = document.getElementById('main');
    var root = document.documentElement;

    if (!foot || !main || reduceMotion) {
      return;
    }

    var enabled = false;

    function measure() {
      var height = foot.offsetHeight;
      var fits = height > 0 && height < window.innerHeight * 0.92;

      root.style.setProperty('--footer-h', fits ? height + 'px' : '0px');

      if (fits !== enabled) {
        enabled = fits;
        root.classList.toggle('footer-reveal-ready', fits);
      }
    }

    measure();
    on(window, 'resize', measure);
    if ('ResizeObserver' in window) {
      new ResizeObserver(measure).observe(foot);
    }
  }


  /* 11  WebMCP tools ===================================================== */

  /* WebMCP (https://webmachinelearning.github.io/webmcp/) lets a page expose
     its actions to a browser-integrated agent. It is entirely opt-in and
     feature-detected: if the browser has no `document.modelContext`, this
     module returns immediately and nothing changes for ordinary visitors.
     Every tool is read-only, so exposing them cannot mutate the site. */
  function initWebMCP() {
    var mc = document.modelContext;
    if (!mc || typeof mc.registerTool !== 'function') {
      return;
    }

    var options = null;
    if (typeof window.AbortController === 'function') {
      options = { signal: new AbortController().signal };
    }

    var register = function (tool) {
      try {
        mc.registerTool(tool, options);
      } catch (error) {
        /* A malformed or unsupported tool must never break the page. */
      }
    };

    /* Reads a card's data attributes into a plain record. Built from the DOM
       rather than from a JSON blob so it works on the homepage archive and on
       /prompts/ without any shared fetch. */
    var cardRecord = function (item) {
      var link = item.querySelector('a[href]');
      return {
        title: item.getAttribute('data-title') || '',
        url: link ? link.href : '',
        category: item.getAttribute('data-category') || '',
        tools: item.getAttribute('data-tools') || '',
        difficulty: item.getAttribute('data-difficulty') || '',
        search: (item.getAttribute('data-search') || '').toLowerCase()
      };
    };

    register({
      name: 'search_prompts',
      description:
        'Search the YoPrompts library and return matching prompts with their titles and URLs.',
      inputSchema: {
        type: 'object',
        properties: {
          query: { type: 'string', description: 'Words to match against the prompt library.' }
        },
        required: ['query']
      },
      execute: function (input) {
        var query = input && input.query ? String(input.query).toLowerCase().trim() : '';
        var items = document.querySelectorAll('[data-filter-item]');
        var results = [];

        each(items, function (item) {
          var record = cardRecord(item);
          var haystack = (record.title + ' ' + record.search + ' ' + record.category + ' ' + record.tools).toLowerCase();
          if (!query || haystack.indexOf(query) !== -1) {
            results.push(record);
          }
        });

        return Promise.resolve({
          query: query,
          count: results.length,
          results: results.slice(0, 25)
        });
      }
    });

    register({
      name: 'get_prompt',
      description:
        'Return a single prompt by its slug, including its URL and the full copy-ready prompt text when it is present on the current page.',
      inputSchema: {
        type: 'object',
        properties: {
          slug: { type: 'string', description: 'The prompt slug, e.g. "resume-roast".' }
        },
        required: ['slug']
      },
      execute: function (input) {
        var slug = input && input.slug ? String(input.slug).trim() : '';
        if (!slug) {
          return Promise.resolve({ error: 'A slug is required.' });
        }

        var anchor = document.querySelector('[data-filter-item] a[href*="/' + slug + '/"]');
        var text = readPrompt('src-' + slug);
        var url = anchor ? anchor.href : '/prompts/' + slug + '/';

        return Promise.resolve({ slug: slug, url: url, prompt: text || null, found: !!anchor });
      }
    });

    register({
      name: 'list_prompt_categories',
      description: 'List the prompt categories currently available on the site.',
      inputSchema: { type: 'object', properties: {} },
      execute: function () {
        var pills = document.querySelectorAll('[data-filter-group="category"] [data-filter-value]');
        var categories = [];

        each(pills, function (pill) {
          var value = pill.getAttribute('data-filter-value');
          if (value && value !== 'all') {
            categories.push({ slug: value, label: (pill.textContent || '').trim() });
          }
        });

        return Promise.resolve({
          categories: categories,
          categories_url: '/categories/'
        });
      }
    });
  }


  /* Boot ================================================================== */

  function boot() {
    initCopy();
    initHeader();
    initDrawer();
    initReveals();
    initCarousels();
    initFilters();
    initConsent();
    initNavMenus();
    initFooterReveal();
    initWebMCP();
  }

  if (document.readyState === 'loading') {
    on(document, 'DOMContentLoaded', boot);
  } else {
    boot();
  }
})();