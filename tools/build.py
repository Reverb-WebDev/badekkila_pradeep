"""Regenerate the checked-in HTML after editing catalogue copy or listings."""
from html import escape
import json
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parents[1]
ORIGIN = "https://badekkilapradeep.com"
NAME = "Badekkila Pradeep"
INTRO = "I’m Badekkila Pradeep, a Kannada voice artist, actor, anchor, writer and radio jockey. I’ve worked in media for about two decades."
STUDIO_SITE = "https://wereverb.com/"
STUDIO_TITLE = "Stories in your audience’s language."
STUDIO_DESCRIPTION = ("REVERB inc. is a Bengaluru-based language and content studio founded by Badekkila Pradeep. "
                      "The team works with native-language artists on voice-over, dubbing, translation, subtitling and localization.")
NAV = [("/voices/", "Voices"), ("/studio/", "Studio"), ("/journal/", "Journal")]
USES = {"ads": "Ads", "documentary": "Documentary", "announcements": "Announcements",
        "characters": "Characters", "show-promos": "Show promos"}
LANGUAGES = {
    "kannada": ("Kannada", "ಕನ್ನಡ", "kn"),
    "english": ("English", "English", "en"),
    "hindi": ("Hindi", "हिन्दी", "hi"),
    "tamil": ("Tamil", "தமிழ்", "ta"),
    "telugu": ("Telugu", "తెలుగు", "te"),
    "tulu": ("Tulu", "", "tcy"),
}
FILTERS = {slug: ("language", detail[0]) for slug, detail in LANGUAGES.items()}
FILTERS.update({slug: ("use", label) for slug, label in USES.items()})
MEDIA = ROOT / "assets" / "uploads"
BOOKING_EMAIL = "badekkilaofficial@gmail.com"
YOUTUBE = "https://www.youtube.com/@badekkila.pradeep"
INSTAGRAM = "https://www.instagram.com/badekkila.pradeep/"
YOUTUBE_ICON = '<svg viewBox="0 0 64 64" aria-hidden="true"><rect x="5" y="13" width="54" height="38" rx="11" fill="currentColor"/><path d="M27 23v18l15-9Z" fill="var(--paper)"/></svg>'
INSTAGRAM_ICON = '<svg viewBox="0 0 64 64" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="4"><rect x="9" y="9" width="46" height="46" rx="13"/><circle cx="32" cy="32" r="10"/><circle cx="45" cy="19" r="2" fill="currentColor" stroke="none"/></svg>'
AVAILABILITY = ""  # Set only to an owner-approved line.
PRIMARY_NAV = [("/", "Home"), ("/voices/", "Voices"), ("/#work", "Explore Work"),
               ("/#interviews", "Interviews")]
ARROW = '<svg class="cta-arrow" viewBox="0 0 16 16" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M4 12 12 4M4 4h8v8"/></svg>'
VOICES = []  # Entries use slug, title, blurb, specs and media. Specs may include language, tone, use and length.
ROLES = []
SHOWS = []
FEATURES = [
    {
        "image": ("field-studio.webp", "Pradeep at a recording desk with a microphone and headphones", 640, 426),
        "caption": "In the recording studio", "label": "Voice-over", "route": "/voices/", "cta": "Explore voice work",
        "title": "The voice behind Bigg Boss Kannada",
        "blurb": "The Times of India profiles Pradeep’s work as the voice of the Kannada reality show.",
        "publisher": "The Times of India", "date": "2019-09-07", "published": "7 September 2019",
        "href": "https://timesofindia.indiatimes.com/tv/news/kannada/revealed-badekilla-pradeep-is-the-man-behind-the-voice-of-bigg-boss-kannada/articleshow/71020257.cms",
    },
    {
        "image": ("field-screen.webp", "Pradeep in a white jacket posing beside a woman in a blue and purple sari", 560, 840),
        "caption": "From the acting portfolio", "label": "Acting", "route": "/stage-screen/", "cta": "Explore acting",
        "title": "From television to the big screen",
        "blurb": "Pradeep talks about moving from serials to his first lead film role.",
        "publisher": "The Times of India", "date": "2015-01-19", "published": "19 January 2015",
        "href": "https://timesofindia.indiatimes.com/entertainment/kannada/movies/news/tv-actor-pradeep-on-his-big-screen-debut/articleshow/45930212.cms",
    },
    {
        "image": ("field-stage.webp", "Pradeep holding a microphone in front of a screen with musical notes", 720, 483),
        "caption": "On stage with a microphone", "label": "On Stage",
        "title": "With a live audience", "route": "/on-air/", "cta": "Explore hosting and radio",
        "blurb": "From anchoring and show hosting to radio and podcasts, Pradeep’s work extends beyond the recording booth.",
        "href": "/gallery/",
    },
]
WAVE = '<svg class="wave" viewBox="0 0 360 40" fill="none" aria-hidden="true"><path d="M0 20h113l8-4 7 9 9-14 8 20 9-27 9 33 9-28 9 18 9-11 9 6 8-2h153" stroke="currentColor" vector-effect="non-scaling-stroke"/></svg>'
PERSON = {"@type": "Person", "@id": ORIGIN + "/#pradeep", "name": NAME, "jobTitle": "Kannada voice artist",
          "description": "Kannada voice artist, actor, anchor and writer.", "url": ORIGIN + "/",
          "image": ORIGIN + "/assets/img/portrait.jpg",
          "alternateName": ["Badekkila", "Badekila", "Pradeep Badekkila", "ಬಡೆಕ್ಕಿಲ ಪ್ರದೀಪ್"],
          "sameAs": [YOUTUBE, INSTAGRAM]}
PAGES = {}


def placeholder(label):
    return f'<p class="placeholder">[PLACEHOLDER: {escape(label)}]</p>'


def link(path, label, cls=""):
    suffix = ARROW if cls == "button signal" else ""
    rel = ' rel="noopener"' if path.startswith("https://") else ""
    return f'<a class="{cls}" href="{escape(path, quote=True)}"{rel}>{escape(label)}{suffix}</a>'


def image(src, alt, width, height):
    url = src if src.startswith("/") else f"/assets/img/{src}"
    size = f' width="{width}" height="{height}"' if width and height else ""
    return f'<img src="{escape(url, quote=True)}"{size} alt="{escape(alt, quote=True)}" loading="lazy" decoding="async">'


def download_link(src, label, title):
    url = src if src.startswith("/") else f"/assets/img/{src}"
    return (f'<a class="media-download" href="{escape(url, quote=True)}" download '
            f'aria-label="{escape(f"{label}: {title}", quote=True)}">{escape(label)}</a>')


def media_url(path):
    return "/" + quote(path.relative_to(ROOT).as_posix())


def uploads(folder, extensions):
    return sorted((file for file in folder.iterdir()
                   if file.is_file() and not file.name.startswith(".") and file.suffix.lower() in extensions),
                  key=lambda file: file.name.casefold()) if folder.is_dir() else []


def uploaded_photos(section):
    return [(media_url(file), file.stem.replace("-", " ").replace("_", " "), None, None)
            for file in uploads(MEDIA / "photos" / section, {".jpg", ".jpeg", ".png", ".webp", ".avif"})]


def portrait():
    custom = uploaded_photos("hero")
    if custom:
        src, alt, _, _ = custom[0]
        return f'<picture class="portrait portrait-cutout"><img src="{src}" alt="{escape(alt, quote=True)}" decoding="async" fetchpriority="high"></picture>'
    return '''<picture class="portrait portrait-cutout">
      <source type="image/webp" srcset="/assets/img/hero-portrait-cutout-480.webp 480w, /assets/img/hero-portrait-cutout-960.webp 960w" sizes="(min-width: 1280px) 540px, (min-width: 760px) 45vw, 92vw">
      <img src="/assets/img/hero-portrait-cutout-960.webp" width="960" height="1440" alt="Badekkila Pradeep holding a studio microphone" decoding="async" fetchpriority="high">
    </picture>'''


def booking(title=""):
    if BOOKING_EMAIL:
        from urllib.parse import quote
        subject = quote(f"Booking enquiry: {title}" if title else "Booking enquiry")
        return link(f"mailto:{BOOKING_EMAIL}?subject={subject}", "Book this voice" if title else BOOKING_EMAIL, "button signal")
    return link("/book/", "Booking details", "button signal")


def cards(items, shelf=False):
    return f'<ul class="cards{" shelf" if shelf else ""}">' + "".join(f"<li>{card(item)}</li>" for item in items) + "</ul>"


def card(item):
    slug = item.get("slug")
    kind = item.get("type", "voice")
    href = f"/voices/{slug}/" if kind == "voice" and slug else item.get("href")
    title = escape(item["title"])
    title = link(href, item["title"]) if href else title
    action = ""
    if kind == "voice" and item.get("media"):
        action = (f'<a class="play" href="{href}" data-play="{escape(item["media"], quote=True)}" '
                  f'data-title="{escape(item["title"], quote=True)}">Hear it</a>')
    elif kind == "voice" and slug:
        action = link(href, "Demo details", "play")
    badge = f'<span class="badge">{escape(item["badge"])}</span>' if item.get("badge") else ""
    specs = [escape(value) for key, value in item.get("specs", {}).items() if key != "length"][:3]
    chips = "".join(f"<li>{value}</li>" for value in specs)
    cover = item.get("cover", WAVE)
    blurb = escape(item.get("blurb", ""))
    caption = " · ".join(escape(value) for value in (item.get("specs", {}).get("length"), item.get("credit")) if value)
    return (f'<article class="card"><div class="cover">{cover}{action}{badge}</div>'
            f'<div class="card-copy"><h3>{title}</h3>'
            + (f'<ul class="spec-chips">{chips}</ul>' if chips else "")
            + (f'<p>{blurb}</p>' if blurb else "")
            + (f'<p class="specs">{caption}</p>' if caption else "")
            + (download_link(item["media"], "Download MP3", item["title"]) if kind == "voice" and item.get("media") else "")
            + (link(item["enrol"], "Enrol", "button") if item.get("enrol") else "")
            + "</div></article>")


def section(title, body, href=None, label="See all"):
    more = link(href, label, "more") if href else ""
    heading = f"section-{voice_slug(title)}"
    return f'<section class="wrap section" aria-labelledby="{heading}"><div class="section-head"><h2 id="{heading}">{escape(title)}</h2>{more}</div>{body}</section>'


def filters(active=None, fields=("language", "use", "tone")):
    groups = []
    for field in fields:
        chips = []
        for slug, (group, label) in FILTERS.items():
            if group == field:
                current = ' aria-current="page"' if slug == active else ""
                chips.append(f'<a class="chip" href="/voices/{slug}/"{current}>{escape(label)}</a>')
        if chips:
            groups.append(f'<div><strong>{field.title()}</strong>{"".join(chips)}</div>')
    reset = link("/voices/", "Clear filter", "chip reset") if active else ""
    return f'<nav class="filters" aria-label="Find a voice">{"".join(groups)}{reset}</nav>'


def voice_slug(text):
    return "-".join(part for part in "".join(c.lower() if c.isalnum() else " " for c in text).split())


def values_for(field):
    return sorted({item["specs"][field] for item in VOICES if item["specs"].get(field)})


def load_voice_uploads():
    audio = MEDIA / "voice-samples"
    if not audio.is_dir():
        return
    catalogue = audio / "catalogue.json"
    details = json.loads(catalogue.read_text(encoding="utf-8")) if catalogue.is_file() else {}
    used_slugs = {item["slug"] for item in VOICES}
    for folder in sorted(audio.iterdir()):
        if not folder.is_dir() or folder.name.startswith("."):
            continue
        slug = voice_slug(folder.name)
        if not slug:
            continue
        language = LANGUAGES.get(slug, (folder.name.replace("-", " ").title(),))[0]
        for file in uploads(folder, {".mp3"}):
            sample_details = details.get(file.relative_to(audio).as_posix(), {})
            filename_title = file.stem.replace("_", " ").replace("-", " ").strip() or "Voice sample"
            title = sample_details.get("title", filename_title)
            base = f"sample-{slug}-{voice_slug(filename_title) or 'clip'}"
            listing = base
            suffix = 2
            while listing in used_slugs or listing in FILTERS:
                listing = f"{base}-{suffix}"
                suffix += 1
            used_slugs.add(listing)
            sample_language = sample_details.get("language", language)
            specs = {"language": sample_language} if sample_language else {}
            if sample_details.get("use"):
                specs["use"] = sample_details["use"]
            VOICES.append({"slug": listing, "title": title,
                           "blurb": sample_details.get("description", f"{sample_language} voice sample." if sample_language else "Voice-over sample."),
                           "specs": specs, "media": media_url(file)})


load_voice_uploads()

for field in ("language", "tone"):
    for value in values_for(field):
        FILTERS.setdefault(voice_slug(value), (field, value))


def page(path, title, description, body, *, kind=None, schema=(), index=True):
    data = list(schema)
    url = ORIGIN + path
    if kind:
        data.append({"@type": kind, "name": title, "url": url, "description": description})
    if path not in ("/", "/404.html"):
        crumbs = [("/", "Home")]
        if path.count("/") > 2:
            crumbs.append(("/voices/", "Voices"))
        crumbs.append((path, title))
        data.append({"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": pos, "name": name, "item": ORIGIN + route}
            for pos, (route, name) in enumerate(crumbs, 1)
        ]})
    elif path == "/404.html":
        data.append({"@type": "WebPage", "name": title, "url": url})
    long_title = f"{title} | {NAME}"
    current = ' aria-current="page"' if path == "/book/" else ""
    nav_items = []
    for route, label in PRIMARY_NAV:
        active = path == "/" if route == "/" else "#" not in route and path.startswith(route)
        current_page = ' aria-current="page"' if active else ""
        nav_items.append(f'<a href="{route}"{current_page}>{escape(label)}</a>')
    nav = "".join(nav_items)
    footer_nav = "".join(link(route, label) for route, label in [*NAV, ("/about/", "About"), ("/gallery/", "Gallery"), ("/book/", "Book")])
    robots = "" if index else '<meta name="robots" content="noindex">'
    schema_html = json.dumps({"@context": "https://schema.org", "@graph": data}, ensure_ascii=False).replace("<", "\\u003c")
    PAGES[path] = index
    dest = ROOT / (path.lstrip("/") + ("index.html" if path.endswith("/") else ""))
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(f'''<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="theme-color" content="#FAF7EF">
  <title>{escape(long_title)}</title>
  <meta name="description" content="{escape(description, quote=True)}">
  <link rel="canonical" href="{url}">
  <meta property="og:type" content="website">
  <meta property="og:title" content="{escape(long_title, quote=True)}">
  <meta property="og:description" content="{escape(description, quote=True)}">
  <meta property="og:url" content="{url}">
  <meta property="og:image" content="{ORIGIN}/assets/img/share.jpg">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:image:alt" content="Portrait of Badekkila Pradeep in a navy suit">
  <meta name="twitter:card" content="summary_large_image">
{robots}
  <link rel="icon" href="/assets/img/bp-favicon.png" sizes="512x512" type="image/png">
  <link rel="manifest" href="/site.webmanifest">
  <link rel="stylesheet" href="/assets/css/style.css?v=25">
  <script src="/assets/js/main.js" defer></script>
  <script type="application/ld+json">{schema_html}</script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="top">
  <div class="wrap bar">
    <a class="brand" href="/" aria-label="{NAME}, home"><img src="/assets/img/bp-logo-white.webp" width="320" height="400" alt=""></a>
    <button type="button" class="menu" aria-controls="site-nav" aria-expanded="false" hidden>Menu</button>
    <nav id="site-nav" aria-label="Primary">{nav}</nav>
    <a class="button signal book" href="/book/"{current}>Book</a>
  </div>
</header>
<main id="main" tabindex="-1">{body}</main>
<footer class="wrap footer">
  <div>
    <a class="footer-brand" href="/">{image("bp-logo-white.webp", "", 320, 400)}<span>{NAME}</span></a>
{booking() if BOOKING_EMAIL else ""}
  </div>
  <nav aria-label="Footer">{footer_nav}</nav>
  <small>© 2026 {NAME}</small>
</footer>
<div class="mini" hidden>
  <div class="wrap mini-inner">
    <span class="mini-title" aria-live="polite"></span>
    <button type="button" class="button mini-toggle">Play</button>
    <audio controls preload="none" aria-label="Current voice demo"></audio>
    <a class="media-download mini-download" download>Download MP3</a>
    <button type="button" class="mini-close">Close player</button>
  </div>
</div>
</body>
</html>
''', encoding="utf-8")


def inner(title, body):
    return f'<div class="wrap inner"><h1>{escape(title)}</h1>{body}</div>'


def demo_page(item, index=True):
    title = item["title"]
    specs = "".join(f'<dt>{escape(key.title())}</dt><dd>{escape(value)}</dd>' for key, value in item.get("specs", {}).items())
    media = item.get("media")
    player = ('<audio controls preload="none" aria-label="Voice demo" src="' + escape(media, quote=True) + '"></audio>') if media else placeholder("MP3 recording")
    if media:
        player += download_link(media, "Download MP3", title)
    schema = ()
    if media:
        schema = ({"@type": "AudioObject", "name": title, "contentUrl": ORIGIN + media,
                   "description": item["blurb"], "encodingFormat": "audio/mpeg"},)
        if item.get("duration"):
            schema[0]["duration"] = item["duration"]
    related = [other for other in VOICES if other is not item and any(
        item.get("specs", {}).get(key) and other["specs"].get(key) == item["specs"][key]
        for key in ("language", "use"))][:6]
    transcript = ""
    if item.get("transcript") or not media:
        transcript_copy = f'<p>{escape(item["transcript"])}</p>' if item.get("transcript") else placeholder("transcript or description")
        transcript = f'<section class="transcript"><h2>Transcript</h2>{transcript_copy}</section>'
    body = (f'<div class="wrap inner listing"><div><div class="cover">{item.get("cover", WAVE)}</div>{player}</div>'
            f'<div><a href="/voices/">All voices</a><h1>{escape(title)}</h1>'
            + (f'<span class="badge">{escape(item["badge"])}</span>' if item.get("badge") else "")
            + f'<p>{escape(item["blurb"])}</p>'
            + (f'<dl class="details">{specs}</dl>' if specs else placeholder("language, tone, use and length"))
            + (booking(title) if media else booking())
            + f'</div>{transcript}</div>')
    if related:
        body += section("More like this", cards(related, True))
    page(f'/voices/{item["slug"]}/', title, item["blurb"], body, schema=schema, index=index)


def work_photo(feature):
    return (f'<figure class="work-photo"><div class="story-image">{image(*feature["image"])}</div>'
            f'<figcaption>{escape(feature["caption"])} {download_link(feature["image"][0], "Download photo", feature["caption"])}</figcaption></figure>')


def media_strip(strip_id, label, slides, css_class="", *, auto_scroll=True):
    scrolling = " data-auto-scroll" if auto_scroll else ""
    return f'''<div class="media-reel">
      <div class="gallery-controls" hidden>
        <button class="button gallery-previous" type="button" aria-controls="{strip_id}">Previous</button>
        <button class="button gallery-next" type="button" aria-controls="{strip_id}">Next</button>
        <button class="button gallery-toggle" type="button" aria-controls="{strip_id}">Pause scrolling</button>
      </div>
      <div class="gallery-grid {css_class}" id="{strip_id}" data-media-strip{scrolling} tabindex="0"
           role="region" aria-label="{escape(label, quote=True)}">{slides}</div>
    </div>'''


def reel_photo(photo, caption):
    return (f'<figure><div class="story-image">{image(*photo)}</div>'
            f'<figcaption>{escape(caption)} {download_link(photo[0], "Download photo", caption)}</figcaption></figure>')


def sample_play_link(media, title, href):
    label = escape(title, quote=True)
    return f'''<a class="home-voice-play" href="{escape(href, quote=True)}" data-play="{escape(media, quote=True)}"
             data-title="{label}" aria-label="Play {label}">
            <svg viewBox="0 0 24 24" aria-hidden="true">
              <path class="sample-play-icon" d="M8 5v14l11-7z"/>
              <path class="sample-pause-icon" d="M7 5h4v14H7zM14 5h4v14h-4z"/>
            </svg>
          </a>'''


def voice_sample_row(item, *, heading="h4"):
    path = f'/voices/{item["slug"]}/'
    language = item["specs"].get("language")
    language_label = f'<span class="home-voice-language">{escape(language)}</span>' if language else ""
    return f'''<article class="home-voice-sample">
          {sample_play_link(item["media"], item["title"], path)}
          <div>{language_label}
            <{heading}>{link(path, item["title"])}</{heading}><p>{escape(item["blurb"])}</p>
            {download_link(item["media"], "Download MP3", item["title"])}
          </div>
        </article>'''


def voice_credit_sample(media, title, source):
    return f'''<div class="voice-credit-sample">
              {sample_play_link(media, title, media)}
              <div><strong>{escape(title)}</strong><p>{escape(source)}</p></div>
              {download_link(media, "Download MP3", title)}
            </div>'''


def catalogue_samples(items, *, heading):
    slides = "".join(voice_sample_row(item, heading=heading) if item.get("media") else card(item) for item in items)
    return f'<div class="voice-catalogue-samples">{slides}</div>'


def portfolio_video_card(folder, slug, title, description, *, heading_tag="h4"):
    asset = f"/assets/uploads/videos/{folder}/{slug}"
    heading = f"{folder}-{slug}-title"
    return f'''<article class="ad-card" id="{folder}-{slug}" aria-labelledby="{heading}">
            <video controls playsinline preload="none" poster="{asset}.webp" aria-labelledby="{heading}">
              <source src="{asset}.mp4" type="video/mp4">
              {link(f"{asset}.mp4", f"Watch {title}")}
            </video>
            <div class="ad-copy"><{heading_tag} id="{heading}">{escape(title)}</{heading_tag}><p>{escape(description)}</p>
              {download_link(f"{asset}.mp4", "Download MP4", title)}</div>
          </article>'''


def ads_section():
    ads = (
        ("bru", "BRU", "A coffee commercial built around a conversation at home."),
        ("redbus", "redBus Red Deals", "A Telugu commercial for redBus’s Red Deals, set on a bus."),
        ("colgate", "Colgate", "A Tamil commercial about a family giving a young girl the confidence to smile."),
        ("grt-jewellers", "GRT Jewellers", "The Tamil “Diamonds Are an Emotion” commercial."),
        ("honda", "Honda", "A Honda commercial featuring its staff, motorcycles, and a young visitor."),
    )
    slides = "".join(portfolio_video_card("ads", *ad) for ad in ads)
    strip = media_strip("ads-strip", "Commercials", slides, "ad-grid", auto_scroll=False)
    return f'''<section class="work-reel" id="ads" aria-labelledby="ads-title">
          <h3 id="ads-title">Ads</h3>
          {strip}
          <div class="home-voice-links">{link("/voices/ads/", "Hear ad voice samples", "more")}</div>
        </section>'''


def tv_promos_section():
    promos = (
        ("colors-kannada-bbk", "Colors Kannada BBK Promo", "A Colors Kannada promo for Bigg Boss Kannada Season 13."),
        ("colors-kannada-muddhu-sose", "Colors Kannada Serial Promo", "A Colors Kannada promo for Muddhu Sose."),
    )
    slides = "".join(portfolio_video_card("tv-promos", *promo) for promo in promos)
    slides += portfolio_video_card(
        "voice-credits", "tv9-kannada", "TV9 Kannada Voice-over",
        "A TV9 Kannada video featuring Pradeep’s voice-over.",
    )
    strip = media_strip("tv-channel-promos-strip", "TV channel promo videos", slides, "ad-grid", auto_scroll=False)
    return f'''<section class="work-reel" id="tv-channel-promos" aria-labelledby="tv-channel-promos-title">
          <h3 id="tv-channel-promos-title">TV Channel Promos &amp; More</h3>
          {strip}
          <p class="story-source">Official voice of Colors Kannada</p>
        </section>'''


def interview_cards(*, heading_tag):
    folder = MEDIA / "videos" / "interviews"
    catalogue = folder / "catalogue.json"
    if not catalogue.is_file():
        return ""
    slides = []
    for item in json.loads(catalogue.read_text(encoding="utf-8")):
        slug, title, description = item["slug"], item["title"], item["description"]
        if item["format"] == "mp3":
            asset = media_url(folder / f"{slug}.mp3")
            heading = f"interview-{slug}-title"
            slides.append(f'''<article class="ad-card interview-audio" aria-labelledby="{heading}">
              <div class="ad-copy"><{heading_tag} id="{heading}">{escape(title)}</{heading_tag}><p>{escape(description)}</p>
                <audio controls preload="none" src="{asset}" aria-labelledby="{heading}"></audio>
                {download_link(asset, "Download MP3", title)}</div>
            </article>''')
        else:
            slides.append(portfolio_video_card("interviews", slug, title, description, heading_tag=heading_tag))
    return "".join(slides)


def interviews_section():
    slides = interview_cards(heading_tag="h4")
    if not slides:
        return ""
    strip = media_strip("interviews-strip", "Interview recordings", slides, "ad-grid", auto_scroll=False)
    return f'''<section class="work-reel" id="interviews" aria-labelledby="interviews-title">
          <div class="section-head"><h3 id="interviews-title">Interviews</h3>{link("/interviews/", "View all interviews", "more")}</div>
          {strip}
        </section>'''


def featured_appearances_section():
    appearances = (
        ("chittara-achiever", "Chittara Achiever — Badekkila Pradeep",
         "Chittara’s video profile looks back at Pradeep’s work in voice-over, television, and film."),
        ("risk-management-system", "Risk Management System",
         "Pradeep presents a training module on risk management, with examples from stock trading."),
    )
    slides = "".join(portfolio_video_card("featured-appearances", *appearance) for appearance in appearances)
    strip = media_strip("featured-appearances-strip", "Featured appearance videos", slides, "ad-grid", auto_scroll=False)
    return f'''<section class="work-reel" id="featured-appearances" aria-labelledby="featured-appearances-title">
          <h3 id="featured-appearances-title">Featured Appearances</h3>
          {strip}
        </section>'''


def workshop_cards(*, heading_tag):
    talks = (
        ("tedx-sjec", "Finding your voice at TEDxSJEC",
         "Pradeep talks about finding your voice, listening closely, and speaking with intent."),
        ("tedx-siddaganga", "Language: Where Worlds Meet",
         "Pradeep’s TEDx talk at Siddaganga Institute of Technology in Tumakuru."),
    )
    return "".join(portfolio_video_card("workshops", *talk, heading_tag=heading_tag) for talk in talks)


def work_projects(section):
    folder = MEDIA / "photos" / section
    source = folder / "projects.json"
    if not source.is_file():
        return ""
    photos = {photo[0]: photo for photo in uploaded_photos(section)}
    slides = []
    for project in json.loads(source.read_text(encoding="utf-8")):
        title = escape(project["title"])
        description = f'<p>{escape(project["description"])}</p>' if project.get("description") else ""
        url = project.get("url", "")
        action = link(url, "View project", "button") if url.startswith(("https://", "http://")) else ""
        file = project.get("photo")
        photo = photos.get(media_url(folder / file)) if file else None
        cover = image(*photo) if photo else ""
        slides.append(f'<article class="story-copy project-slide">{cover}<h4>{title}</h4>{description}{action}</article>')
    return "".join(slides)


def social_section(platform, description, url, cta, icon, photo):
    slug = platform.lower()
    return f'''<section class="wrap profile-feature" id="{slug}" aria-labelledby="{slug}-title">
      <div class="profile-copy">
        <p class="profile-label">{platform}</p>
        <h2 id="{slug}-title">Badekkila <em>Pradeep</em></h2>
        <p>{description}</p>
        {link(url, cta, "button signal")}
      </div>
      <a class="profile-preview" href="{url}" rel="noopener">
        {image(*photo)}
        <div class="profile-preview-copy">{icon}<strong>{cta}</strong><span>@badekkila.pradeep</span></div>
      </a>
    </section>'''


def main():
    sample = {"slug": "demo-preview", "title": "Voice demo preview",
              "blurb": "[PLACEHOLDER: title, recording and demo description]"}
    latest = [item for item in VOICES if item.get("recent")][:8]
    popular = [item for item in VOICES if item.get("most_played")][:8]
    for feature, photo_section in zip(FEATURES, ("voice-over", "acting", "on-stage")):
        choices = uploaded_photos(photo_section)
        if choices:
            feature["image"] = choices[0]
            feature["caption"] = choices[0][1]
    journal = [{"type": "press", **feature, "cover": image(*feature["image"]),
                "specs": {"outlet": feature["publisher"], "date": feature["published"]}}
               for feature in FEATURES if "publisher" in feature]
    studio_logo = image("reverb-full-transparent.webp", "Reverb. Root. Resonate. Reach.", 1350, 510)
    studio_photos = uploaded_photos("reverb")
    studio_photo = work_photo({"image": studio_photos[0], "caption": studio_photos[0][1]}) if studio_photos else ""
    featured = next((item for item in VOICES if item.get("featured") and item.get("media")), None)
    action = (f'<a class="button signal" href="/voices/{featured["slug"]}/" '
              f'data-play="{escape(featured["media"], quote=True)}" data-title="{escape(featured["title"], quote=True)}">Hear my voice{ARROW}</a>'
              if featured else link("/voices/", "Explore voices", "button signal"))
    availability = ('<p class="availability"><svg viewBox="0 0 16 16" aria-hidden="true"><path fill="currentColor" d="M8 0l2 6 6 2-6 2-2 6-2-6-6-2 6-2Z"/></svg>'
                    + escape(AVAILABILITY) + '</p>') if AVAILABILITY else ""
    hero = f'''<section class="wrap hero" aria-labelledby="name">
      <div class="hero-copy">{availability}<p class="role-line">Voice artist · Actor · Anchor · Writer</p>
      <h1 id="name">Badekkila <span>Pradeep</span></h1><p class="kannada" lang="kn">ಬಡೆಕ್ಕಿಲ ಪ್ರದೀಪ</p>
      <p class="positioning">Voice-over, performance and storytelling.</p>
      <div class="actions">{action}{link("/book/", "Get in touch", "button")}</div></div>
      {portrait()}
    </section>'''
    language_links = []
    for slug, (group, label) in FILTERS.items():
        if group != "language":
            continue
        _, script, lang = LANGUAGES.get(slug, (label, "", ""))
        native = f'<span lang="{lang}">{script}</span>' if script and script != label else ""
        language_links.append(f'<li><a href="/voices/{slug}/"><strong>{escape(label)}</strong>{native}</a></li>')
    language_links.append('''<li class="all-languages"><a href="/voices/">
      <strong>And many more</strong><span>All languages and voice categories</span>
    </a></li>''')
    home = hero + f'''<section class="wrap home-about" id="about" aria-labelledby="intro-title">
      <div><h2 id="intro-title">About Badekkila Pradeep</h2>{link("/about/", "More about Pradeep", "more")}</div>
      <p>{INTRO}</p>
    </section>
    <section class="wrap voice-band" id="voice-finder" aria-labelledby="finder-title">
      <div class="finder">
        <div class="finder-intro">
          <h2 id="finder-title">Voice <em>samples.</em></h2>
          <div class="sound-object" aria-hidden="true"><div class="signal-bars">{"<span></span>" * 9}</div></div>
        </div>
        <div class="finder-browse">
          <h3>Browse by language</h3>
          <ul class="language-tiles">{"".join(language_links)}</ul>
        </div>
      </div>
    </section>'''
    if popular:
        home += section("Most played", cards(popular, True), "/voices/", "See all voices")
    if latest:
        home += section("Just added", cards(latest, True), "/voices/", "See all voices")
    home += f'''<section class="wrap studio-section" id="reverb" aria-labelledby="studio-title">
      <div class="studio-feature">
        <div class="studio-copy">
          <h2 id="studio-title">REVERB inc.</h2>
          <p class="studio-label">{escape(STUDIO_TITLE)}</p>
          <p class="studio-description">{escape(STUDIO_DESCRIPTION)}</p>
          {link(STUDIO_SITE, "Visit REVERB", "button studio-visit")}
        </div>
        <div class="studio-mark">{studio_logo}</div>
      </div>
    </section>'''
    feature = FEATURES[0]
    picks = (
        "sample-english-toyota-urban-cruiser-hyryder",
        "sample-other-wipro-hygienix",
        "sample-kannada-dr-fixit-instant-leak-plug",
        "sample-english-rohan-corp-labour-day",
        "sample-telugu-emirates",
        "sample-tulu-kasargod-temple",
    )
    samples_by_slug = {item["slug"]: item for item in VOICES if item.get("media")}
    voice_highlights = "".join(voice_sample_row(samples_by_slug[slug]) for slug in picks if slug in samples_by_slug)
    photo = reel_photo(feature["image"], feature["caption"])
    extra_photos = "".join(reel_photo(item, item[1]) for item in uploaded_photos("voice-over")[1:])
    projects = work_projects("voice-over")
    if voice_highlights:
        featured = media_strip("voice-samples-strip", "Featured voice samples", voice_highlights, "home-voice-samples")
        content = f'''{featured}
          <div class="home-voice-links">{link(feature["route"], "Listen to more", "button")}</div>'''
        if projects or extra_photos:
            content += media_strip("voice-over-strip", "Voice-over projects", photo + projects + extra_photos, "work-strip")
    else:
        copy = f'''<div class="story-copy"><h4>Behind the microphone</h4>
          <p>Browse Pradeep’s voice work by language or the type of read you need.</p>
          {link(feature["route"], feature["cta"], "button")}</div>'''
        content = media_strip("voice-over-strip", "Voice-over highlights", photo + copy + projects + extra_photos,
                              "work-strip", auto_scroll=False)
    interviews = interviews_section()
    metro_sample = voice_credit_sample(
        "/assets/uploads/audio/voice-credits/namma-metro-indiranagar-demo.mp3",
        "Indiranagar announcement",
        "Pradeep’s announcement demonstration on National TV",
    )
    bbk_sample = voice_credit_sample(
        "/assets/uploads/audio/voice-credits/bigg-boss-kannada-promo.mp3",
        "Bigg Boss Kannada promo audio",
        "Colors Kannada · Season 13",
    )
    tv9_sample = voice_credit_sample(
        "/assets/uploads/audio/voice-credits/tv9-kannada.mp3",
        "TV9 Kannada voice sample",
        "Audio recording",
    )
    recognizable_work = f'''<section class="work-reel voice-credits" id="namma-metro" aria-labelledby="namma-metro-title">
          <h3 id="namma-metro-title">The voice behind <span>Namma Metro, Bigg Boss Kannada &amp; TV9 Kannada</span></h3>
          <div class="voice-credit-grid">
            <article class="voice-credit">
              <div class="voice-credit-art metro-credit-art">
                {image("namma-metro-logo.svg", "Namma Metro logo", 450, 55)}
              </div>
              <div class="voice-credit-copy">
                <h4>Namma Metro</h4>
                <p>Badekkila Pradeep’s voice is heard in passenger announcements on Bengaluru’s metro.</p>
                {metro_sample}
              </div>
            </article>
            <article class="voice-credit">
              <div class="voice-credit-art bbk-credit-art">
                {image("bigg-boss-kannada-logo.webp", "Bigg Boss Kannada logo", 960, 540)}
              </div>
              <div class="voice-credit-copy">
                <h4>Bigg Boss Kannada</h4>
                <p>Pradeep narrates the Colors Kannada reality show and voices its promos.</p>
                {bbk_sample}
                {link("#tv-channel-promos", "Watch the full promo", "more")}
              </div>
            </article>
            <article class="voice-credit">
              <div class="voice-credit-art tv9-credit-art">
                {image("tv9-kannada-logo.svg", "TV9 Kannada logo", 2809, 2486)}
              </div>
              <div class="voice-credit-copy">
                <h4>TV9 Kannada</h4>
                <p>Hear Pradeep’s voice-over work for the Kannada news channel.</p>
                {tv9_sample}
                {link("#voice-credits-tv9-kannada", "Watch the TV9 video", "more")}
              </div>
            </article>
          </div>
        </section>'''
    stories = [
        f'''<section class="work-reel" id="voice-over" aria-labelledby="voice-over-title">
          <h3 id="voice-over-title">Voice-over</h3>{content}
        </section>''',
        recognizable_work,
        ads_section(),
        tv_promos_section(),
        interviews,
        featured_appearances_section(),
    ]
    workshop_strip = media_strip(
        "workshop-talks-strip", "TEDx talks", workshop_cards(heading_tag="h4"), "ad-grid", auto_scroll=False,
    )
    stories.append(f'''<section class="work-reel" id="workshops" aria-labelledby="workshops-title">
          <div class="section-head"><h3 id="workshops-title">Workshops</h3>{link("/workshops/", "View all workshops", "more")}</div>
          {workshop_strip}
        </section>''')
    personal_photos = [
        (src, alt.partition(" ")[2] or alt, width, height)
        for src, alt, width, height in uploaded_photos("personal")
    ]
    if personal_photos:
        personal_slides = "".join(reel_photo(photo, photo[1]) for photo in personal_photos)
        personal_strip = media_strip("personal-photos-strip", "Personal photos", personal_slides, "work-strip", auto_scroll=False)
        stories.append(f'''<section class="work-reel" id="personal-photos" aria-labelledby="personal-photos-title">
          <div class="section-head"><h3 id="personal-photos-title">Personal photos</h3>{link("/gallery/#personal-photos", "View the gallery", "more")}</div>
          {personal_strip}
        </section>''')
    work_sections = [("voice-over", "Voice-over"), ("namma-metro", "Namma Metro, Bigg Boss & TV9"), ("ads", "Ads"),
                     ("tv-channel-promos", "TV Channel Promos & More"),
                     ("featured-appearances", "Featured Appearances"), ("workshops", "Workshops")]
    if interviews:
        work_sections.insert(4, ("interviews", "Interviews"))
    if personal_photos:
        work_sections.append(("personal-photos", "Personal photos"))
    work_nav = "".join(link(f"#{slug}", label, "chip") for slug, label in work_sections)
    home += f'''<section class="wrap story-section" id="work" aria-labelledby="stories-title">
      <div class="section-head" id="photos-and-press"><h2 id="stories-title">Explore the work</h2>{link("/journal/", "See the journal", "more")}</div>
      <nav class="work-section-links" aria-label="Explore the work sections">{work_nav}</nav>
      {"".join(stories)}
    </section>'''
    gallery_photos = uploaded_photos("gallery") or [feature["image"] for feature in FEATURES]
    gallery_slides = "".join(
        f'<figure><a href="{src if src.startswith("/") else "/assets/img/" + src}">{image(src, alt, width, height)}</a>'
        f'<figcaption>{escape(alt)} {download_link(src, "Download photo", alt)}</figcaption></figure>' for src, alt, width, height in gallery_photos
    )
    gallery = media_strip("gallery-strip", "Photo gallery", gallery_slides)
    if personal_photos:
        personal_tiles = "".join(
            f'<figure><a class="personal-photo-view" href="{src}">{image(src, alt, width, height)}</a>'
            f'<figcaption>{download_link(src, "Download photo", alt)}</figcaption></figure>'
            for src, alt, width, height in personal_photos
        )
        gallery += f'''<section class="personal-gallery" id="personal-photos" aria-labelledby="personal-photos-title">
      <h2 id="personal-photos-title">Personal photos</h2>
      <div class="personal-gallery-grid">{personal_tiles}</div>
    </section>'''
    home += social_section("YouTube", "Watch full-length Kannada interviews and shorter episodes on culture, history, mythology, and everyday life.",
                           YOUTUBE, "Watch on YouTube", YOUTUBE_ICON,
                           ("youtube-channel-photo.webp", "Badekkila Pradeep’s YouTube profile photo", 512, 512))
    home += social_section("Instagram", "See photos, reels and updates from Pradeep’s work in voice-over, acting and television.",
                           INSTAGRAM, "Follow on Instagram", INSTAGRAM_ICON,
                           ("instagram-profile-photo.webp", "Badekkila Pradeep’s Instagram profile photo", 150, 150))
    home += f'''<section class="wrap home-contact" id="booking" aria-labelledby="booking-title">
      <h2 id="booking-title">Booking &amp; enquiries</h2>
      {link("/book/", "Get in touch", "button signal")}
    </section>'''
    page("/", "The Voice Shelf", "Explore the work of Badekkila Pradeep, a Kannada voice artist, actor and anchor. Browse voice samples, acting and hosting.", home,
         schema=(PERSON, {"@type": "WebSite", "name": "The Voice Shelf", "url": ORIGIN + "/"}))
    voices_by_language = {}
    for item in VOICES:
        voices_by_language.setdefault(item["specs"].get("language", "Other samples"), []).append(item)
    voice_groups = "".join(
        f'<section class="voice-language-group" aria-labelledby="voices-{voice_slug(language)}">'
        f'<div class="section-head"><h2 id="voices-{voice_slug(language)}">{escape(language)}</h2></div>'
        f'{catalogue_samples(samples, heading="h3")}</section>'
        for language, samples in sorted(voices_by_language.items())
    )
    brand_picks = (
        "sample-english-toyota-urban-cruiser-hyryder",
        "sample-telugu-emirates",
        "sample-kannada-dr-fixit-instant-leak-plug",
        "sample-other-wipro-hygienix",
    )
    brand_rows = "".join(voice_sample_row(samples_by_slug[slug], heading="h3")
                         for slug in brand_picks if slug in samples_by_slug)
    brand_feature = ""
    if brand_rows:
        brand_strip = media_strip("brand-voice-strip", "Featured brand recordings", brand_rows,
                                 "home-voice-samples", auto_scroll=False)
        brand_feature = f'''<section class="brand-voice-samples" aria-labelledby="brand-voice-title">
          <div class="section-head"><h2 id="brand-voice-title">Featured brand voice-overs</h2></div>
          {brand_strip}
        </section>'''
    voices_intro = f'''<header class="voices-intro">
      <div>
        <h1>Voices</h1>
        <p>Listen to Badekkila Pradeep’s voice-over work by language or type of recording.</p>
      </div>
      {work_photo(FEATURES[0])}
    </header>'''
    page("/voices/", "Voices", "Browse Badekkila Pradeep’s voice catalogue by language, tone and use.",
         f'<div class="wrap inner">{voices_intro}{filters()}{brand_feature}{voice_groups or "<p>Voice samples are coming soon.</p>"}</div>',
         kind="CollectionPage")
    for slug, (field, value) in FILTERS.items():
        matches = [item for item in VOICES if item["specs"].get(field) == value]
        body = filters(slug) + (catalogue_samples(matches, heading="h2") if matches else f"<p>{escape(value)} samples are coming soon.</p>")
        page(f"/voices/{slug}/", f"{value} voices", f"Browse {value} voice demos from Badekkila Pradeep’s catalogue.",
             inner(f"{value} voices", body), kind="CollectionPage")
    demo_page(sample, index=False)
    for item in VOICES:
        demo_page(item)
    if interviews:
        page("/interviews/", "Interviews", "Watch and listen to interviews with Badekkila Pradeep.",
             inner("Interviews", f'<div class="portfolio-video-grid">{interview_cards(heading_tag="h2")}</div>'),
             kind="CollectionPage")
    page("/workshops/", "Workshops", "Watch Badekkila Pradeep’s TEDx talks on voice and language.",
         inner("Workshops", f'<div class="portfolio-video-grid">{workshop_cards(heading_tag="h2")}</div>'),
         kind="CollectionPage")
    collections = [
        ("/stage-screen/", "Stage & Screen", "Explore Badekkila Pradeep’s acting work for stage and screen.", work_photo(FEATURES[1]) + (cards(ROLES) if ROLES else placeholder("acting roles, projects and credits"))),
        ("/on-air/", "On Air", "Explore Badekkila Pradeep’s work in anchoring, radio, podcasts and show hosting.", work_photo(FEATURES[2]) + (cards(SHOWS) if SHOWS else placeholder("hosting, anchoring, radio and podcast listings"))),
        ("/journal/", "Journal", "Find press coverage, interviews and stories featuring Badekkila Pradeep.", cards(journal)),
        ("/gallery/", "Gallery", "Browse work and personal photographs of Badekkila Pradeep.", gallery),
    ]
    for route, title, description, body in collections:
        page(route, title, description, inner(title, body), kind="CollectionPage")
    page("/studio/", "REVERB inc.", "Meet the Bengaluru studio founded by Badekkila Pradeep for voice-over, dubbing, translation, subtitling and localization.",
         f'''<div class="wrap inner"><section class="studio-feature" aria-labelledby="studio-page-title">
           <div class="studio-copy"><h1 id="studio-page-title">REVERB inc.</h1>
             <p class="studio-label">{escape(STUDIO_TITLE)}</p>
             <p class="studio-description">{escape(STUDIO_DESCRIPTION)}</p>
             {link(STUDIO_SITE, "Visit the company website", "button studio-visit")}</div>
           <div class="studio-mark">{studio_logo}</div>
         </section>{studio_photo}</div>''' , kind="WebPage")
    page("/about/", "About", "Meet Badekkila Pradeep, a Kannada voice artist, actor, anchor, writer and radio jockey.",
         inner("About", f'<p>{INTRO}</p>' + placeholder("about portrait, full biography, career timeline and languages spoken")), schema=(PERSON,))
    contact = f'''<div class="contact-layout">
      <div class="contact-intro">
        <p>Tell me about your project, including any dates or deadlines you have in mind.</p>
        {link(f"mailto:{BOOKING_EMAIL}", BOOKING_EMAIL, "more")}
      </div>
      <form class="contact-form" action="mailto:{BOOKING_EMAIL}" method="post" aria-describedby="contact-note" hidden>
        <label for="contact-name">Your name</label>
        <input id="contact-name" name="Name" autocomplete="name" required maxlength="120">
        <label for="contact-email">Your email</label>
        <input id="contact-email" name="Email" type="email" autocomplete="email" required maxlength="254">
        <label for="contact-project">Project name or type</label>
        <input id="contact-project" name="Project" required maxlength="160">
        <label for="contact-message">Project details</label>
        <textarea id="contact-message" name="Details" rows="5" required maxlength="1500"></textarea>
        <button class="button signal" type="submit">Open email draft</button>
        <p id="contact-note">This opens your email app with the details filled in. Send the draft from there.</p>
      </form>
    </div>
    <script src="/assets/js/contact.js" defer></script>'''
    page("/book/", "Get in touch", "Tell Badekkila Pradeep about your project or contact him by email.",
         inner("Get in touch", contact), kind="ContactPage")
    page("/404.html", "Page not found", "This page could not be found on Badekkila Pradeep’s site.",
         inner("Page not found", WAVE + link("/", "Back to home", "button signal")), index=False)

    urls = "".join(f"  <url><loc>{ORIGIN}{path}</loc></url>\n" for path, index in PAGES.items() if index)
    (ROOT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + urls + "</urlset>\n")
    (ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {ORIGIN}/sitemap.xml\n")


if __name__ == "__main__":
    main()
