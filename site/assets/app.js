/* Buyback Device — shared components, catalogue data & configurator logic (vanilla JS, no build step) */
(function () {
  const IMG = document.body.dataset.img || 'assets/img/';
  const inr = n => '₹' + Math.round(n).toLocaleString('en-IN');
  const qs = new URLSearchParams(location.search);
  const page = document.body.dataset.page || 'home';

  /* ------------------------------------------------------------ icon sprite */
  const P = {
    search: '<circle cx="11" cy="11" r="7"/><path d="M16.5 16.5 21 21"/>',
    user: '<circle cx="12" cy="8" r="4"/><path d="M4 21c0-4 3.6-7 8-7s8 3 8 7"/>',
    heart: '<path d="M12 20s-7.5-4.6-7.5-10.2A4.3 4.3 0 0 1 12 7.1a4.3 4.3 0 0 1 7.5 2.7C19.5 15.4 12 20 12 20z"/>',
    bag: '<path d="M5 8h14l-1.1 11.1a2 2 0 0 1-2 1.9H8.1a2 2 0 0 1-2-1.9L5 8z"/><path d="M9 10V6.5a3 3 0 0 1 6 0V10"/>',
    menu: '<path d="M4 7h16M4 12h16M4 17h10"/>',
    down: '<path d="m6 9 6 6 6-6"/>', right: '<path d="m9 6 6 6-6 6"/>', left: '<path d="m15 6-6 6 6 6"/>',
    arrow: '<path d="M5 12h14M13 6l6 6-6 6"/>', ext: '<path d="M7 17 17 7M8 7h9v9"/>',
    check: '<path d="M5 12.5l4.5 4.5L19 7.5"/>', x: '<path d="M6 6l12 12M18 6 6 18"/>', plus: '<path d="M12 5v14M5 12h14"/>',
    shield: '<path d="M12 3l7.5 3v5.5c0 4.8-3.3 8.4-7.5 9.9-4.2-1.5-7.5-5.1-7.5-9.9V6L12 3z"/><path d="m8.8 12 2.2 2.2 4.4-4.4"/>',
    leaf: '<path d="M5 19.5C5 11 10 5 20 4.5c0 9.5-5.5 15-14 15z"/><path d="M5 19.5c3.5-4.5 6.5-7.5 10.5-9.5"/>',
    battery: '<rect x="2.5" y="7" width="17" height="10" rx="2.6"/><path d="M22 10.5v3"/><rect x="5" y="9.5" width="10" height="5" rx="1" fill="currentColor" stroke="none"/>',
    truck: '<path d="M2.5 6.5h11v10h-11zM13.5 10h4.2l3.3 3.4v3.1h-7.5"/><circle cx="7" cy="17.5" r="2"/><circle cx="17" cy="17.5" r="2"/>',
    loop: '<path d="M20 11.5A8 8 0 0 0 6 6.6L4 8.5"/><path d="M4 4v4.5h4.5"/><path d="M4 12.5A8 8 0 0 0 18 17.4l2-1.9"/><path d="M20 20v-4.5h-4.5"/>',
    star: '<path d="M12 2.8l2.8 5.8 6.3.8-4.6 4.4 1.2 6.3L12 17l-5.7 3.1 1.2-6.3L2.9 9.4l6.3-.8L12 2.8z" fill="currentColor" stroke="none"/>',
    sliders: '<path d="M4 6h9M17 6h3M4 12h3M11 12h9M4 18h11M19 18h1"/><circle cx="15" cy="6" r="2"/><circle cx="9" cy="12" r="2"/><circle cx="17" cy="18" r="2"/>',
    grid: '<rect x="4" y="4" width="7" height="7" rx="1.5"/><rect x="13" y="4" width="7" height="7" rx="1.5"/><rect x="4" y="13" width="7" height="7" rx="1.5"/><rect x="13" y="13" width="7" height="7" rx="1.5"/>',
    list: '<path d="M9 6h11M9 12h11M9 18h11"/><circle cx="4.5" cy="6" r="1"/><circle cx="4.5" cy="12" r="1"/><circle cx="4.5" cy="18" r="1"/>',
    compare: '<rect x="3" y="5" width="7" height="14" rx="1.5"/><rect x="14" y="5" width="7" height="14" rx="1.5"/><path d="M12 3v18"/>',
    pin: '<path d="M12 21s-7-6.1-7-11.4A7 7 0 0 1 19 9.6C19 14.9 12 21 12 21z"/><circle cx="12" cy="9.6" r="2.5"/>',
    card: '<rect x="2.5" y="5.5" width="19" height="13" rx="2.2"/><path d="M2.5 9.5h19M6.5 15h4"/>',
    lock: '<rect x="5" y="11" width="14" height="10" rx="2.2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/>',
    box: '<path d="M3.5 7.5 12 3.2l8.5 4.3v9L12 20.8l-8.5-4.3v-9z"/><path d="M3.5 7.5 12 11.8l8.5-4.3M12 11.8v9"/>',
    cpu: '<rect x="6" y="6" width="12" height="12" rx="2"/><rect x="9.5" y="9.5" width="5" height="5" rx=".8"/><path d="M9 2.5V6M15 2.5V6M9 18v3.5M15 18v3.5M2.5 9H6M2.5 15H6M18 9h3.5M18 15h3.5"/>',
    ram: '<rect x="2.5" y="7" width="19" height="9" rx="1.5"/><path d="M6 16v3M10 16v3M14 16v3M18 16v3M6 10h3v3H6zM11 10h3v3h-3zM16 10h2v3h-2z"/>',
    ssd: '<rect x="2.5" y="8" width="19" height="8" rx="1.5"/><path d="M6 11h7M6 13.2h4"/><circle cx="18" cy="12" r="1.1"/>',
    award: '<circle cx="12" cy="9" r="6"/><path d="m8.6 14 -1.6 7 5-3 5 3-1.6-7"/><path d="m9.8 9 1.5 1.5 3-3"/>',
    phone: '<rect x="6.5" y="2.5" width="11" height="19" rx="2.8"/><path d="M10.5 18.5h3"/>',
    laptop: '<rect x="4.5" y="5" width="15" height="10.5" rx="1.5"/><path d="M2 19h20"/>',
    tablet: '<rect x="4.5" y="2.5" width="15" height="19" rx="2.4"/><path d="M10.5 18.5h3"/>',
    desktop: '<rect x="2.5" y="4" width="19" height="12.5" rx="1.8"/><path d="M9 20.5h6M12 16.5v4"/>',
    watch: '<rect x="6.5" y="6" width="11" height="12" rx="3.2"/><path d="M9 6l.6-3h4.8l.6 3M9 18l.6 3h4.8l.6-3M17.5 10.5h1"/>',
    buds: '<path d="M4 15.5v-3a8 8 0 0 1 16 0v3"/><rect x="2.5" y="14" width="4.5" height="7" rx="1.8"/><rect x="17" y="14" width="4.5" height="7" rx="1.8"/>',
    parts: '<path d="M14.5 6.5a4 4 0 0 0-5.2 5.2L3.5 17.5l3 3 5.8-5.8a4 4 0 0 0 5.2-5.2l-2.6 2.6-2.4-.6-.6-2.4 2.6-2.6z"/>',
    tag: '<path d="M3 12.2V4h8.2L21 13.8 13.8 21 3 12.2z"/><circle cx="7.6" cy="8.4" r="1.4"/>',
    percent: '<path d="M19 5 5 19"/><circle cx="7" cy="7" r="2.5"/><circle cx="17" cy="17" r="2.5"/>',
    globe: '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c3 3.2 3 14.8 0 18M12 3c-3 3.2-3 14.8 0 18"/>',
    cloud: '<path d="M7 18.5h10a4 4 0 0 0 .6-8A6 6 0 0 0 6.1 9.6 4.5 4.5 0 0 0 7 18.5z"/>',
    tree: '<path d="M12 3 18 11h-3l4 5.5H5L9 11H6l6-8z"/><path d="M12 16.5V21"/>',
    drop: '<path d="M12 3s6 6.4 6 11a6 6 0 0 1-12 0c0-4.6 6-11 6-11z"/>',
    ret: '<path d="M4 12a8 8 0 1 0 2.4-5.7L4 8.6"/><path d="M4 4v4.6h4.6"/>',
    clock: '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3.2 2"/>',
    info: '<circle cx="12" cy="12" r="9"/><path d="M12 11v5.5M12 7.8h.01"/>',
    wrench: '<path d="M14.5 6.5a4 4 0 0 0-5.2 5.2L3.5 17.5l3 3 5.8-5.8a4 4 0 0 0 5.2-5.2l-2.6 2.6-2.4-.6-.6-2.4 2.6-2.6z"/>',
    sparkle: '<path d="M12 3.5l1.7 4.8L18.5 10l-4.8 1.7L12 16.5l-1.7-4.8L5.5 10l4.8-1.7L12 3.5z"/><path d="M18.5 15.5l.7 1.8 1.8.7-1.8.7-.7 1.8-.7-1.8-1.8-.7 1.8-.7z"/>',
    scan: '<path d="M4 8V5.2A1.2 1.2 0 0 1 5.2 4H8M16 4h2.8A1.2 1.2 0 0 1 20 5.2V8M20 16v2.8a1.2 1.2 0 0 1-1.2 1.2H16M8 20H5.2A1.2 1.2 0 0 1 4 18.8V16M7 12h10"/>',
    chat: '<path d="M20.5 12a8.5 8.5 0 0 1-12.6 7.4L3.5 20.5l1.1-4.2A8.5 8.5 0 1 1 20.5 12z"/>',
    mail: '<rect x="3" y="5" width="18" height="14" rx="2.2"/><path d="m3.5 7 8.5 6 8.5-6"/>',
    camera: '<rect x="3" y="7" width="18" height="13" rx="2.4"/><path d="M8 7l1.5-3h5L16 7"/><circle cx="12" cy="13.5" r="3.5"/>',
    rotate: '<path d="M21 12a9 9 0 1 1-3.3-7"/><path d="M21 4v5h-5"/><ellipse cx="12" cy="12" rx="3.5" ry="9" opacity=".55"/>',
    zoom: '<circle cx="11" cy="11" r="7"/><path d="M16.5 16.5 21 21M11 8v6M8 11h6"/>',
    share: '<circle cx="18" cy="5.5" r="2.5"/><circle cx="6" cy="12" r="2.5"/><circle cx="18" cy="18.5" r="2.5"/><path d="m8.2 10.8 7.6-4M8.2 13.2l7.6 4"/>',
    bolt: '<path d="M13 2.5 4.5 13.5H11l-1 8 8.5-11H12l1-8z"/>',
    home: '<path d="M3.5 10.5 12 3.5l8.5 7V20a1 1 0 0 1-1 1h-5v-6h-5v6h-5a1 1 0 0 1-1-1v-9.5z"/>',
    cats: '<rect x="3.5" y="3.5" width="7" height="7" rx="2"/><rect x="13.5" y="3.5" width="7" height="7" rx="3.5"/><rect x="3.5" y="13.5" width="7" height="7" rx="2"/><rect x="13.5" y="13.5" width="7" height="7" rx="2"/>',
    back: '<path d="M19 12H5M11 6l-6 6 6 6"/>',
    thumb: '<path d="M7 10.5v10H3.5v-10H7zM7 10.5l4-7.5a2.3 2.3 0 0 1 2.6 2.7L13 9.5h5.6a2 2 0 0 1 2 2.4l-1.5 7a2 2 0 0 1-2 1.6H7"/>',
    ig: '<rect x="3.5" y="3.5" width="17" height="17" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.2" cy="6.8" r=".8" fill="currentColor"/>',
    yt: '<rect x="2.5" y="5.5" width="19" height="13" rx="4"/><path d="m10 9 5 3-5 3V9z" fill="currentColor"/>',
    li: '<rect x="3.5" y="3.5" width="17" height="17" rx="3"/><path d="M8 10.5V16M8 7.8v.01M11.5 16v-5.5M11.5 13c0-1.6 1-2.6 2.4-2.6s2.1 1 2.1 2.6V16"/>',
    xx: '<path d="M4 4l16 16M20 4 4 20"/>',
    gift: '<rect x="3.5" y="8" width="17" height="4" rx="1"/><path d="M5 12v8.5h14V12M12 8v12.5M12 8S10.5 3.5 8 4.5 9 8 12 8zM12 8s1.5-4.5 4-3.5S15 8 12 8z"/>',
    fire: '<path d="M12 21c4 0 7-2.7 7-6.6 0-4.4-4.4-6.5-4.4-11.4C11 5 9.6 8.5 10 11c-1.4-.6-2.4-2.3-2.4-3.8C5.9 9 5 11.6 5 14.4 5 18.3 8 21 12 21z"/>',
    rupee: '<path d="M6 4h12M6 8.5h12M9.5 4c3.5 0 5.5 1.7 5.5 4.5S13 13 9.5 13H7l8 7"/>',
    bulb: '<path d="M9 18h6M10 21h4M12 3a6 6 0 0 0-3.5 10.9c.6.5 1 1.2 1 2.1h5c0-.9.4-1.6 1-2.1A6 6 0 0 0 12 3z"/>'
  };
  const sprite = '<svg xmlns="http://www.w3.org/2000/svg" style="display:none">' +
    Object.entries(P).map(([k, v]) => `<symbol id="i-${k}" viewBox="0 0 24 24">${v}</symbol>`).join('') +
    `<symbol id="logo-mark" viewBox="0 0 40 40"><rect width="40" height="40" rx="12" fill="#0B3B2E"/>
      <path d="M26.6 9.6A12 12 0 1 1 9.2 14.4" fill="none" stroke="#9BE8C9" stroke-width="3" stroke-linecap="round"/>
      <path d="M8.2 9.2l.9 5.6 5.4-1.6" fill="none" stroke="#9BE8C9" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>
      <path d="M14.6 26.4c0-6.6 4.2-11 11.2-11.2.1 7-4.4 11.3-11.2 11.2z" fill="#2FBF83"/>
      <path d="M14.6 26.4l6.6-6.6" stroke="#0B3B2E" stroke-width="1.6" stroke-linecap="round"/></symbol></svg>`;
  document.body.insertAdjacentHTML('afterbegin', sprite);
  const I = (n, c = '') => `<svg class="i ${c}"><use href="#i-${n}"/></svg>`;
  const LOGO = `<a class="logo" href="index.html"><svg viewBox="0 0 40 40"><use href="#logo-mark"/></svg><span>Buyback<em> Device</em></span></a>`;
  window.BB = { I, inr, IMG };

  /* ------------------------------------------------------------ header */
  const CATS = [['laptop', 'Laptops'], ['phone', 'Smartphones'], ['tablet', 'Tablets & iPads'], ['desktop', 'Desktops'],
    ['watch', 'Wearables'], ['buds', 'Accessories'], ['parts', 'Parts & Upgrades']];
  const activeCat = page === 'plp' || page === 'pdp' ? 'Laptops' : '';
  const header = document.querySelector('[data-header]');
  if (header) {
    header.innerHTML = `
    <div class="utility"><div class="wrap">
      <div class="usp"><span>${I('truck')}Free delivery across India</span><span>${I('shield')}12-month warranty on every device</span><span>${I('card')}No-cost EMI on 12+ banks</span></div>
      <div class="links"><a href="#">${I('loop')}Sell your device</a><a href="#">Track order</a><a href="#">Help centre</a><a href="#">${I('pin')}Deliver to&nbsp;<b>602001</b></a></div>
    </div></div>
    <div class="mainbar"><div class="wrap">
      ${LOGO}
      <a class="allcat" href="#">${I('menu')}All categories${I('down', 'i-sm')}</a>
      <label class="search">${I('search')}<span>Search MacBook Air M2, iPhone 15 Pro, ThinkPad…</span><span class="go">${I('arrow')}</span></label>
      <div class="navact">
        <a class="sell" href="#">${I('loop', 'i-sm')}Sell / Buyback</a>
        <a href="#">${I('user', 'i-lg')}<span><small>Hello, Priya</small>Account</span></a>
        <a href="#"><span class="ico">${I('heart', 'i-lg')}<span class="cnt">3</span></span></a>
        <a href="#"><span class="ico">${I('bag', 'i-lg')}<span class="cnt">1</span></span><span><small>Cart</small>₹1,23,999</span></a>
      </div>
    </div>
    <div class="mega${qs.get('state') === 'mega' ? ' is-open' : ''}"><div class="wrap"><div class="mega-in">
      <div class="mega-cats">${CATS.map(([i, n], k) => `<a class="${k === 0 ? 'is-on' : ''}" href="#">${I(i)}${n}</a>`).join('')}</div>
      <div class="mega-cols">
        <div><h5>Shop by type</h5><a href="#">MacBook<span>412</span></a><a href="#">Windows laptops<span>796</span></a><a href="#">Business laptops<span>384</span></a><a href="#">Gaming laptops<span>58</span></a><a href="#">Workstations<span>54</span></a><a href="#">Chromebooks<span>22</span></a></div>
        <div><h5>Shop by brand</h5><a href="#">Apple</a><a href="#">Lenovo ThinkPad</a><a href="#">Dell</a><a href="#">HP</a><a href="#">ASUS</a><a href="#">Microsoft Surface</a></div>
        <div><h5>Shop by budget</h5><a href="#">Under ₹25,000</a><a href="#">₹25,000 – ₹50,000</a><a href="#">₹50,000 – ₹1,00,000</a><a href="#">Above ₹1,00,000</a><a href="#" style="color:var(--teal-600)">Student offers →</a></div>
      </div>
      <div class="mega-promo"><span class="badge b-eco">${I('leaf')}Deal of the week</span><h6>MacBook Air M2<br>from ₹62,999</h6><p>As New · battery 92%+ · 12-month warranty</p><img src="${IMG}mba-midnight.svg" alt=""></div>
    </div></div></div>
    </div>
    <div class="catbar"><div class="wrap">
      <nav>${CATS.map(([i, n]) => `<a class="${n === activeCat ? 'is-on' : ''}" href="${n === 'Laptops' ? 'laptops.html' : '#'}">${I(i)}${n}</a>`).join('')}</nav>
      <div class="side"><a class="deal" href="#">${I('fire', 'i-sm')}Today's deals</a><a href="#">${I('box', 'i-sm')}Business &amp; bulk</a></div>
    </div></div>
    <div class="mobile-top">
      ${page === 'pdp' ? `<div class="mt-pdp"><a class="icon-btn" style="box-shadow:none" href="laptops.html">${I('back')}</a><b>MacBook Pro 14″</b><a class="icon-btn" style="box-shadow:none">${I('share')}</a><a class="icon-btn" style="box-shadow:none">${I('heart')}</a><a class="icon-btn" style="box-shadow:none;position:relative">${I('bag')}<span class="cnt" style="top:2px;right:0">1</span></a></div>` :
      `<div class="deliver">${I('pin')}Deliver to&nbsp;<b>Priya · 602001</b>${I('down', 'i-xs')}</div>
      <div class="mt-row"><a class="icon-btn" style="margin-right:2px">${I('menu')}</a>${LOGO}<a class="icon-btn">${I('heart')}</a><a class="icon-btn">${I('bag')}<span class="cnt">1</span></a></div>
      <div class="mt-search"><label class="search">${I('search', 'i-sm')}<span>Search devices, brands…</span><span class="go">${I('arrow', 'i-sm')}</span></label></div>
      ${page === 'home' ? `<div class="mt-cats">${CATS.map(([i, n], k) => `<a class="${k === 0 && page !== 'home' ? 'is-on' : ''}">${I(i)}${n.replace(' & iPads', '')}</a>`).join('')}</div>` : ''}`}
    </div>`;
  }

  /* ------------------------------------------------------------ footer + tab bar */
  const footer = document.querySelector('[data-footer]');
  if (footer) {
    footer.innerHTML = `<footer class="footer"><div class="wrap">
      <div class="f-news"><div><h3>Price drops, before anyone else.</h3><p>New arrivals, restocks and buyback bonuses — one short email a week.</p></div>
        <form onsubmit="return false"><input placeholder="Your email address"><button class="btn btn-mint">Subscribe</button></form></div>
      <div class="f-cols">
        <div class="f-brand">${LOGO}<p>Certified refurbished laptops, phones and tablets — inspected inch by inch, backed by a 12-month warranty and kinder to the planet.</p>
          <div class="f-contact"><span>${I('mail', 'i-sm')}support@buybackdevice.com</span><span>${I('chat', 'i-sm')}Live chat · 9 am – 9 pm, all days</span><span>${I('pin', 'i-sm')}Renewal lab · Chennai, Tamil Nadu</span></div>
          <div class="f-social"><a>${I('ig', 'i-sm')}</a><a>${I('yt', 'i-sm')}</a><a>${I('li', 'i-sm')}</a><a>${I('xx', 'i-sm')}</a></div></div>
        <div><h5>Shop</h5>${CATS.map(c => `<a href="#">${c[1]}</a>`).join('')}<a href="#">Today's deals</a></div>
        <div><h5>Sell &amp; Buyback</h5><a href="#">Sell your phone</a><a href="#">Sell your laptop</a><a href="#">How buyback works</a><a href="#">Exchange offers</a><a href="#">Corporate buyback</a><a href="#">Track your pickup</a></div>
        <div><h5>Help</h5><a href="#">Track order</a><a href="#">Warranty claim</a><a href="#">Returns &amp; refunds</a><a href="#">EMI &amp; payments</a><a href="#">Shipping &amp; delivery</a><a href="#">Contact us</a></div>
        <div><h5>Company</h5><a href="#">About us</a><a href="#">Our refurbishment process</a><a href="#">Grading explained</a><a href="#">Sustainability report</a><a href="#">Careers</a><a href="#">Blog</a></div>
      </div>
      <div class="f-bottom"><span>© 2026 Buyback Device. All rights reserved.</span>
        <nav><a href="#">Privacy</a><a href="#">Terms of use</a><a href="#">Refund policy</a><a href="#">Warranty policy</a><a href="#">Sitemap</a></nav>
        <div class="f-pay"><span>UPI</span><span>RuPay</span><span>VISA</span><span>Mastercard</span><span>Net banking</span><span>EMI</span></div></div>
    </div></footer>
    <nav class="tabbar"><a class="${page === 'home' ? 'is-on' : ''}">${I('home')}Home</a><a class="${page === 'plp' ? 'is-on' : ''}">${I('cats')}Categories</a><a class="sellbtn">${I('loop')}Sell</a><a>${I('bag')}<span class="cnt">1</span>Cart</a><a>${I('user')}Account</a></nav>`;
  }

  /* ------------------------------------------------------------ catalogue */
  const DEALS = [
    { id: 'mba', brand: 'Apple · Laptop', title: 'MacBook Air 13″ M2 (2022)', img: 'mba-midnight.svg', rating: 4.8, n: '2,310', batt: '92%+', base: 62999, mrp: 114900,
      opts: [['Storage', [['256 GB', 0, 0], ['512 GB', 9000, 30000]], 0], ['Condition', [['Good', -5500, 0], ['As New', 0, 0]], 1]],
      colors: [['#2e3440', 1], ['#e8e1d5'], ['#7d8186'], ['#d9dcdf']] },
    { id: 'ip15', brand: 'Apple · Smartphone', title: 'iPhone 15 Pro', img: 'iphone15pro-natural.svg', rating: 4.7, n: '1,864', batt: '90%+', base: 79999, mrp: 134900,
      opts: [['Storage', [['128 GB', 0, 0], ['256 GB', 8000, 10000], ['512 GB', 21000, 30000, 1]], 1], ['Condition', [['Good', -4500, 0], ['As New', 0, 0]], 1]],
      colors: [['#c9c3b8', 1], ['#3f4d5c'], ['#2b2c2e'], ['#ecebe7']] },
    { id: 'x1', brand: 'Lenovo · Laptop', title: 'ThinkPad X1 Carbon Gen 9', img: 'thinkpad-black.svg', rating: 4.6, n: '982', batt: '88%+', base: 48999, mrp: 169990, spec: 'Core i7-1165G7 · 512 GB SSD · 14″ WUXGA',
      opts: [['RAM', [['16 GB', 0, 0], ['32 GB', 6000, 20000]], 0], ['Condition', [['Good', -4000, 0], ['As New', 0, 0]], 0]] },
    { id: 'ipad', brand: 'Apple · Tablet', title: 'iPad Air (5th gen) M1', img: 'ipad-air-blue.svg', rating: 4.8, n: '1,120', batt: '91%+', base: 38499, mrp: 59900,
      opts: [['Storage', [['64 GB', 0, 0], ['256 GB', 9000, 14900]], 0], ['Network', [['Wi-Fi', 0, 0], ['Wi-Fi + Cell', 8000, 14900]], 0]],
      colors: [['#a9bcd0', 1], ['#7d8186'], ['#e8e1d5'], ['#cfc5dd']] }
  ];
  const LAPTOPS = [
    ['Apple', 'MacBook Air 13″ M2 (2022)', 'mba-midnight.svg', 'As New', 92, 62999, 114900, 4.8, '2,310', ['Apple M2', '8 GB', '256 GB']],
    ['Apple', 'MacBook Pro 14″ M1 Pro (2021)', 'mbp14-grey.svg', 'As New', 94, 104999, 194900, 4.9, '1,248', ['M1 Pro', '16 GB', '512 GB']],
    ['Lenovo', 'ThinkPad X1 Carbon Gen 9', 'thinkpad-black.svg', 'Good', 88, 44999, 169990, 4.6, '982', ['Core i7', '16 GB', '512 GB']],
    ['Dell', 'XPS 13 9310 · 13.4″ FHD+', 'xps-silver.svg', 'As New', 91, 52999, 149990, 4.6, '540', ['Core i7', '16 GB', '512 GB']],
    ['Apple', 'MacBook Air 13″ M1 (2020)', 'mba-m1-gold.svg', 'Good', 87, 46499, 92900, 4.8, '3,904', ['Apple M1', '8 GB', '256 GB']],
    ['HP', 'EliteBook 840 G8 · 14″', 'elitebook-silver.svg', 'Good', 86, 31999, 124000, 4.5, '611', ['Core i5', '16 GB', '512 GB']],
    ['Apple', 'MacBook Pro 16″ M1 Max (2021)', 'mbp16-silver.svg', 'As New', 95, 164999, 329900, 4.9, '318', ['M1 Max', '32 GB', '1 TB']],
    ['Dell', 'Latitude 7420 · 14″ FHD', 'latitude-graphite.svg', 'Good', 85, 34999, 132000, 4.5, '1,027', ['Core i7', '16 GB', '512 GB']],
    ['ASUS', 'ZenBook 14 OLED (UM5401)', 'zenbook-slate.svg', 'As New', 93, 42499, 84990, 4.6, '276', ['Ryzen 7', '16 GB', '512 GB']],
    ['Microsoft', 'Surface Laptop 4 · 13.5″', 'surface-platinum.svg', 'As New', 92, 47999, 110999, 4.5, '184', ['Core i5', '8 GB', '512 GB']],
    ['Lenovo', 'ThinkPad T14s Gen 2 (AMD)', 't14s-black.svg', 'Good', 86, 36999, 135000, 4.6, '422', ['Ryzen 7 Pro', '16 GB', '512 GB']]
  ];
  window.BB.LAPTOPS = LAPTOPS;

  const stars = () => `<span class="stars">${I('star')}${I('star')}${I('star')}${I('star')}${I('star')}</span>`;
  window.BB.stars = stars;
  const pct = (p, m) => Math.round((1 - p / m) * 100);

  /* configurable deal card */
  function dealCard(d) {
    const st = d.opts.map(o => o[2]);
    const el = document.createElement('article');
    el.className = 'pcard';
    function price() {
      let p = d.base, m = d.mrp;
      d.opts.forEach((o, k) => { p += o[1][st[k]][1]; m += o[1][st[k]][2]; });
      return [p, m];
    }
    function render() {
      const [p, m] = price();
      el.innerHTML = `<div class="pcard-media"><span class="tag-off">−${pct(p, m)}%</span><button class="icon-btn fav">${I('heart')}</button>
        <img src="${IMG + d.img}" alt="${d.title}"><div class="chiprow"><span class="badge b-batt">${I('battery')}Battery ${d.batt}</span></div></div>
        <div class="pcard-body"><div><div class="pcard-brand">${d.brand}</div><h3 class="pcard-title">${d.title}</h3>
          ${d.spec ? `<div class="pcard-spec">${d.spec}</div>` : ''}
          <div class="rating" style="margin-top:6px">${I('star', 'i-xs')}${d.rating}<span>(${d.n} reviews)</span>${d.colors ? `<span class="swatches" style="margin-left:auto">${d.colors.map(c => `<i class="sw${c[1] ? ' is-on' : ''}" style="width:16px;height:16px;background:${c[0]}"></i>`).join('')}</span>` : ''}</div></div>
          ${d.opts.map((o, k) => `<div class="optrow"><span>${o[0]}</span><div class="seg">${o[1].map((v, j) => `<button data-k="${k}" data-j="${j}" class="${j === st[k] ? 'is-on' : ''}${v[3] ? ' is-off' : ''}">${v[0]}</button>`).join('')}</div></div>`).join('')}
          <div><div class="price-row"><span class="price num">${inr(p)}</span><s class="num">${inr(m)}</s><span class="save">Save ${inr(m - p)}</span></div>
          <div class="emi" style="margin-top:2px">No-cost EMI from <b class="num">${inr(Math.ceil(p / 12))}/mo</b></div></div>
          <div class="pcard-actions"><button class="btn btn-primary btn-sm">${I('bag', 'i-sm')}Add to cart</button><a class="btn btn-soft btn-sm" style="flex:0 0 auto" href="product.html">Details</a></div></div>`;
      el.querySelectorAll('.seg button').forEach(b => b.onclick = () => {
        if (b.classList.contains('is-off')) return; st[+b.dataset.k] = +b.dataset.j; render();
      });
    }
    render();
    return el;
  }

  /* listing card */
  function listCard(r, i, opts = {}) {
    const [brand, title, img, cond, batt, p, m, rating, n, specs] = r;
    const el = document.createElement('article');
    el.className = 'pcard' + (opts.hover ? ' is-hover' : '');
    el.innerHTML = `<div class="pcard-media"><span class="tag-off">−${pct(p, m)}%</span><button class="icon-btn fav">${I('heart')}</button>
      <img src="${IMG + img}" alt="${title}">
      <div class="chiprow"><span class="badge ${cond === 'As New' ? 'b-asnew' : 'b-good'}">${cond}</span><span class="badge b-batt">${I('battery')}${batt}%</span></div>
      ${opts.hover ? `<div class="quickadd"><div class="optrow" style="grid-template-columns:62px 1fr"><span>Memory</span><div class="seg"><button class="is-on">16 GB</button><button>32 GB</button></div></div>
        <div class="optrow" style="grid-template-columns:62px 1fr"><span>Storage</span><div class="seg"><button>512 GB</button><button class="is-on">1 TB</button></div></div>
        <button class="btn btn-primary btn-sm">${I('bag', 'i-sm')}Add · ₹1,14,999</button></div>` : ''}</div>
      <div class="pcard-body"><div><div class="pcard-brand">${brand}</div><h3 class="pcard-title">${title}</h3></div>
        <div class="pc-specs"><span>${I('cpu')}${specs[0]}</span><span>${I('ram')}${specs[1]}</span><span>${I('ssd')}${specs[2]}</span></div>
        <div class="rating">${I('star', 'i-xs')}${rating}<span class="rc">(${n})</span></div>
        <div><div class="price-row"><span class="price num">${inr(p)}</span><s class="num">${inr(m)}</s><span class="save">${pct(p, m)}% off</span></div>
        <div class="emi" style="margin-top:2px">EMI from <b class="num">${inr(Math.ceil(p / 12))}/mo</b></div></div>
        <div class="deliv">${I('truck')}Free delivery by Thu, 10 Dec</div>
        <div class="foot"><label class="compare"><span class="check${opts.cmp ? ' is-on' : ''}"></span>Compare</label><button class="icon-btn" style="width:40px;height:40px;background:var(--forest-800);color:#fff">${I('bag', 'i-sm')}</button></div></div>`;
    return el;
  }
  window.BB.listCard = listCard;

  const deals = document.querySelector('[data-deals]');
  if (deals) DEALS.forEach(d => deals.appendChild(dealCard(d)));

  document.querySelectorAll('[data-deal]').forEach(el => el.appendChild(dealCard(DEALS[+el.dataset.deal])));
  document.querySelectorAll('[data-list]').forEach(el => el.appendChild(listCard(LAPTOPS[+el.dataset.list], 0, { cmp: el.dataset.cmp === '1' })));
  const grid = document.querySelector('[data-plp]');
  if (grid) {
    LAPTOPS.forEach((r, i) => {
      if (i === 5) {
        const t = document.createElement('div');
        t.className = 'promo-tile';
        t.innerHTML = `<span class="badge" style="background:rgba(155,232,201,.16);color:var(--mint-300)">${I('loop')}Exchange offer</span>
          <h4>Trade in your old laptop, get up to ₹38,000 off.</h4><p>Instant quote, free doorstep pickup, value applied at checkout.</p>
          <img src="${IMG}mba-starlight.svg" alt=""><a class="btn btn-mint btn-sm">Check my laptop's value${I('arrow', 'i-sm')}</a>`;
        grid.appendChild(t);
      }
      grid.appendChild(listCard(r, i, { hover: i === 1 && innerWidth > 700, cmp: i === 1 || i === 3 }));
    });
  }
  const sim = document.querySelector('[data-similar]');
  if (sim) [0, 2, 3, 6].forEach(i => sim.appendChild(listCard(LAPTOPS[i], i)));

  /* ------------------------------------------------------------ PDP configurator */
  const cfg = document.querySelector('[data-config]');
  if (cfg) {
    const S = { cond: 1, cpu: 1, ram: 0, ssd: 1, col: 0, batt: 0, war: 0 };
    const D = {
      cond: [['Good', 0, 'Light signs of use · battery ≥ 85%'], ['As New', 8000, 'Flawless finish · battery ≥ 90%']],
      cpu: [['M1 Pro · 8-core CPU', 0, '14-core GPU'], ['M1 Pro · 10-core CPU', 9000, '16-core GPU'], ['M1 Max · 10-core CPU', 32000, '24-core GPU']],
      ram: [['16 GB', 0], ['32 GB', 14000], ['64 GB', 0, 1]],
      ssd: [['512 GB', 0], ['1 TB', 10000], ['2 TB', 24000]],
      col: [['Space Grey', 0, '#7d8186'], ['Silver', 0, '#dfe2e5']],
      war: [['12 months', 0], ['24 months', 4999]]
    };
    const MRP = { cpu: [194900, 239900, 299900], ram: [0, 40000], ssd: [-20000, 0, 60000] };
    const BASE = 96999;
    const total = () => BASE + D.cond[S.cond][1] + D.cpu[S.cpu][1] + D.ram[S.ram][1] + D.ssd[S.ssd][1] + D.war[S.war][1] + (S.batt ? 7499 : 0);
    const mrp = () => MRP.cpu[S.cpu] + MRP.ram[S.ram] + MRP.ssd[S.ssd];
    function sync() {
      const t = total(), m = mrp();
      cfg.querySelectorAll('[data-g]').forEach(b => b.classList.toggle('is-on', S[b.dataset.g] === +b.dataset.v));
      document.querySelectorAll('[data-total]').forEach(e => e.textContent = inr(t));
      document.querySelectorAll('[data-mrp]').forEach(e => e.textContent = inr(m));
      document.querySelectorAll('[data-save]').forEach(e => e.textContent = `Save ${inr(m - t)} (${pct(t, m)}% off)`);
      document.querySelectorAll('[data-emi]').forEach(e => e.textContent = inr(Math.ceil(t / 12)) + '/mo');
      const L = document.querySelector('[data-lines]');
      if (L) L.innerHTML = [
        ['Condition', `${D.cond[S.cond][0]} · ${S.batt ? 'new battery 100%' : 'battery 94%'}`, S.batt ? 7499 : 0],
        ['Chip', `${D.cpu[S.cpu][0]}, ${D.cpu[S.cpu][2]}`, D.cpu[S.cpu][1]],
        ['Memory', `${D.ram[S.ram][0]} unified memory`, D.ram[S.ram][1]],
        ['Storage', `${D.ssd[S.ssd][0]} SSD`, D.ssd[S.ssd][1]],
        ['Colour', D.col[S.col][0]],
        ['Warranty', `${D.war[S.war][0]} · Buyback Device`, D.war[S.war][1]]
      ].map(([k, v, d]) => `<li><span>${k}</span><b>${v}${d ? `<i>+${inr(d)}</i>` : ''}</b></li>`).join('');
    }
    cfg.addEventListener('click', e => {
      const b = e.target.closest('[data-g]');
      if (!b || b.classList.contains('is-off')) return;
      if (b.dataset.g === 'batt') S.batt = S.batt ? 0 : 1; else S[b.dataset.g] = +b.dataset.v; sync();
    });
    window.BB.sync = sync;
    sync();
  }

  /* ------------------------------------------------------------ misc states for the prototype */
  if (qs.get('state') === 'filters') document.body.classList.add('sheet-open');
  document.querySelectorAll('[data-qr]').forEach(el => {
    let s = 7, cells = '';
    const rnd = () => (s = (s * 9301 + 49297) % 233280) / 233280;
    const N = 25, c = 100 / N;
    const finder = (x, y) => `<rect x="${x * c}" y="${y * c}" width="${7 * c}" height="${7 * c}" fill="#0B3B2E"/><rect x="${(x + 1) * c}" y="${(y + 1) * c}" width="${5 * c}" height="${5 * c}" fill="#fff"/><rect x="${(x + 2) * c}" y="${(y + 2) * c}" width="${3 * c}" height="${3 * c}" fill="#0B3B2E"/>`;
    for (let y = 0; y < N; y++) for (let x = 0; x < N; x++) {
      const inF = (x < 8 && y < 8) || (x > N - 9 && y < 8) || (x < 8 && y > N - 9);
      if (!inF && rnd() > .52) cells += `<rect x="${x * c}" y="${y * c}" width="${c + .1}" height="${c + .1}"/>`;
    }
    el.innerHTML = `<svg viewBox="0 0 100 100" width="100%" height="100%"><g fill="#0B3B2E">${cells}</g>${finder(0, 0)}${finder(N - 7, 0)}${finder(0, N - 7)}</svg>`;
  });
  document.querySelectorAll('[data-seal]').forEach(el => {
    const [txt, center] = el.dataset.seal.split('|');
    const id = 'sp' + Math.random().toString(36).slice(2, 7);
    el.innerHTML = `<svg class="sealsvg" viewBox="0 0 140 140"><defs><path id="${id}" d="M70 70m-52 0a52 52 0 1 1 104 0a52 52 0 1 1-104 0"/></defs>
      <circle cx="70" cy="70" r="68" fill="#fff"/><circle cx="70" cy="70" r="64" fill="none" stroke="#0B3B2E" stroke-width="1.5"/>
      <circle cx="70" cy="70" r="40" fill="#0B3B2E"/><circle cx="70" cy="70" r="35" fill="none" stroke="#9BE8C9" stroke-width="1" stroke-dasharray="2 3"/>
      <text font-family="Plus Jakarta Sans" font-size="10.4" font-weight="800" letter-spacing="2.1" fill="#0B3B2E"><textPath href="#${id}">${txt}</textPath></text>
      ${center.startsWith('#') ? `<svg x="52" y="52" width="36" height="36" viewBox="0 0 24 24" fill="none" stroke="#9BE8C9" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">${P[center.slice(1)]}</svg>`
        : `<text x="70" y="76" text-anchor="middle" font-family="Plus Jakarta Sans" font-size="26" font-weight="800" fill="#9BE8C9" letter-spacing="-1">${center}</text><text x="70" y="91" text-anchor="middle" font-family="Plus Jakarta Sans" font-size="8" font-weight="700" letter-spacing="1.6" fill="#C7F0DE">${el.dataset.unit || ''}</text>`}
    </svg>`;
  });
})();
