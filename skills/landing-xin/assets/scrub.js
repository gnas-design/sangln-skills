/*!
 * scrub.js - phát video theo thanh cuộn, không cần thư viện. MIT.
 *
 * Scrub.mount('#phim', {
 *   src: 'v/film.mp4',          // bắt buộc. Nén với -g 4..8 để tua mượt
 *   srcMobile: 'v/film-m.mp4',  // tuỳ chọn, dùng khi màn hình < 768 px
 *   poster: 'img/poster.jpg',   // khung đầu, hiện ngay khi trang mở
 *   posterMobile: 'img/poster-m.jpg',
 *   length: 500,                // độ dài cuộn (vh)
 *   ease: 0.18,                 // 0.05 = rất mềm, 1 = bám sát thanh cuộn
 *   skipTo: '#noi-dung',        // có thì hiện nút "Bỏ qua"
 *   skipLabel: 'Bỏ qua',
 *   captions: [{ from: 0.1, to: 0.3, html: '<h2>..</h2>', pos: 'bottom-left' }],
 *   segments: [                 // tuỳ chọn: đoạn nào cuộn lâu hơn
 *     { scroll: [0, 0.3], film: [0, 0.5] },   // 30% thanh cuộn đầu = nửa đầu phim
 *     { scroll: [0.3, 1], film: [0.5, 1] }
 *   ],
 *   onProgress: (p) => {}       // p từ 0 tới 1
 * });
 *
 * Tự lo: tải video dạng blob (không cần server hỗ trợ tua), poster tới khi video
 * sẵn sàng, prefers-reduced-motion và Save-Data (chỉ hiện poster), iOS (muted
 * playsinline), chỉ chạy khi khối đang trong màn hình.
 */
(function (global) {
  'use strict';

  var CSS = '' +
    '.scrub{position:relative}' +
    '.scrub__stage{position:sticky;top:0;height:100vh;height:100svh;overflow:hidden;background:var(--scrub-bg,#000)}' +
    '.scrub__stage video,.scrub__stage .scrub__poster{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}' +
    '.scrub__poster{transition:opacity .4s ease}' +
    '.scrub--ready .scrub__poster{opacity:0}' +
    '.scrub__cap{position:absolute;max-width:min(560px,calc(100% - 32px));color:var(--scrub-ink,#fff);opacity:0;transform:translateY(16px);transition:opacity .35s ease,transform .35s ease;pointer-events:none;text-shadow:0 1px 24px rgba(0,0,0,.35)}' +
    '.scrub__cap.is-on{opacity:1;transform:none}' +
    '.scrub__cap--bottom-left{left:clamp(16px,6vw,96px);bottom:clamp(32px,10vh,120px)}' +
    '.scrub__cap--top-left{left:clamp(16px,6vw,96px);top:clamp(32px,12vh,140px)}' +
    '.scrub__cap--center{left:50%;top:50%;transform:translate(-50%,calc(-50% + 16px));text-align:center}' +
    '.scrub__cap--center.is-on{transform:translate(-50%,-50%)}' +
    '.scrub__skip{position:absolute;right:16px;bottom:16px;font:inherit;font-size:14px;padding:10px 16px;min-height:44px;border-radius:999px;border:1px solid rgba(255,255,255,.5);background:rgba(0,0,0,.35);color:#fff;cursor:pointer}' +
    '.scrub__skip:focus-visible{outline:2px solid #fff;outline-offset:2px}';

  function injectCSS() {
    if (document.getElementById('scrub-css')) return;
    var s = document.createElement('style');
    s.id = 'scrub-css';
    s.textContent = CSS;
    document.head.appendChild(s);
  }

  function clamp(x, a, b) { return x < a ? a : x > b ? b : x; }

  function mapSegments(p, segs) {
    if (!segs || !segs.length) return p;
    for (var i = 0; i < segs.length; i++) {
      var s = segs[i];
      if (p <= s.scroll[1] || i === segs.length - 1) {
        var span = s.scroll[1] - s.scroll[0] || 1;
        var k = clamp((p - s.scroll[0]) / span, 0, 1);
        return s.film[0] + k * (s.film[1] - s.film[0]);
      }
    }
    return p;
  }

  function mount(target, opt) {
    var root = typeof target === 'string' ? document.querySelector(target) : target;
    if (!root) throw new Error('scrub: không tìm thấy ' + target);
    opt = opt || {};
    injectCSS();

    var mobile = window.matchMedia('(max-width: 767px)').matches;
    var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    var saveData = !!(navigator.connection && navigator.connection.saveData);
    var still = reduce || saveData;

    root.classList.add('scrub');
    root.style.height = (still ? 100 : (opt.length || 500)) + 'vh';

    var stage = document.createElement('div');
    stage.className = 'scrub__stage';
    root.appendChild(stage);

    var posterSrc = (mobile && opt.posterMobile) || opt.poster;
    var poster = null;
    if (posterSrc) {
      poster = document.createElement('img');
      poster.className = 'scrub__poster';
      poster.src = posterSrc;
      poster.alt = '';
      poster.decoding = 'async';
      poster.fetchPriority = 'high';
      stage.appendChild(poster);
    }

    var caps = (opt.captions || []).map(function (c) {
      var el = document.createElement('div');
      el.className = 'scrub__cap scrub__cap--' + (c.pos || 'bottom-left');
      el.innerHTML = c.html;
      stage.appendChild(el);
      return { el: el, from: c.from, to: c.to };
    });

    if (opt.skipTo && !still) {
      var skip = document.createElement('button');
      skip.type = 'button';
      skip.className = 'scrub__skip';
      skip.textContent = opt.skipLabel || 'Bỏ qua';
      skip.addEventListener('click', function () {
        var t = document.querySelector(opt.skipTo);
        if (t) t.scrollIntoView({ behavior: 'smooth' });
      });
      stage.appendChild(skip);
    }

    function progress() {
      var r = root.getBoundingClientRect();
      var run = r.height - window.innerHeight;
      return run > 0 ? clamp(-r.top / run, 0, 1) : 0;
    }

    function updateCaps(p) {
      for (var i = 0; i < caps.length; i++) {
        caps[i].el.classList.toggle('is-on', p >= caps[i].from && p <= caps[i].to);
      }
    }

    if (still) {
      // Không chạy video: chữ hiện theo cuộn trên ảnh tĩnh là đủ.
      caps.forEach(function (c) { c.el.classList.add('is-on'); });
      return { destroy: function () { root.innerHTML = ''; } };
    }

    var video = document.createElement('video');
    video.muted = true;
    video.playsInline = true;
    video.setAttribute('muted', '');
    video.setAttribute('playsinline', '');
    video.preload = 'auto';
    video.disablePictureInPicture = true;
    stage.insertBefore(video, stage.firstChild);

    var src = (mobile && opt.srcMobile) || opt.src;
    var ready = false, seeking = false, cur = 0, raf = 0, visible = true, objectUrl = null;

    video.addEventListener('seeked', function () { seeking = false; });
    video.addEventListener('loadeddata', function () {
      ready = true;
      // Hiện video sau khi khung đầu đã vẽ, tránh nháy đen.
      requestAnimationFrame(function () { root.classList.add('scrub--ready'); });
    });

    // Tải sau khi trang đã vẽ xong khung đầu.
    function load() {
      fetch(src).then(function (r) {
        if (!r.ok) throw new Error(r.status);
        return r.blob();
      }).then(function (b) {
        objectUrl = URL.createObjectURL(b);
        video.src = objectUrl;
        video.load();
      }).catch(function () {
        video.src = src; // dự phòng: để trình duyệt tự tải
      });
    }
    if (document.readyState === 'complete') setTimeout(load, 50);
    else window.addEventListener('load', function () { setTimeout(load, 50); }, { once: true });

    function tick() {
      raf = 0;
      var p = progress();
      updateCaps(p);
      if (opt.onProgress) opt.onProgress(p);
      if (ready && video.duration) {
        var target = mapSegments(p, opt.segments) * (video.duration - 0.05);
        cur += (target - cur) * (opt.ease || 0.18);
        if (Math.abs(target - cur) < 0.002) cur = target;
        if (!seeking && Math.abs(video.currentTime - cur) > 1 / 60) {
          seeking = true;
          video.currentTime = cur;
        }
        if (Math.abs(target - cur) > 0.001) schedule();
      }
    }
    function schedule() { if (!raf && visible) raf = requestAnimationFrame(tick); }

    var io = new IntersectionObserver(function (es) {
      visible = es[0].isIntersecting;
      if (visible) schedule();
    });
    io.observe(root);
    window.addEventListener('scroll', schedule, { passive: true });
    window.addEventListener('resize', schedule);
    video.addEventListener('loadeddata', schedule);
    schedule();

    return {
      video: video,
      destroy: function () {
        io.disconnect();
        window.removeEventListener('scroll', schedule);
        window.removeEventListener('resize', schedule);
        if (objectUrl) URL.revokeObjectURL(objectUrl);
        root.innerHTML = '';
      }
    };
  }

  global.Scrub = { mount: mount };
})(window);
