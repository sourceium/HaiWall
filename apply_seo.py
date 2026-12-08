#!/usr/bin/env python3
"""Usage: python3 apply_seo.py index.html
Adds full SEO to HaiWall's index.html. Your CSS and JS stay as they are.
A backup is saved as index.html.bak. Every edit must match exactly once or nothing is written."""
import re, sys

SITE = "https://haiwall.vercel.app"
TITLE = "HaiWall – Free HD & 4K Wallpapers for Mobile & Desktop"
DESC = ("Download free premium HD & 4K wallpapers for mobile and desktop. "
        "Browse aesthetic backgrounds by category, save favorites and download in one tap on HaiWall.")
esc = lambda s: s.replace("&", "&amp;")

HEAD = f'''<!-- --- SEO METADATA --- -->
    <title>{esc(TITLE)}</title>
    <meta name="description" content="{esc(DESC)}">
    <meta name="keywords" content="Wallpapers, 4K Wallpapers, HD Wallpapers, Aesthetic Backgrounds, Mobile Wallpapers, Desktop Wallpapers, Free Wallpapers, Phone Backgrounds, HaiWall, Haldarai, Sourceium">
    <meta name="author" content="Haldarai">
    <meta name="application-name" content="HaiWall">
    <meta name="rating" content="general">
    <meta name="referrer" content="origin-when-cross-origin">
    <meta name="format-detection" content="telephone=no">
    <meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1">
    <meta name="googlebot" content="index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1">
    <meta name="bingbot" content="index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1">
    <link rel="canonical" href="{SITE}/">
    <link rel="alternate" hreflang="en" href="{SITE}/">
    <link rel="alternate" hreflang="x-default" href="{SITE}/">

    <!-- Open Graph (Facebook, WhatsApp, Telegram, LinkedIn, Discord, Slack, iMessage) -->
    <meta property="og:type" content="website">
    <meta property="og:site_name" content="HaiWall">
    <meta property="og:locale" content="en_US">
    <meta property="og:url" content="{SITE}/">
    <meta property="og:title" content="{esc(TITLE)}">
    <meta property="og:description" content="{esc(DESC)}">
    <meta property="og:image" content="{SITE}/banner.png">
    <meta property="og:image:secure_url" content="{SITE}/banner.png">
    <meta property="og:image:type" content="image/png">
    <meta property="og:image:width" content="1200">
    <meta property="og:image:height" content="630">
    <meta property="og:image:alt" content="HaiWall by Haldarai: free premium HD and 4K wallpapers shown on three phone screens">

    <!-- Twitter / X -->
    <meta name="twitter:card" content="summary_large_image">
    <meta name="twitter:title" content="{esc(TITLE)}">
    <meta name="twitter:description" content="{esc(DESC)}">
    <meta name="twitter:image" content="{SITE}/banner.png">
    <meta name="twitter:image:alt" content="HaiWall by Haldarai: free premium HD and 4K wallpapers shown on three phone screens">

    <!-- Icons and app metadata: /icon.png is the only site icon -->
    <link rel="icon" type="image/png" href="/icon.png">
    <link rel="shortcut icon" href="/icon.png">
    <link rel="apple-touch-icon" href="/icon.png">
    <link rel="manifest" href="/manifest.webmanifest">
    <link rel="sitemap" type="application/xml" href="/sitemap.xml">
    <meta name="mobile-web-app-capable" content="yes">
    <meta name="apple-mobile-web-app-capable" content="yes">
    <meta name="apple-mobile-web-app-title" content="HaiWall">
    <meta name="apple-mobile-web-app-status-bar-style" content="default">
    <meta name="msapplication-TileImage" content="/icon.png">
    <meta name="msapplication-TileColor" content="#FEF08A">

    <!-- Search engine verification: uncomment and paste your codes
    <meta name="google-site-verification" content="YOUR_CODE">
    <meta name="msvalidate.01" content="YOUR_CODE">
    <meta name="yandex-verification" content="YOUR_CODE">
    <meta name="naver-site-verification" content="YOUR_CODE">
    <meta name="baidu-site-verification" content="YOUR_CODE">
    -->

    <!-- Faster first load -->
    <link rel="preconnect" href="https://firestore.googleapis.com" crossorigin>
    <link rel="dns-prefetch" href="https://www.gstatic.com">
    <noscript><style>#splash-screen{{display:none}}</style></noscript>

    <!-- Structured data -->
    <script type="application/ld+json">
    {{
      "@context": "https://schema.org",
      "@graph": [
        {{
          "@type": "Organization",
          "@id": "{SITE}/#organization",
          "name": "Haldarai",
          "url": "{SITE}/",
          "logo": {{ "@type": "ImageObject", "url": "{SITE}/icon.png" }}
        }},
        {{
          "@type": "WebSite",
          "@id": "{SITE}/#website",
          "url": "{SITE}/",
          "name": "HaiWall",
          "alternateName": ["Hai Wall", "HaiWall Wallpapers"],
          "description": "{DESC.replace('"', "'")}",
          "inLanguage": "en",
          "publisher": {{ "@id": "{SITE}/#organization" }}
        }},
        {{
          "@type": "CollectionPage",
          "@id": "{SITE}/#webpage",
          "url": "{SITE}/",
          "name": "{TITLE}",
          "isPartOf": {{ "@id": "{SITE}/#website" }},
          "about": "Premium HD and 4K wallpapers for mobile and desktop",
          "primaryImageOfPage": {{ "@type": "ImageObject", "url": "{SITE}/banner.png", "width": 1200, "height": 630 }},
          "inLanguage": "en"
        }},
        {{
          "@type": "WebApplication",
          "name": "HaiWall",
          "url": "{SITE}/",
          "applicationCategory": "MultimediaApplication",
          "operatingSystem": "Any",
          "image": "{SITE}/banner.png",
          "publisher": {{ "@id": "{SITE}/#organization" }},
          "offers": {{ "@type": "Offer", "price": "0", "priceCurrency": "USD" }}
        }}
      ]
    }}
    </script>'''

CSS = """.sr-only { position: absolute; width: 1px; height: 1px; margin: -1px; padding: 0; overflow: hidden; clip: rect(0,0,0,0); white-space: nowrap; border: 0; }
        img.brand-icon { object-fit: contain; display: block; }
        .site-footer { max-width: 900px; margin: 0 auto; padding: 10px 20px calc(30px + env(safe-area-inset-bottom, 0px)); text-align: center; font-size: 13px; font-weight: 700; line-height: 1.7; opacity: 0.75; }

        /* --- SPLASH --- */"""

SCHEMA_JS = """// --- SEO: lists loaded wallpapers as ImageObjects for search engines ---
        function updateImageSchema() {
            try {
                let el = $('ld-images');
                if (!el) { el = document.createElement('script'); el.type = 'application/ld+json'; el.id = 'ld-images'; document.head.appendChild(el); }
                el.textContent = JSON.stringify({
                    '@context': 'https://schema.org', '@type': 'ItemList', name: 'HaiWall wallpapers',
                    itemListElement: allWallpapers.slice(0, 30).map((w, i) => ({
                        '@type': 'ListItem', position: i + 1,
                        item: {
                            '@type': 'ImageObject', contentUrl: w.url,
                            name: (w.title && String(w.title)) || ((w.category || 'Wallpaper') + ' wallpaper'),
                            creator: { '@type': 'Organization', name: 'Haldarai' }
                        }
                    }))
                });
            } catch (e) {}
        }

        // --- FIREBASE ---"""

FOOTER = """</main>

    <footer class="site-footer">
        <p><strong>HaiWall</strong> by Haldarai: free premium HD &amp; 4K wallpapers for mobile and desktop. Browse aesthetic backgrounds by category, save your favorites and download them in one tap.</p>
        <p>© 2026 Haldarai</p>
    </footer>
    <noscript><p style="padding:24px;text-align:center;font-weight:800">HaiWall needs JavaScript to browse and download wallpapers. Enable JavaScript and reload.</p></noscript>"""

EDITS = [  # (exact old text, new text)
    ('<span class="material-symbols-rounded brand-icon" style="font-size: 40px;">emergency</span>',
     '<img class="brand-icon" src="/icon.png" alt="" width="40" height="40" style="width:40px;height:40px">'),
    ('<span class="material-symbols-rounded brand-icon" style="font-size: 20px;">emergency</span>',
     '<img class="brand-icon" src="/icon.png" alt="" width="20" height="20" style="width:20px;height:20px">'),
    ('/* --- SPLASH --- */', CSS),
    ('<main class="content-area">',
     '<main class="content-area">\n        <h1 class="sr-only">HaiWall – Free Premium HD &amp; 4K Wallpapers for Mobile &amp; Desktop</h1>'),
    ('<div class="category-scroll" id="categoryBar"></div>',
     '<nav class="category-scroll" id="categoryBar" aria-label="Wallpaper categories"></nav>'),
    ('<div class="wall-grid" id="wallGrid"></div>',
     '<section class="wall-grid" id="wallGrid" aria-label="Wallpapers"></section>'),
    ('</main>', FOOTER),
    ("img.alt = '';",
     "img.alt = ((w.title && String(w.title)) || ((w.category || 'Wallpaper') + ' wallpaper')) + ' – HaiWall';"),
    ('// --- FIREBASE ---', SCHEMA_JS),
    ('allWallpapers = list;', 'allWallpapers = list;\n                    updateImageSchema();'),
]

def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    path = sys.argv[1]
    with open(path, encoding="utf-8", newline="") as f:
        src = f.read().replace("\r\n", "\n")
    if "ld-images" in src:
        sys.exit("SEO already applied to this file.")

    # 1. viewport: remove the zoom lock (accessibility + Lighthouse), keep notch support
    src, n = re.subn(r'<meta name="viewport"[^>]*>',
                     '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">', src)
    if n != 1: sys.exit("Could not find the viewport meta tag. Nothing written.")

    # 2. replace the old SEO + favicon block
    src, n = re.subn(r'<!-- --- SEO METADATA --- -->.*?<link rel="apple-touch-icon" href="icon\.png">',
                     lambda m: HEAD, src, flags=re.S)
    if n != 1: sys.exit("Could not find the SEO METADATA block. Nothing written.")

    # 3. body, CSS and JS edits
    for old, new in EDITS:
        if src.count(old) != 1:
            sys.exit(f"Expected exactly one match for: {old[:60]!r} (found {src.count(old)}). Nothing written.")
        src = src.replace(old, new)

    with open(path + ".bak", "w", encoding="utf-8", newline="") as f:
        f.write(open(path, encoding="utf-8", newline="").read())
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(src)
    print("Done. SEO applied to", path, "(backup:", path + ".bak)")

if __name__ == "__main__":
    main()
