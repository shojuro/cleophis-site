'use client';

import { useEffect, useState } from 'react';
import { MSI_HREF, saveSignup } from '../lib/site';
import Field, { focusField } from './Field';
import Plate from './Plate';
import SiteFooter from './SiteFooter';
import SiteHeader from './SiteHeader';

function detectPlatform() {
  const ua = navigator.userAgent || '';
  if (/Android|iPhone|iPad|iPod|Mobile/i.test(ua)) return 'Phone';
  if (/Mac/i.test(ua)) return 'Mac';
  if (/Linux|CrOS/i.test(ua)) return 'Linux';
  return 'Windows';
}

const EMAIL = /^\S+@\S+\.\S+$/;

export default function DownloadPage() {
  const [s, setS] = useState({ plat: 'Windows', got: false, email: '', err: '', sent: false, busy: false });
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
      set({ err: 'Enter your email address.' });
      focusField('em');
      return;
    }
    set({ busy: true });
    try {
      await saveSignup({ email: s.email.trim(), role: phone ? 'Download link (phone visitor)' : 'Waitlist: ' + p });
      set({ sent: true, err: '', busy: false });
    } catch {
      set({ err: 'That did not send. Please try again, or write to hello@cleophis.com.', busy: false });
    }
  };

  return (
    <div className="site">
      <SiteHeader current="/download" />

      <main id="content" tabIndex={-1}>
        <Plate />
        <div className="dl-cols">
          <section aria-labelledby="dl-title">
            <h1 id="dl-title">{title}</h1>

            {win && (
              <div className="dl-stack">
                <p className="lede">Free to install. You pay inside the app when you pick your first subject.</p>
                <a href={MSI_HREF} onClick={() => set({ got: true })} className="btn">
                  Download for Windows <span aria-hidden="true">↓</span>
                </a>
                <p className="note">CleophisSetup.msi · Windows 10 or newer · 4 GB of memory or more</p>
                <p className="msg">
                  Cleophis is new, so Windows may show a “Windows protected your PC” box when you open the installer.
                  Choose <strong>More info</strong>, then <strong>Run anyway</strong>.
                </p>
                {s.got && (
                  <div role="status" className="card card-key dl-after">
                    <p className="dl-ok">Your download has started. If it did not, use the button again.</p>
                    <h2>Three steps once it is installed</h2>
                    <ol>
                      <li>
                        <span className="num" aria-hidden="true">1</span>
                        <span>Open Cleophis and create your account.</span>
                      </li>
                      <li>
                        <span className="num" aria-hidden="true">2</span>
                        <span>Pick Algebra I and subscribe. The founding price is applied for you.</span>
                      </li>
                      <li>
                        <span className="num" aria-hidden="true">3</span>
                        <span>Type in or photograph the first problem your student is stuck on.</span>
                      </li>
                    </ol>
                  </div>
                )}
                <a className="lnk lnk-line" href="#other">
                  <span>Other platforms</span>
                </a>
              </div>
            )}

            {!win && (
              <div className="dl-stack">
                <p className="lede">{blurb}</p>
                {!s.sent && (
                  <form className="dl-form" onSubmit={send} noValidate>
                    <Field
                      id="em"
                      label={label}
                      type="email"
                      autoComplete="email"
                      inputMode="email"
                      placeholder="you@example.com"
                      value={s.email}
                      onChange={(e) => set({ email: e.target.value, err: '' })}
                      error={s.err}
                      hint="A thank-you now, then one email when it is ready. No newsletter."
                    />
                    <button type="submit" className="btn" disabled={s.busy}>
                      {cta}
                    </button>
                  </form>
                )}
                {s.sent && (
                  <p role="status" className="msg msg-ok">
                    {thanks}
                  </p>
                )}
              </div>
            )}
          </section>

          <aside className="dl-side" aria-label="Pricing and help">
            <div className="card card-key">
              <h2 className="kick">Founding families</h2>
              <p className="price">
                <s>
                  <span className="sr">Regular price </span>$10
                </s>
                <b>
                  <span className="sr">Founding price </span>$5
                </b>
                <span>a month</span>
              </p>
              <p>
                For the first 100 families, for as long as you stay subscribed. After the first 100, it is $10 a month. The
                price is applied automatically when you subscribe in the app.
              </p>
            </div>
            <div id="code" className="card">
              <h2>Have an access code?</h2>
              <p>
                Investors and beta testers: download as usual, then choose “Have a code?” on the payment screen inside the
                app. Nothing to pay.
              </p>
            </div>
            <div id="other" className="card">
              <h2>Platforms</h2>
              <p>Windows is available now. Mac, Linux and Android are on the way.</p>
            </div>
          </aside>
        </div>
      </main>

      <SiteFooter>Downloaded, not streamed. © 2026 Cleophis</SiteFooter>
    </div>
  );
}
