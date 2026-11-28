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
NAV = [("/voices/", "Voices"), ("/stage-screen/", "Stage & Screen"), ("/on-air/", "On Air"),
       ("/studio/", "Studio"), ("/journal/", "Journal")]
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
BOOKING_EMAIL = ""
AVAILABILITY = ""  # Set only to an owner-approved line.
PRIMARY_NAV = [("/voices/", "Voices"), ("/#work", "Work"), ("/journal/", "Journal")]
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
          "alternateName": ["Badekkila", "Badekila", "Pradeep Badekkila", "ಬಡೆಕ್ಕಿಲ ಪ್ರದೀಪ್"]}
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
      <source type="image/webp" srcset="/assets/img/portrait-cutout-480.webp 480w, /assets/img/portrait-cutout-960.webp 960w" sizes="(min-width: 1280px) 540px, (min-width: 760px) 45vw, 92vw">
      <img src="/assets/img/portrait-cutout.png" width="640" height="959" alt="Black-and-white portrait of Badekkila Pradeep in a suit and white shirt" decoding="async" fetchpriority="high">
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
    used_slugs = {item["slug"] for item in VOICES}
    for folder in sorted(audio.iterdir()):
        if not folder.is_dir() or folder.name.startswith("."):
            continue
        slug = voice_slug(folder.name)
        if not slug:
            continue
        language = LANGUAGES.get(slug, (folder.name.replace("-", " ").title(),))[0]
        for file in uploads(folder, {".mp3"}):
            title = file.stem.replace("_", " ").replace("-", " ").strip() or "Voice sample"
            base = f"sample-{slug}-{voice_slug(title) or 'clip'}"
            listing = base
            suffix = 2
            while listing in used_slugs or listing in FILTERS:
                listing = f"{base}-{suffix}"
                suffix += 1
            used_slugs.add(listing)
            VOICES.append({"slug": listing, "title": title, "blurb": f"{language} voice sample.",
                           "specs": {"language": language}, "media": media_url(file)})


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
    nav = "".join(f'<a href="{route}"' + (' aria-current="page"' if path.startswith(route) or (route == '/#work' and path in ('/stage-screen/', '/on-air/', '/studio/')) else '') +
                  f'>{escape(label)}</a>' for route, label in PRIMARY_NAV)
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
  <meta name="theme-color" content="#F4F5F9">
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
  <link rel="stylesheet" href="/assets/css/style.css">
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
    <audio controls preload="none" aria-label="Current voice demo"></audio>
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
    schema = ()
    if media:
        schema = ({"@type": "AudioObject", "name": title, "contentUrl": ORIGIN + media,
                   "description": item["blurb"], "encodingFormat": "audio/mpeg"},)
        if item.get("duration"):
            schema[0]["duration"] = item["duration"]
    related = [other for other in VOICES if other is not item and any(
        item.get("specs", {}).get(key) and other["specs"].get(key) == item["specs"][key]
        for key in ("language", "use"))][:6]
    transcript = f'<p>{escape(item["transcript"])}</p>' if item.get("transcript") else placeholder("transcript or description")
    body = (f'<div class="wrap inner listing"><div><div class="cover">{item.get("cover", WAVE)}</div>{player}</div>'
            f'<div><a href="/voices/">All voices</a><h1>{escape(title)}</h1>'
            + (f'<span class="badge">{escape(item["badge"])}</span>' if item.get("badge") else "")
            + f'<p>{escape(item["blurb"])}</p>'
            + (f'<dl class="details">{specs}</dl>' if specs else placeholder("language, tone, use and length"))
            + (booking(title) if media else booking())
            + f'</div><section class="transcript"><h2>Transcript</h2>{transcript}</section></div>')
    if related:
        body += section("More like this", cards(related, True))
    page(f'/voices/{item["slug"]}/', title, item["blurb"], body, schema=schema, index=index)


def work_photo(feature):
    return (f'<figure class="work-photo"><div class="story-image">{image(*feature["image"])}</div>'
            f'<figcaption>{escape(feature["caption"])}</figcaption></figure>')


def media_strip(strip_id, label, slides, css_class=""):
    return f'''<div class="media-reel">
      <div class="gallery-controls" hidden>
        <button class="button gallery-toggle" type="button" aria-controls="{strip_id}">Pause scrolling</button>
      </div>
      <div class="gallery-grid {css_class}" id="{strip_id}" data-auto-scroll tabindex="0"
           role="region" aria-label="{escape(label, quote=True)}">{slides}</div>
    </div>'''


def reel_photo(photo, caption):
    return f'<figure><div class="story-image">{image(*photo)}</div><figcaption>{escape(caption)}</figcaption></figure>'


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
    studio_logo = image("reverb-logo.png", "REVERB inc. logo", 68, 84)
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
      <h1 id="name">Badekkila <span>Pradeep</span></h1><p class="kannada" lang="kn">ಬಡೆಕ್ಕಿಲ ಪ್ರದೀಪ್</p>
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
          {link("/voices/", "All languages and voice categories", "more")}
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
          {link("/studio/", "Visit REVERB", "button studio-visit")}
        </div>
        <div class="studio-mark">{studio_logo}</div>
      </div>
    </section>'''
    stories = []
    for feature in FEATURES:
        if feature["label"] == "Voice-over":
            feature = {**feature, "title": "Behind the microphone",
                       "blurb": "Browse Pradeep’s voice work by language or the type of read you need."}
        source = ""
        if "publisher" in feature and feature["label"] != "Voice-over":
            description = (f'{escape(feature["publisher"])} · '
                           f'<time datetime="{feature["date"]}">{feature["published"]}</time>')
            source = f'<p class="story-source">{link(feature["href"], "Read the article")} · {description}</p>'
        elif feature["label"] == "On Stage":
            source = f'<p class="story-source">{link(feature["href"], "See the gallery")}</p>'
        slug = feature["label"].lower().replace(" ", "-")
        photo = reel_photo(feature["image"], feature["caption"])
        extra_photos = "".join(reel_photo(item, item[1]) for item in uploaded_photos(slug)[1:])
        copy = f'''<div class="story-copy"><h4>{escape(feature["title"])}</h4>
          <p>{escape(feature["blurb"])}</p>{link(feature["route"], feature["cta"], "button")}{source}</div>'''
        strip = media_strip(f"{slug}-strip", f'{feature["label"]} highlights', photo + copy + work_projects(slug) + extra_photos, "work-strip")
        stories.append(f'''<section class="work-reel" id="{slug}" aria-labelledby="{slug}-title">
          <h3 id="{slug}-title">{escape(feature["label"])}</h3>{strip}
        </section>''')
    home += f'''<section class="wrap story-section" id="work" aria-labelledby="stories-title">
      <div class="section-head" id="photos-and-press"><h2 id="stories-title">Explore the work</h2>{link("/journal/", "See the journal", "more")}</div>
      {"".join(stories)}
    </section>'''
    gallery_photos = uploaded_photos("gallery") or [feature["image"] for feature in FEATURES]
    gallery_slides = "".join(
        f'<figure><a href="{src if src.startswith("/") else "/assets/img/" + src}">{image(src, alt, width, height)}</a>'
        f'<figcaption>{escape(alt)}</figcaption></figure>' for src, alt, width, height in gallery_photos
    )
    gallery = media_strip("gallery-strip", "Photo gallery", gallery_slides)
    home += f'''<section class="wrap home-contact" id="booking" aria-labelledby="booking-title">
      <h2 id="booking-title">Booking &amp; enquiries</h2>
      {link("/book/", "Get in touch", "button signal")}
    </section>'''
    page("/", "The Voice Shelf", "Explore the work of Badekkila Pradeep, a Kannada voice artist, actor and anchor. Browse voice samples, acting and hosting.", home,
         schema=(PERSON, {"@type": "WebSite", "name": "The Voice Shelf", "url": ORIGIN + "/"}))
    page("/voices/", "Voices", "Browse Badekkila Pradeep’s voice catalogue by language, tone and use.",
         inner("Voices", filters() + (cards(VOICES) if VOICES else "<p>Voice samples are coming soon.</p>") + work_photo(FEATURES[0])), kind="CollectionPage")
    for slug, (field, value) in FILTERS.items():
        matches = [item for item in VOICES if item["specs"].get(field) == value]
        body = filters(slug) + (cards(matches) if matches else f"<p>{escape(value)} samples are coming soon.</p>")
        page(f"/voices/{slug}/", f"{value} voices", f"Browse {value} voice demos from Badekkila Pradeep’s catalogue.",
             inner(f"{value} voices", body), kind="CollectionPage")
    demo_page(sample, index=False)
    for item in VOICES:
        demo_page(item)
    collections = [
        ("/stage-screen/", "Stage & Screen", "Explore Badekkila Pradeep’s acting work for stage and screen.", work_photo(FEATURES[1]) + (cards(ROLES) if ROLES else placeholder("acting roles, projects and credits"))),
        ("/on-air/", "On Air", "Explore Badekkila Pradeep’s work in anchoring, radio, podcasts and show hosting.", work_photo(FEATURES[2]) + (cards(SHOWS) if SHOWS else placeholder("hosting, anchoring, radio and podcast listings"))),
        ("/journal/", "Journal", "Find press coverage, interviews and stories featuring Badekkila Pradeep.", cards(journal)),
        ("/gallery/", "Gallery", "Browse photographs from Badekkila Pradeep’s work in media.", gallery),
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
    page("/book/", "Book", "Find booking and contact details for working with Badekkila Pradeep.",
         inner("Book Badekkila Pradeep", (booking() if BOOKING_EMAIL else placeholder("booking email")) +
               placeholder("WhatsApp number and social profiles")), kind="ContactPage")
    page("/404.html", "Page not found", "This page could not be found on Badekkila Pradeep’s site.",
         inner("Page not found", WAVE + link("/", "Back to home", "button signal")), index=False)

    urls = "".join(f"  <url><loc>{ORIGIN}{path}</loc></url>\n" for path, index in PAGES.items() if index)
    (ROOT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + urls + "</urlset>\n")
    (ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {ORIGIN}/sitemap.xml\n")


if __name__ == "__main__":
    main()
