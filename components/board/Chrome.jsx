'use client';

import { supabase } from '../../lib/supabase';
import BrandMark from '../BrandMark';

const FOOT = [
  ['Download', '/download'],
  ['How it works', '/how-it-works'],
  ['Feedback', '/feedback'],
  ['Privacy and board rules', '/privacy'],
  ['For co-ops', '/co-ops'],
  ['For investors', '/investors'],
  ['Contact: hello@cleophis.com', 'mailto:hello@cleophis.com'],
];

// Shared header and footer for the board, account and sign-in pages.
export default function Chrome({ session, current, narrow, children }) {
  const signOut = async () => {
    await supabase.auth.signOut();
    window.location.href = '/';
  };
  return (
    <div className="bd">
      <header className="bd-hdr">
        <div className="bd-bar">
          <a href="/" className="bd-brand">
            <BrandMark />
            Cleophis
          </a>
          <nav className="bd-nav" aria-label="Main">
            <a href="/how-it-works">How it works</a>
            <a href="/feedback" aria-current={current === 'feedback' ? 'page' : undefined}>Feedback</a>
            {session ? (
              <>
                <a href="/account" aria-current={current === 'account' ? 'page' : undefined}>Account</a>
                <button type="button" className="bd-link" onClick={signOut}>Sign out</button>
              </>
            ) : (
              session === null && (
                <a href="/signin" aria-current={current === 'signin' ? 'page' : undefined}>Sign in</a>
              )
            )}
            <a href="/download" className="bd-navbtn">Download</a>
          </nav>
        </div>
      </header>
      <main className={'bd-main' + (narrow ? ' bd-narrow' : '')}>{children}</main>
      <footer className="bd-foot">
        <div>
          <nav aria-label="Footer">
            {FOOT.map(([t, h]) => (
              <a key={h} href={h}>{t}</a>
            ))}
          </nav>
          <p>© 2026 Cleophis. What your student types in the app never leaves the device.</p>
        </div>
      </footer>
    </div>
  );
}
