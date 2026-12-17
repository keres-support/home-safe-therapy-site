# Home Safe Therapy Solutions: website concept

One-page site for Nikki Flynn, MS, OTR/L, an in-home occupational therapist in Sussex, Morris and Passaic Counties, NJ. Concept draft by Keres AI. It is plain HTML, CSS and JavaScript, so there is nothing to install.

## Preview

```bash
python3 -m http.server 8000   # then open http://localhost:8000
```

## Edit

- Page text, layout and the booking form: `src/index.src.html`
- FAQ and the search markup (schema.org): `src/build.py`
- Then run `python3 src/build.py` to rebuild `index.html`. Don't edit `index.html` directly, because the build overwrites it.

## Before launch

- [ ] Nikki confirms the room-by-room copy, the town lists and the services
- [ ] Replace the photos with originals (these are screen captures from her current site) and check the license on the stock ones
- [ ] Connect booking to a real calendar. It collects health details, so use a HIPAA-compliant provider with a signed agreement (BAA). The current form is a preview and sends nothing.
- [ ] Link each policy page (billing, price transparency, good faith estimate, privacy practices, non-discrimination, Section 504)
- [ ] Swap the stock video for Nikki's own footage if she has it. The services panel clips are free Pexels videos (no attribution required, no implied endorsement), graded to the brand: 7522219, 7517378, 8971157. Files are in `media/`.
- [ ] Hero walk-through film (`media/walk.mp4`, `walk-m.mp4`, poster `walk.webp`) was generated on Higgsfield (Kling 4.0, 10 s) during a Plus free trial, which only allows 720p. Before launch: regenerate at 1080p on the paid plan (same prompt and storyboard) and confirm the plan's commercial-use terms. Encode desktop with `-g 6 -keyint_min 6 -sc_threshold 0` so scroll-scrubbing stays smooth.
- [ ] Remove the "Concept draft" bar and the `noindex` tag
