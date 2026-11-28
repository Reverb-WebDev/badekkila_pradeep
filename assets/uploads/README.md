# Portfolio uploads

## Voice samples

Drop MP3 files into one of the folders inside `voice-samples/`:

- `kannada/`
- `english/`
- `hindi/`
- `tamil/`
- `telugu/`
- `tulu/`

Use the title you want visitors to see as the filename, for example `Studio narration.mp3`. To add another language, create its folder and add at least one MP3. The catalogue and language picker update when you regenerate the pages.

## Photos

Use JPG, PNG, WebP, or AVIF and choose filenames that describe the images. Filenames become captions or alt text.

| Folder | Where the photo appears |
| --- | --- |
| `photos/hero/` | Homepage portrait. A transparent PNG or WebP works best with the olive glow. |
| `photos/voice-over/` | Homepage Voice-over section and voice catalogue. |
| `photos/acting/` | Homepage Acting section and Stage & Screen page. |
| `photos/on-stage/` | Homepage On Stage section and On Air page. |
| `photos/reverb/` | Studio page. |
| `photos/gallery/` | All supplied gallery photos. |

Voice-over, Acting, and On Stage show all the photos you add in their homepage rows. The first supported image alphabetically also appears on the corresponding catalogue page. Hero and REVERB use the first supported image. Empty folders use the existing section photo where available. The Gallery displays all supported photos in its folder.

## Refresh the site

From the project root, run `python3 tools/build.py` and refresh the local preview.

## Explore the work projects

Edit the `projects.json` in `photos/voice-over/`, `photos/acting/`, or `photos/on-stage/`. Each entry becomes a card in that section’s horizontal row. Put optional project photos in the same folder and use the exact filename in the entry.

```json
[
  {
    "title": "Your project title",
    "description": "Your role and a short description of the project.",
    "url": "https://example.com/project",
    "photo": "Your project photo.webp"
  }
]
```

Only `title` is required. Add more objects inside the square brackets, separated by commas. The example above is a template. Run `python3 tools/build.py` from the project root after editing.
