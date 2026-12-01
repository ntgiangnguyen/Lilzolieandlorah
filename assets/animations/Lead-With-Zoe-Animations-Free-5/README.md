# Lead With Zoe — 5 of 50 Animation Presets

Version 1 · September 24, 2026

Open Animation-Catalog.html in Chrome, Safari, Edge or Firefox. It works offline. Names appear left; press Play at right. Search filters the table. Movement never autoplays.

## Use on your own object

These are 5 editable browser animation presets, not native CapCut, Premiere, Final Cut, or Canva presets. Add your PNG, SVG, text, image or HTML element to an HTML/HyperFrames composition and apply a motion preset. No paid fonts, stock media, or external libraries are included or required.

```js
import { animateObject } from './motion-presets.mjs';
const animation = animateObject(document.querySelector('#my-object'), 'shake');
```

Run module examples from a local web server (for example `python3 -m http.server 8000`) rather than file://. The catalog itself requires no server. Change duration (milliseconds), easing, keyframes and transform origin in motion-presets.json or .mjs. Pass overrides as the optional third argument. The JSON is an editable data source, not an app import file. Replace the mug with your own object; motion values use pixels, so scale movement to your canvas. Most effects use center origin; hinges and anchored motions specify their own origin. Perspective/clip-path effects target modern browsers.

## Use in video workflows

Apply these presets to HTML elements with the browser Web Animations API. You can incorporate the keyframe data into your preferred HTML animation workflow and render it there. Framework integration and editor imports are not included or verified. The catalog itself is a fully working playable reference.

## License

Original motion code and mug illustration prepared for Lead With Zoe. You may use and adapt these assets in personal and commercial finished content. Do not resell, redistribute or repackage this asset library as a competing standalone product. Your uploaded replacement assets remain your responsibility.

Five included: Shake, Soft Bounce, Slide In, Pop, Slow Float. Get the other 45 in the full course: https://stan.store/leadwithzoe/p/edit-your-videos-with-chatgpt
