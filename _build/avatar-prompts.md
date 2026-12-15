# Avatar frames: ChatGPT image prompts

The home page avatar is a set of still frames. The site shows the frame whose eyes look toward the cursor and slides a glossy shine over it; the head itself stays still, so 15 "looking" frames plus a few expressions are enough to feel alive.

**22 images in total:** 15 gaze frames + 7 expressions. The site works with any subset: missing frames fall back to the nearest one you made, so you can start with the 5 middle-row frames and add the rest later.

---

## How to get consistent frames

1. **Make the master first** (frame `x2y1` below). Upload your reference picture, use the *Master* prompt, and regenerate until you love it. Every other frame copies this one, so it's worth the time.
2. **For every other frame:** start a message, **upload the master image**, paste the *Style lock* block, then the frame's line. Generating each frame from the master (not from the previous frame) stops the face from drifting.
3. If ChatGPT offers **edit mode** (select the image → edit), use it on the master and select just the eyes, then ask only for the change: "move her eyes to look a little to the left of the image". Editing only the eyes keeps the head identical, which is what makes the animation smooth.
4. Ask for **just the head (and hand where the pose has one), transparent background, PNG, square 1024 × 1024** every time. If you get a solid background, reply: "same image, background removed, transparent PNG".
5. Check each frame against the master: same size of head in the square, same top-of-hijab height, shoulders cut at the same place. Reject any that zoom in or out, because size changes make her "jump".

**Directions are always from the viewer's side.** "Left" = the left side of the image.

---

## Style lock (paste into every prompt)

```
Same character as the uploaded image: a cute 3D animated girl in a soft taupe-brown hijab, big glossy brown eyes, rosy cheeks, small smile. Stylised 3D render, soft subsurface skin, smooth glossy materials with a gentle specular highlight, soft studio light from the top left with a faint cool rim light on the right.
Cut-out: ONLY her head wrapped in the hijab, floating. No neck, no shoulders, no body, no clothes below the hijab. Show a hand only if the pose below mentions one.
Framing locked: centred in a square 1024x1024, top of the hijab at 6% from the top edge, bottom of the hijab at 85%, head the same size as the uploaded image.
Fully transparent background, PNG, no shadow, no outline, no text, no props.
Keep the head perfectly still: same position, same angle, same size as the uploaded image. Never turn or tilt the head.
Change ONLY what is described below. Keep face, proportions, colours and lighting identical.
```

---

## Master (make this first)

Upload `theme/avatar/base.png` from the site (your picture already cut out to just the head and hand), then:

```
Recreate this character as a clean master pose: facing the viewer straight on, head level, both eyes open looking straight into the camera, gentle closed-mouth smile, no hand.
[Style lock]
```
Save it as **`x2y1.png`**.

---

## Gaze frames (15)

Her head stays still in every frame: only the eyes move. Columns go from eyes looking far toward the left of the image (`x0`) to far right (`x4`). Rows: `y0` up, `y1` level, `y2` down.

Paste the Style lock, then the line for the frame.

| File | Prompt line |
|---|---|
| `x0y0.png` | Head in exactly the same position, angle and size as the uploaded image: facing forward, level, NOT turned and NOT tilted. Only the eyes move: both irises and pupils shifted to look up and as far as looks natural toward the LEFT side of the image, both eyes looking the same way. The upper eyelids open a little wider and the eyebrows lift very slightly. Gentle closed-mouth smile, both eyes open. |
| `x1y0.png` | Head in exactly the same position, angle and size as the uploaded image: facing forward, level, NOT turned and NOT tilted. Only the eyes move: both irises and pupils shifted to look up and a little toward the LEFT side of the image, both eyes looking the same way. The upper eyelids open a little wider and the eyebrows lift very slightly. Gentle closed-mouth smile, both eyes open. |
| `x2y0.png` | Head in exactly the same position, angle and size as the uploaded image: facing forward, level, NOT turned and NOT tilted. Only the eyes move: both irises and pupils shifted to look up, both eyes looking the same way. The upper eyelids open a little wider and the eyebrows lift very slightly. Gentle closed-mouth smile, both eyes open. |
| `x3y0.png` | Head in exactly the same position, angle and size as the uploaded image: facing forward, level, NOT turned and NOT tilted. Only the eyes move: both irises and pupils shifted to look up and a little toward the RIGHT side of the image, both eyes looking the same way. The upper eyelids open a little wider and the eyebrows lift very slightly. Gentle closed-mouth smile, both eyes open. |
| `x4y0.png` | Head in exactly the same position, angle and size as the uploaded image: facing forward, level, NOT turned and NOT tilted. Only the eyes move: both irises and pupils shifted to look up and as far as looks natural toward the RIGHT side of the image, both eyes looking the same way. The upper eyelids open a little wider and the eyebrows lift very slightly. Gentle closed-mouth smile, both eyes open. |
| `x0y1.png` | Head in exactly the same position, angle and size as the uploaded image: facing forward, level, NOT turned and NOT tilted. Only the eyes move: both irises and pupils shifted to look as far as looks natural toward the LEFT side of the image, both eyes looking the same way. Gentle closed-mouth smile, both eyes open. |
| `x1y1.png` | Head in exactly the same position, angle and size as the uploaded image: facing forward, level, NOT turned and NOT tilted. Only the eyes move: both irises and pupils shifted to look a little toward the LEFT side of the image, both eyes looking the same way. Gentle closed-mouth smile, both eyes open. |
| `x2y1.png` | *(the master)* Facing forward, level, looking straight at the viewer. |
| `x3y1.png` | Head in exactly the same position, angle and size as the uploaded image: facing forward, level, NOT turned and NOT tilted. Only the eyes move: both irises and pupils shifted to look a little toward the RIGHT side of the image, both eyes looking the same way. Gentle closed-mouth smile, both eyes open. |
| `x4y1.png` | Head in exactly the same position, angle and size as the uploaded image: facing forward, level, NOT turned and NOT tilted. Only the eyes move: both irises and pupils shifted to look as far as looks natural toward the RIGHT side of the image, both eyes looking the same way. Gentle closed-mouth smile, both eyes open. |
| `x0y2.png` | Head in exactly the same position, angle and size as the uploaded image: facing forward, level, NOT turned and NOT tilted. Only the eyes move: both irises and pupils shifted to look down and as far as looks natural toward the LEFT side of the image, both eyes looking the same way. The upper eyelids lower slightly, eyebrows unchanged. Gentle closed-mouth smile, both eyes open. |
| `x1y2.png` | Head in exactly the same position, angle and size as the uploaded image: facing forward, level, NOT turned and NOT tilted. Only the eyes move: both irises and pupils shifted to look down and a little toward the LEFT side of the image, both eyes looking the same way. The upper eyelids lower slightly, eyebrows unchanged. Gentle closed-mouth smile, both eyes open. |
| `x2y2.png` | Head in exactly the same position, angle and size as the uploaded image: facing forward, level, NOT turned and NOT tilted. Only the eyes move: both irises and pupils shifted to look down, both eyes looking the same way. The upper eyelids lower slightly, eyebrows unchanged. Gentle closed-mouth smile, both eyes open. |
| `x3y2.png` | Head in exactly the same position, angle and size as the uploaded image: facing forward, level, NOT turned and NOT tilted. Only the eyes move: both irises and pupils shifted to look down and a little toward the RIGHT side of the image, both eyes looking the same way. The upper eyelids lower slightly, eyebrows unchanged. Gentle closed-mouth smile, both eyes open. |
| `x4y2.png` | Head in exactly the same position, angle and size as the uploaded image: facing forward, level, NOT turned and NOT tilted. Only the eyes move: both irises and pupils shifted to look down and as far as looks natural toward the RIGHT side of the image, both eyes looking the same way. The upper eyelids lower slightly, eyebrows unchanged. Gentle closed-mouth smile, both eyes open. |

**Example full message** for `x1y1.png` (with the master uploaded):

```
Same character as the uploaded image: a cute 3D animated girl in a soft taupe-brown hijab, big glossy brown eyes, rosy cheeks, small smile. Stylised 3D render, soft subsurface skin, smooth glossy materials with a gentle specular highlight, soft studio light from the top left with a faint cool rim light on the right.
Cut-out: ONLY her head wrapped in the hijab, floating. No neck, no shoulders, no body, no clothes below the hijab. Show a hand only if the pose below mentions one.
Framing locked: centred in a square 1024x1024, top of the hijab at 6% from the top edge, bottom of the hijab at 85%, head the same size as the uploaded image.
Fully transparent background, PNG, no shadow, no outline, no text, no props.
Keep the head perfectly still: same position, same angle, same size as the uploaded image. Never turn or tilt the head.
Change ONLY what is described below. Keep face, proportions, colours and lighting identical.

Head in exactly the same position, angle and size as the uploaded image: facing forward, level, NOT turned and NOT tilted. Only the eyes move: both irises and pupils shifted to look a little toward the LEFT side of the image, both eyes looking the same way. Gentle closed-mouth smile, both eyes open.
```

---

## Expressions (7)

All facing forward like the master, same framing.

| File | When it shows | Prompt line |
|---|---|---|
| `blink.png` | every few seconds | Both eyes gently closed mid-blink, relaxed face, same smile. |
| `smile.png` | page finished loading, clicks | Big happy smile showing a little of the top teeth, eyes slightly squinted with joy, cheeks raised. |
| `wink.png` | clicks | Winking: the eye on the RIGHT side of the image is closed, the eye on the LEFT side stays open, playful smile. |
| `laugh.png` | clicks | Laughing with mouth open, eyes closed in happy upside-down arcs, head not tilted. |
| `surprised.png` | clicks | Surprised: eyebrows raised, eyes wide, small round "o" mouth. |
| `shush.png` | clicks | One eye winking, index finger raised to her lips in a "shh" gesture, just the hand, no arm or sleeve. *(base.png already is this pose, so you can skip it or save base.png as shush.png)* |
| `wave.png` | greeting when the page opens | Waving hello: one small hand (no arm, no sleeve) beside her cheek with an open palm, big friendly smile. |

---

## Adding the frames to the site

Put the files in the `theme/avatar/` folder (exact names above, PNG, JPG or WebP), then run:

```bash
python3 build.py
```

The build converts them to small WebP files and the home, about and 404 pages pick them up automatically. Or send them to me and I'll drop them in.
