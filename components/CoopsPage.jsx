'use client';

import { useState } from 'react';
import { saveSignup } from '../lib/site';
import BrandMark from './BrandMark';

const EMAIL = /^\S+@\S+\.\S+$/;

const STEPS = [
  ['Tell us about your co-op.', 'A few details in the form, and we reply personally.'],
  ['We send an access code for each family.', 'Pilot families use Cleophis free for the length of the pilot.'],
  ['Each family installs it at home.', 'They download it on their own Windows PC and enter the code in the app.'],
];

const FOOT = [
  ['Download', '/download'],
  ['How it works', '/how-it-works'],
  ['Feedback', '/feedback'],
  ['Privacy', '/privacy'],
  ['For co-ops', '/co-ops'],
  ['For investors', '/investors'],
  ['Have a code?', '/download#code'],
  ['Contact: hello@cleophis.com', 'mailto:hello@cleophis.com'],
];

export default function CoopsPage() {
  const [s, setS] = useState({ name: '', coop: '', families: '', email: '', err: '', sent: false, busy: false });
  const field = (k) => (e) => setS((old) => ({ ...old, [k]: e.target.value, err: '' }));
  const { name, coop, families, email, err, sent } = s;

  const send = async (e) => {
    e.preventDefault();
    if (s.busy) return;
    let msg = '';
    if (!name.trim() || !coop.trim()) msg = 'Enter your name and your co-op’s name.';
    else if (!families) msg = 'Choose about how many families.';
    else if (!EMAIL.test(email.trim())) msg = 'Enter your email address.';
    if (msg) {
      setS((o) => ({ ...o, err: msg }));
      return;
    }
    setS((o) => ({ ...o, busy: true }));
    try {
      await saveSignup({ name: name.trim(), email: email.trim(), role: ('Co-op: ' + coop.trim()).slice(0, 80) + ' (' + families + ')' });
      setS((o) => ({ ...o, sent: true, busy: false }));
    } catch {
      setS((o) => ({ ...o, busy: false, err: 'That did not send. Please try again, or write to hello@cleophis.com.' }));
    }
  };

  return (
    <div className="cp">
      <header className="cp-top">
        <a className="cp-brand" href="/">
          <BrandMark />
          <span>Cleophis</span>
        </a>
        <nav aria-label="Main" className="cp-nav">
          <a href="/how-it-works">How it works</a>
          <a href="/privacy">Privacy</a>
          <a href="/how-it-works#h-subjects">Subjects</a>
          <a href="/#get">Pricing</a>
          <a href="/investors">Investors</a>
          <a href="/download" className="cp-navbtn">
            Download
          </a>
        </nav>
      </header>

      <main className="cp-main">
        <img className="cp-plate" src="/home/plate.svg" alt="" width="420" height="460" />
        <div className="cp-copy">
          <p className="cp-k">For homeschool co-ops</p>
          <h1>Bring Cleophis to your co-op.</h1>
          <p className="cp-lede">
            Cleophis is an offline tutor that runs on each family’s own computer. What students type never leaves the
            device, so there are no student accounts for you to manage and no data for the co-op to look after. We are
            running a small number of group pilots with co-ops this season.
          </p>
          <ol className="cp-steps">
            {STEPS.map(([t, d]) => (
              <li key={t}>
                <strong>{t}</strong>
                <span>{d}</span>
              </li>
            ))}
          </ol>
          <p className="cp-small">
            Just one family? <a href="/download">Download Cleophis</a>
          </p>
        </div>

        <div className="cp-card">
          {!sent && (
            <form className="cp-form" onSubmit={send} noValidate>
              <h2>Tell us about your co-op</h2>
              <div className="cp-field">
                <label htmlFor="nm">Your name</label>
                <input id="nm" type="text" autoComplete="name" value={name} onChange={field('name')} />
              </div>
              <div className="cp-field">
                <label htmlFor="cp">Co-op name</label>
                <input id="cp" type="text" autoComplete="organization" value={coop} onChange={field('coop')} />
              </div>
              <div className="cp-field">
                <label htmlFor="fam">About how many families?</label>
                <select id="fam" value={families} onChange={field('families')}>
                  <option value="">Choose one</option>
                  <option>Under 10</option>
                  <option>10 to 25</option>
                  <option>26 to 50</option>
                  <option>More than 50</option>
                </select>
              </div>
              <div className="cp-field">
                <label htmlFor="em">Email</label>
                <input id="em" type="email" autoComplete="email" inputMode="email" value={email} onChange={field('email')} />
              </div>
              {err && (
                <p role="alert" className="cp-err">
                  {err}
                </p>
              )}
              <button type="submit" className="cp-btn" disabled={s.busy}>
                Ask about a pilot
              </button>
              <p className="cp-small">A person replies, usually within two days. We do not add you to a mailing list.</p>
            </form>
          )}
          {sent && (
            <div role="status" className="cp-sent">
              <span className="cp-pill">Request sent</span>
              <h2>Thank you, {name}.</h2>
              <p>
                We will write to {email} about a pilot for {coop}.
              </p>
            </div>
          )}
        </div>
      </main>

      <footer className="cp-foot">
        <nav aria-label="Footer">
          {FOOT.map(([t, h]) => (
            <a key={h} href={h}>
              {t}
            </a>
          ))}
        </nav>
        <p>Downloaded, not streamed. © 2026 Cleophis. All rights reserved.</p>
      </footer>
    </div>
  );
}
