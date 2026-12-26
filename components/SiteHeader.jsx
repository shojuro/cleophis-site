'use client';

import { useEffect, useRef } from 'react';
import Crown from './Crown';

const LINKS = [
  ['How it works', '/how-it-works'],
  ['Pricing', '/#get'],
  ['Privacy', '/privacy'],
  ['Feedback', '/feedback'],
  ['Sign in', '/signin'],
];

// One header for the whole site. The menu is a <details>, so it opens without JavaScript.
// On the homepage, Pricing points at whichever of the two stories (desktop or phone) is showing.
export default function SiteHeader({ current, home = false }) {
  const bar = useRef(null);
  const menu = useRef(null);

  useEffect(() => {
    const onScroll = () => bar.current?.toggleAttribute('data-scrolled', window.scrollY > 8);
    const close = () => menu.current?.removeAttribute('open');
    const onKey = (e) => {
      if (e.key === 'Escape' && menu.current?.open) {
        close();
        menu.current.querySelector('summary').focus();
      }
    };
    const onClick = (e) => {
      if (menu.current?.open && (!menu.current.contains(e.target) || e.target.closest('a'))) close();
    };
    onScroll();
    window.addEventListener('scroll', onScroll, { passive: true });
    document.addEventListener('keydown', onKey);
    document.addEventListener('click', onClick);
    return () => {
      window.removeEventListener('scroll', onScroll);
      document.removeEventListener('keydown', onKey);
      document.removeEventListener('click', onClick);
    };
  }, []);

  const links = LINKS.flatMap(([text, href]) => {
    if (home && href === '/#get') {
      return [
        <a key="d" className="lnk only-d" href="#get"><span>{text}</span></a>,
        <a key="m" className="lnk only-m" href="#m-get"><span>{text}</span></a>,
      ];
    }
    return (
      <a key={href} className="lnk" href={href} aria-current={current === href ? 'page' : undefined}>
        <span>{text}</span>
      </a>
    );
  });

  return (
    <>
      <a className="skip" href="#content">Skip to content</a>
      <header className="sh" ref={bar}>
        <div className="sh-in">
          <a className="sh-brand" href="/">
            <Crown />
            <span>Cleophis</span>
          </a>
          <nav className="sh-links" aria-label="Main">{links}</nav>
          <div className="sh-end">
            <a className="btn btn-sm" href="/download" aria-current={current === '/download' ? 'page' : undefined}>
              Download
            </a>
            <details className="sh-menu" ref={menu}>
              <summary>
                <span className="sh-bars" aria-hidden="true" />
                Menu
              </summary>
              <nav className="sh-panel" aria-label="Menu">{links}</nav>
            </details>
          </div>
        </div>
      </header>
    </>
  );
}
