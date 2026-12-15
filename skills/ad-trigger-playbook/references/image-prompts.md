# Image prompt templates

Fill in every `[bracket]` before you hand a prompt to the user. Keep the layout identical across all ads, and change only the scene and the words.

## Standard ad (4:5, plus a 9:16 Stories version)

```
FORMAT: vertical 4:5 static ad, 1080×1350.

LAYOUT (top to bottom):
1) White rounded card across the top third. HEADLINE in heavy black sans-serif, centred: "[HEADLINE]". Under it, smaller in bold [BRAND COLOUR]: "[SUBLINE]".
2) Middle: the SCENE as a warm, high-detail 3D animated-film illustration (soft cinematic lighting, expressive faces): [SCENE].
3) The RESULT must be clearly visible inside the scene: [RESULT, e.g. a TV showing a film title card that reads "Sabine & Thomas" in golden script].
4) Bottom white strip: the logo "[BRAND]" in [LOGO STYLE], and under it a small line "[CTA]".

TEXT: render every word exactly as written, correctly spelled, sharp and legible on a phone. No other text anywhere.

MOOD: [SEASON / OCCASION] — cosy, emotional, premium, not cheesy.

NEGATIVE: no photoreal people, no arrows or labels explaining the product, no extra logos, no watermarks, no misspelled text, no clutter.

STORIES VERSION: place the exact same 4:5 card centred on a solid [BRAND COLOUR] 9:16 background, 1080×1920, with even margins.
```

## Phone-screen ad (trigger 4, 9:16)

Use one variant per prompt, and delete the variants you don't use.

```
FORMAT: vertical 9:16, 1080×1920, a smartphone screen filling the whole frame.

LOCK SCREEN: large white clock "[TIME, e.g. 19:42]" and date "[DAY, DATE — the day before the occasion]" at the top, lock icon, status bar. Below, one notification card with an app icon and the text "[NOTIFICATION, e.g. Your film is ready]" / "[NAMES]: [PRODUCT TITLE]" with a small thumbnail of the result. Wallpaper: [SCENE as a 3D animated-film illustration]. Bottom: bold white line "[EMOTIONAL LINE]" and a rounded white button "[DEADLINE LINE]".

INPUT FIELD: a clean white form at the top asking "[QUESTION, e.g. What's your wife's name?]" with a text box containing "[NAME]" and a blinking cursor. Below it, the result already filled in with that name: [RESULT ILLUSTRATION]. Bottom: "[DEADLINE LINE]" and the logo "[BRAND]".

NOTES LIST: a phone notes app titled "[LIST TITLE, e.g. Gifts]" with boring items crossed out ([ITEM], [ITEM]) and the last item "[PRODUCT]" ticked in [BRAND COLOUR]. Small result image below.

TEXT: exactly as written, crisp system-UI font. No other text.
NEGATIVE: no real brand logos (no Apple, no WhatsApp), no photoreal people, no clutter.
```

## Tips

- Image models misspell non-English text more often. For German, French and similar languages, generate several versions and check every word.
- If the model keeps getting the text wrong, generate the image with the text areas left blank, and add the text in Canva or Figma.
