import re

NAV_CSS = """
    /* ============================================
   NAVIGATION
   ============================================ */
    nav {
      position: fixed;
      top: 0;
      left: 0;
      right: 0;
      z-index: 1000;
      padding: 0 var(--sp-4);
      height: 72px;
      display: flex;
      align-items: center;
      transition: background 0.4s, border-color 0.4s;
      border-bottom: 1px solid transparent;
    }
    nav.scrolled {
      background: rgba(4, 8, 15, 0.95);
      backdrop-filter: blur(20px);
      border-color: var(--border);
    }
    .nav-inner {
      max-width: 1240px;
      width: 100%;
      margin: 0 auto;
      display: flex;
      align-items: center;
      justify-content: space-between;
    }
    .nav-logo {
      display: flex;
      align-items: center;
      gap: 12px;
      text-decoration: none;
    }
    .nav-logo-mark {
      width: 196px;
      height: 46px;
      position: relative;
    }
    .nav-logo-mark img {
      width: 100%;
      height: 100%;
      object-fit: contain;
      display: block;
    }
    .nav-logo-text {
      font-family: var(--font-display);
      font-weight: 700;
      font-size: 17px;
      letter-spacing: -0.02em;
      color: var(--white);
      line-height: 1;
    }
    .nav-logo-text span {
      display: block;
      font-size: 9px;
      font-family: var(--font-mono);
      font-weight: 400;
      letter-spacing: 0.18em;
      color: var(--muted);
      text-transform: uppercase;
      margin-top: 3px;
    }
    .nav-links {
      display: flex;
      align-items: center;
      gap: var(--sp-5);
      list-style: none;
    }
    .nav-links a {
      font-family: var(--font-display);
      font-size: 13px;
      font-weight: 500;
      letter-spacing: 0.01em;
      color: var(--muted);
      text-decoration: none;
      transition: color 0.2s;
      position: relative;
    }
    .nav-links a::after {
      content: '';
      position: absolute;
      bottom: -3px;
      left: 0;
      width: 0;
      height: 1px;
      background: var(--red);
      transition: width 0.25s;
    }
    .nav-links a:hover { color: var(--white); }
    .nav-links a:hover::after,
    .nav-links a.active::after { width: 100%; }
    .nav-links a.active { color: var(--white); }
    .nav-toggle {
      display: none;
      flex-direction: column;
      gap: 5px;
      cursor: pointer;
      padding: 8px;
      background: none;
      border: none;
    }
    .nav-toggle span {
      display: block;
      width: 22px;
      height: 1.5px;
      background: var(--silver);
      transition: all 0.3s;
    }
"""

FOOTER_CSS = """
    /* ============================================
   FOOTER
   ============================================ */
    footer {
      background: var(--surface);
      border-top: 1px solid var(--border);
      padding: var(--sp-7) 0 var(--sp-4);
    }
    .footer-grid {
      display: grid;
      grid-template-columns: 32% 68%;
      gap: var(--sp-6);
      margin-bottom: var(--sp-6);
      padding-bottom: var(--sp-6);
      border-bottom: 1px solid var(--border);
    }
    .footer-right {
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: var(--sp-5);
      align-items: start;
    }
    .footer-nav-grid {
      display: grid;
      grid-template-columns: repeat(2, auto);
      gap: 6px 24px;
      list-style: none;
      padding: 0;
      margin: 0;
    }
    .footer-email-link {
      display: inline-flex;
      align-items: center;
      gap: 8px;
      font-family: var(--font-mono);
      font-size: 11px;
      color: var(--ice);
      text-decoration: none;
      letter-spacing: 0.04em;
      word-break: break-all;
    }
    .footer-brand p {
      font-size: 13px;
      color: var(--muted);
      line-height: 1.7;
      margin-top: var(--sp-3);
      margin-bottom: var(--sp-4);
    }
    .footer-socials { display: flex; gap: 8px; }
    .social-btn {
      width: 36px;
      height: 36px;
      background: var(--surface-2);
      border: 1px solid var(--border);
      border-radius: 4px;
      display: flex;
      align-items: center;
      justify-content: center;
      color: var(--muted);
      text-decoration: none;
      font-size: 14px;
      transition: all 0.2s;
    }
    .social-btn:hover {
      background: var(--red-dim);
      border-color: var(--border-hot);
      color: var(--red);
    }
    .footer-col-title {
      font-family: var(--font-display);
      font-size: 13px;
      font-weight: 600;
      color: var(--white);
      margin-bottom: var(--sp-3);
      letter-spacing: -0.01em;
    }
    .footer-links {
      list-style: none;
      display: flex;
      flex-direction: column;
      gap: 10px;
    }
    .footer-links a,
    .footer-nav-grid a {
      font-size: 13px;
      color: var(--muted);
      text-decoration: none;
      transition: color 0.2s, padding-left 0.2s;
      display: flex;
      align-items: center;
      gap: 6px;
    }
    .footer-links a::before,
    .footer-nav-grid a::before {
      content: '→';
      font-size: 11px;
      color: var(--ghost);
      transition: color 0.2s;
    }
    .footer-links a:hover,
    .footer-nav-grid a:hover { color: var(--silver); }
    .footer-links a:hover::before,
    .footer-nav-grid a:hover::before { color: var(--red); }
    .footer-bottom {
      display: flex;
      align-items: center;
      justify-content: space-between;
      flex-wrap: wrap;
      gap: 12px;
    }
    .footer-copy {
      font-family: var(--font-mono);
      font-size: 11px;
      color: var(--muted);
      letter-spacing: 0.04em;
    }
    .footer-legal { display: flex; gap: 24px; }
    .footer-legal a {
      font-family: var(--font-mono);
      font-size: 11px;
      color: var(--muted);
      text-decoration: none;
      letter-spacing: 0.04em;
      transition: color 0.2s;
    }
    .footer-legal a:hover { color: var(--silver); }
    @media (max-width: 1024px) {
      .footer-grid { grid-template-columns: 1fr 1fr; }
      .footer-right { grid-template-columns: 1fr 1fr; }
    }
    @media (max-width: 768px) {
      .footer-grid { grid-template-columns: 1fr; }
      .footer-right { grid-template-columns: 1fr 1fr; }
      .nav-links { display: none; }
      .nav-toggle { display: flex; }
    }
    @media (max-width: 480px) {
      footer { padding: var(--sp-5) 0 var(--sp-3); }
      .footer-right { grid-template-columns: 1fr; }
      .footer-nav-grid { grid-template-columns: 1fr; }
      .footer-bottom { flex-direction: column; align-items: flex-start; gap: 10px; }
      .footer-legal { flex-wrap: wrap; gap: 12px; }
    }
"""

def make_nav(active_page):
    pages = {
        'Home': 'index.html',
        'About': 'about.html',
        'Services': 'services.html',
        'Tools': 'tools.html',
        'Certifications': 'certifications.html',
        'Contact': 'contact.html',
    }
    links = ''
    for name, url in pages.items():
        active = ' class="active"' if url == active_page else ''
        links += f'        <li><a href="{url}"{active}>{name}</a></li>\n'
    return f'''  <nav id="navbar">
    <div class="nav-inner">
      <a href="index.html" class="nav-logo">
        <div class="nav-logo-mark">
          <img src="images/logo.png" alt="Endurance Security Logo">
        </div>
      </a>
      <ul class="nav-links">
{links}      </ul>
      <button class="nav-toggle" id="navToggle" aria-label="Open menu">
        <span></span><span></span><span></span>
      </button>
    </div>
  </nav>'''

FOOTER_HTML = '''  <footer>
    <div class="container">
      <div class="footer-grid">
        <div class="footer-brand">
          <a href="index.html" class="nav-logo" style="display:inline-flex; text-decoration:none;">
            <div class="nav-logo-text">
              <div class="nav-logo-mark">
                <img src="images/logo.png" alt="Endurance Security Logo">
              </div>
            </div>
          </a>
          <p style="color: white;">Independent cybersecurity, data protection, and privacy solutions for organizations
            across public and private sectors. US-based. Business-first.</p>
          <a href="mailto:info@endurancesecurity.com"
            style="display:inline-flex;align-items:center;gap:8px;font-family:var(--font-mono);font-size:11px;color:var(--ice);text-decoration:none;margin-top:4px;letter-spacing:0.04em;">
            <svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"
              stroke-linejoin="round" style="width:14px;height:14px;flex-shrink:0;">
              <rect x="1" y="3" width="14" height="10" rx="2" />
              <path d="M1 5l7 5 7-5" />
            </svg>
            info@endurancesecurity.com
          </a>
          <div class="footer-socials" style="margin-top:12px;">
            <a href="#" class="social-btn" aria-label="Facebook">f</a>
            <a href="#" class="social-btn" aria-label="Twitter">&#120143;</a>
            <a href="#" class="social-btn" aria-label="LinkedIn">in</a>
          </div>
        </div>

        <div class="footer-right">
          <div>
            <div class="footer-col-title">Quick Links</div>
            <ul class="footer-nav-grid">
              <li><a href="index.html">Home</a></li>
              <li><a href="about.html">About</a></li>
              <li><a href="services.html">Services</a></li>
              <li><a href="tools.html">Tools</a></li>
              <li><a href="certifications.html">Certifications</a></li>
              <li><a href="contact.html">Contact</a></li>
            </ul>
          </div>
          <div>
            <div class="footer-col-title">Contact</div>
            <a href="mailto:info@endurancesecurity.com" class="footer-email-link">
              <svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"
                stroke-linejoin="round" style="width:14px;height:14px;flex-shrink:0;">
                <rect x="1" y="3" width="14" height="10" rx="2" />
                <path d="M1 5l7 5 7-5" />
              </svg>
              info@endurancesecurity.com
            </a>
          </div>
        </div>

      </div>

      <div class="footer-bottom">
        <div class="footer-copy">
          &copy; 2026 Endurance Security, LLC. All rights reserved. &middot; United States
        </div>
        <div class="footer-legal">
          <a href="#">Privacy Policy</a>
          <a href="#">Terms of Service</a>
          <a href="#">Cookie Settings</a>
        </div>
      </div>
    </div>
  </footer>'''

NAV_SCROLL_JS = '''  <script>
    const navbar = document.getElementById('navbar');
    window.addEventListener('scroll', () => {
      navbar.classList.toggle('scrolled', window.scrollY > 20);
    });
    document.getElementById('navToggle').addEventListener('click', () => {
      document.querySelector('.nav-links').classList.toggle('open');
    });
  </script>'''

pages = {
    'about.html': 'about.html',
    'services.html': 'services.html',
    'tools.html': 'tools.html',
    'certifications.html': 'certifications.html',
    'contact.html': 'contact.html',
}

import sys
sys.stdout.reconfigure(encoding='utf-8')

for filename, active in pages.items():
    with open(filename, 'r', encoding='utf-8') as f:
        content = f.read()

    # Replace nav block
    content = re.sub(r'<nav[\s\S]*?</nav>', make_nav(active), content, count=1)

    # Replace footer block
    content = re.sub(r'<footer[\s\S]*?</footer>', FOOTER_HTML, content, count=1)

    # Replace old nav CSS (between nav and body/page section)
    content = re.sub(
        r'nav \{[\s\S]*?\.nav-cta a:hover \{ opacity: 0\.85; \}\s*',
        NAV_CSS,
        content
    )

    # Replace old footer CSS
    content = re.sub(
        r'footer \{[\s\S]*?\.footer-copy \{[\s\S]*?\}',
        FOOTER_CSS,
        content,
        count=1
    )

    # Remove old @media rules that reference nav/footer if duplicated
    # Add scroll JS before </body> if not present
    if 'navToggle' not in content or 'scrolled' not in content:
        content = content.replace('</body>', NAV_SCROLL_JS + '\n</body>')

    # Add padding-top to page-hero to account for fixed nav
    content = content.replace(
        '.page-hero {',
        '.page-hero { padding-top: calc(var(--sp-7) + 72px);',
        1
    )
    # Avoid double padding if already fixed
    content = content.replace(
        '.page-hero { padding-top: calc(var(--sp-7) + 72px); padding-top: calc(var(--sp-7) + 72px);',
        '.page-hero { padding-top: calc(var(--sp-7) + 72px);'
    )

    with open(filename, 'w', encoding='utf-8') as f:
        f.write(content)

    print(f'Updated: {filename}')

print('All pages updated.')
