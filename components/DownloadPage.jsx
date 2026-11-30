'use client';

import { useEffect, useState } from 'react';
import { MSI_HREF, saveSignup } from '../lib/site';
import BrandMark from './BrandMark';

function detectPlatform() {
  const ua = navigator.userAgent || '';
  if (/Android|iPhone|iPad|iPod|Mobile/i.test(ua)) return 'Phone';
  if (/Mac/i.test(ua)) return 'Mac';
  if (/Linux|CrOS/i.test(ua)) return 'Linux';
  return 'Windows';
}

const EMAIL = /^\S+@\S+\.\S+$/;

const LINKS = [
  ['How it works', '/how-it-works'],
  ['Feedback', '/feedback'],
  ['Privacy', '/privacy'],
  ['For co-ops', '/co-ops'],
  ['For investors', '/investors'],
  ['Have a code?', '#code'],
  ['Contact: hello@cleophis.com', 'mailto:hello@cleophis.com'],
];

export default function DownloadPage() {
  const [s, setS] = useState({ plat: 'Windows', got: false, email: '', err: false, sent: false, busy: false });
  const set = (patch) => setS((old) => ({ ...old, ...patch }));
  useEffect(() => {
    set({ plat: detectPlatform() });
  }, []);

  const p = s.plat;
  const win = p === 'Windows';
  const phone = p === 'Phone';
  const title = win ? 'Download Cleophis' : phone ? 'Cleophis installs on a Windows PC' : 'Cleophis for ' + p + ' is on the way';
  const blurb = phone
    ? 'Leave your email and we will send you the download link to open on your computer. An Android app is on the way.'
    : 'It is not ready yet. Leave your email and we will write once, when the ' + p + ' version can be downloaded.';
  const label = phone ? 'Email me the download link' : 'Your email';
  const cta = s.busy ? 'Sending…' : phone ? 'Send me the link' : 'Email me when it is ready';
  const thanks = phone
    ? 'Got it. We will email you the download link for your Windows PC.'
    : 'Got it. We will email you when Cleophis for ' + p + ' is ready.';

  const send = async (e) => {
    e.preventDefault();
    if (s.busy) return;
    if (!EMAIL.test(s.email.trim())) {
      set({ err: true });
      return;
    }
    set({ busy: true });
    try {
      await saveSignup({ email: s.email.trim(), role: phone ? 'Download link (phone visitor)' : 'Waitlist: ' + p });
      set({ sent: true, err: false, busy: false });
    } catch {
      set({ err: true, busy: false });
    }
  };

  return (
    <div className="dl">
      <header className="dl-top">
        <a className="dl-brand" href="/">
          <BrandMark />
          <span>Cleophis</span>
        </a>
        <nav aria-label="Main" className="dl-nav">
          <a href="/how-it-works">How it works</a>
          <a href="/privacy">Privacy</a>
          <a href="/#get">Pricing</a>
          <a className="dl-btn dl-btn-sm" href="/download" aria-current="page">
            Download
          </a>
        </nav>
      </header>

      <main className="dl-main">
        <img className="dl-plate" src="/home/plate.svg" alt="" width="420" height="460" />

        <section className="dl-primary" aria-labelledby="dl-title">
          <h1 id="dl-title">{title}</h1>

          {win && (
            <div className="dl-stack">
              <p className="dl-lede">Free to install. You pay inside the app when you pick your first subject.</p>
              <a href={MSI_HREF} onClick={() => set({ got: true })} className="dl-btn dl-btn-lg">
                Download for Windows <span aria-hidden="true">↓</span>
              </a>
              <p className="dl-meta">CleophisSetup.msi · Windows 10 or newer · 4 GB of memory or more</p>
              <p className="dl-warn">
                Cleophis is new, so Windows may show a “Windows protected your PC” box when you open the installer.
                Choose <strong>More info</strong>, then <strong>Run anyway</strong>.
              </p>
              {s.got && (
                <div role="status" className="dl-after">
                  <p className="dl-ok">Your download has started. If it did not, use the button again.</p>
                  <h2>Three steps once it is installed</h2>
                  <ol>
                    <li>Open Cleophis and create your account.</li>
                    <li>Pick Algebra I and subscribe. The founding price is applied for you.</li>
                    <li>Type in or photograph the first problem your student is stuck on.</li>
                  </ol>
                </div>
              )}
              <a className="dl-other" href="#other">
                Other platforms
              </a>
            </div>
          )}

          {!win && (
            <div className="dl-stack">
              <p className="dl-lede">{blurb}</p>
              {!s.sent && (
                <form className="dl-form" onSubmit={send} noValidate>
                  <label htmlFor="em">{label}</label>
                  <input
                    id="em"
                    type="email"
                    autoComplete="email"
                    inputMode="email"
                    placeholder="you@example.com"
                    value={s.email}
                    onChange={(e) => set({ email: e.target.value, err: false })}
                    aria-invalid={s.err || undefined}
                    aria-describedby={s.err ? 'em-err' : 'em-note'}
                  />
                  {s.err && (
                    <p id="em-err" role="alert" className="dl-err">
                      Enter your email address.
                    </p>
                  )}
                  <button type="submit" className="dl-btn dl-btn-lg" disabled={s.busy}>
                    {cta}
                  </button>
                  <span id="em-note" className="dl-meta">
                    A thank-you now, then one email when it is ready. No newsletter.
                  </span>
                </form>
              )}
              {s.sent && (
                <p role="status" className="dl-sent">
                  {thanks}
                </p>
              )}
            </div>
          )}
        </section>

        <aside className="dl-side" aria-label="Pricing and help">
          <div className="dl-card dl-found">
            <span className="dl-k">Founding families</span>
            <p className="dl-price">
              <s>
                <span className="dl-sr">Regular price </span>$10
              </s>
              <b>
                <span className="dl-sr">Founding price </span>$5
              </b>
              <span>a month</span>
            </p>
            <p>
              For the first 100 families, for as long as you stay subscribed. After the first 100, it is $10 a month. The
              price is applied automatically when you subscribe in the app.
            </p>
          </div>
          <div className="dl-card">
            <h2>30-day money-back promise</h2>
            <p>
              If Cleophis is not right for your family in the first 30 days, write to{' '}
              <a href="mailto:hello@cleophis.com">hello@cleophis.com</a> and we refund you.
            </p>
          </div>
          <div id="code" className="dl-card">
            <h2>Have an access code?</h2>
            <p>
              Investors and beta testers: download as usual, then choose “Have a code?” on the payment screen inside the
              app. Nothing to pay.
            </p>
          </div>
          <div id="other" className="dl-card">
            <h2>Platforms</h2>
            <p>Windows is available now. Mac, Linux and Android are on the way.</p>
          </div>
        </aside>
      </main>

      <footer className="dl-foot">
        <nav aria-label="Footer">
          {LINKS.map(([t, h]) => (
            <a key={h} href={h}>
              {t}
            </a>
          ))}
        </nav>
        <p>Downloaded, not streamed. © 2026 Cleophis</p>
      </footer>
    </div>
  );
}
