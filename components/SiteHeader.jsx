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
// Pages that know who is signed in pass `session` (false until known) and `onSignOut`; /investors passes its own `items`
// and `action` in place of the site links and the Download button.
export default function SiteHeader({ current, home = false, session = null, onSignOut, items = LINKS, action }) {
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

  const links = items.flatMap(([text, href]) => {
    if (href === '/signin' && session !== null) {
      // Not known yet: hold the space, so the menu does not shift when the answer arrives.
      if (!session) return [<span key={href} className="lnk sh-wait" aria-hidden="true"><span>{text}</span></span>];
      return [
        <a key="/account" className="lnk" href="/account" aria-current={current === '/account' ? 'page' : undefined}>
          <span>Account</span>
        </a>,
        <button key="out" type="button" className="lnk" onClick={onSignOut}>
          <span>Sign out</span>
        </button>,
      ];
    }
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
            {action ? (
              <a className="btn btn-sm sh-wide" href={action[1]}>{action[0]}</a>
            ) : (
              <a className="btn btn-sm" href="/download" aria-current={current === '/download' ? 'page' : undefined}>
                Download
              </a>
            )}
            <details className="sh-menu" ref={menu}>
              <summary>
                <span className="sh-bars" aria-hidden="true" />
                Menu
              </summary>
              <nav className="sh-panel" aria-label="Menu">
                {links}
                {action && <a className="lnk sh-narrow" href={action[1]}><span>{action[0]}</span></a>}
              </nav>
            </details>
          </div>
        </div>
      </header>
    </>
  );
}
