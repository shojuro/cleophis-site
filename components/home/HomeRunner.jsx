'use client';

import { useEffect } from 'react';

// Large landscape screens get the pinned desktop story; everything else gets the phone story.
// Must match the media query in app/home.css.
const DESKTOP = '(min-width: 1000px) and (min-aspect-ratio: 5/4)';

// Starts the scroll animation for whichever story is showing, and swaps if the screen changes
// (a tablet rotating, a window resized across the breakpoint).
export default function HomeRunner() {
  useEffect(() => {
    const mq = window.matchMedia(DESKTOP);
    let stop = () => {};
    let run = 0;

    async function start() {
      const id = ++run;
      stop();
      stop = () => {};
      const desktop = mq.matches;
      const root = document.querySelector(desktop ? '.home-d' : '.home-m');
      if (!root) return;
      const mod = desktop ? await import('./desktopStory') : await import('./mobileStory');
      if (id !== run) return; // the screen changed again while loading
      stop = mod.init(root);
      window.__story = true;
      document.documentElement.classList.remove('no-story');
      // Links like /#get name the desktop section; the phone copy of it is #m-get.
      const hash = decodeURIComponent(window.location.hash.slice(1));
      if (hash && !desktop) {
        const target = document.getElementById('m-' + hash);
        if (target) requestAnimationFrame(() => target.scrollIntoView());
      }
    }

    start();
    mq.addEventListener('change', start);
    return () => {
      run++;
      mq.removeEventListener('change', start);
      stop();
    };
  }, []);

  return null;
}
