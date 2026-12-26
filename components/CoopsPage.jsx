'use client';

import { useState } from 'react';
import { saveSignup } from '../lib/site';
import Field, { focusField } from './Field';
import Plate from './Plate';
import SiteFooter from './SiteFooter';
import SiteHeader from './SiteHeader';

const EMAIL = /^\S+@\S+\.\S+$/;

const STEPS = [
  ['Tell us about your co-op.', 'A few details in the form, and we reply personally.'],
  ['We send an access code for each family.', 'Pilot families use Cleophis free for the length of the pilot.'],
  ['Each family installs it at home.', 'They download it on their own Windows PC and enter the code in the app.'],
];

export default function CoopsPage() {
  const [s, setS] = useState({ name: '', coop: '', families: '', email: '', err: '', at: '', sent: false, busy: false });
  const field = (k) => (e) => setS((old) => ({ ...old, [k]: e.target.value, err: '', at: '' }));
  const { name, coop, families, email, err, at, sent } = s;

  const send = async (e) => {
    e.preventDefault();
    if (s.busy) return;
    const fail = (id, msg) => {
      setS((o) => ({ ...o, err: msg, at: id }));
      focusField(id);
    };
    if (!name.trim()) return fail('nm', 'Enter your name and your co-op’s name.');
    if (!coop.trim()) return fail('cp', 'Enter your name and your co-op’s name.');
    if (!families) return fail('fam', 'Choose about how many families.');
    if (!EMAIL.test(email.trim())) return fail('em', 'Enter your email address.');
    setS((o) => ({ ...o, busy: true }));
    try {
      await saveSignup({ name: name.trim(), email: email.trim(), role: ('Co-op: ' + coop.trim()).slice(0, 80) + ' (' + families + ')' });
      setS((o) => ({ ...o, sent: true, busy: false }));
    } catch {
      setS((o) => ({ ...o, busy: false, at: '', err: 'That did not send. Please try again, or write to hello@cleophis.com.' }));
    }
  };

  return (
    <div className="site">
      <SiteHeader current="/co-ops" />

      <main id="content" tabIndex={-1}>
        <Plate />
        <div className="cp-cols">
          <div className="cp-copy">
            <p className="kick">For homeschool co-ops</p>
            <h1>Bring Cleophis to your co-op.</h1>
            <p className="lede">
              Cleophis is an offline tutor that runs on each family’s own computer. What students type never leaves the
              device, so there are no student accounts for you to manage and no data for the co-op to look after. We are
              running a small number of group pilots with co-ops this season.
            </p>
            <ol className="cp-steps">
              {STEPS.map(([t, d], i) => (
                <li key={t}>
                  <span className="num" aria-hidden="true">{i + 1}</span>
                  <strong>{t}</strong>
                  <span>{d}</span>
                </li>
              ))}
            </ol>
            <p className="note">
              Just one family? <a href="/download">Download Cleophis</a>
            </p>
          </div>

          <div className="card card-key cp-card">
            {!sent && (
              <form className="cp-form" onSubmit={send} noValidate>
                <h2>Tell us about your co-op</h2>
                <Field id="nm" label="Your name" type="text" autoComplete="name" value={name} onChange={field('name')} error={at === 'nm' && err} />
                <Field id="cp" label="Co-op name" type="text" autoComplete="organization" value={coop} onChange={field('coop')} error={at === 'cp' && err} />
                <Field id="fam" label="About how many families?" as="select" value={families} onChange={field('families')} error={at === 'fam' && err}>
                  <option value="">Choose one</option>
                  <option>Under 10</option>
                  <option>10 to 25</option>
                  <option>26 to 50</option>
                  <option>More than 50</option>
                </Field>
                <Field id="em" label="Email" type="email" autoComplete="email" inputMode="email" value={email} onChange={field('email')} error={at === 'em' && err} />
                {err && !at && (
                  <p role="alert" className="msg msg-err">
                    {err}
                  </p>
                )}
                <button type="submit" className="btn" disabled={s.busy}>
                  Ask about a pilot
                </button>
                <p className="note">A person replies, usually within two days. We do not add you to a mailing list.</p>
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
        </div>
      </main>

      <SiteFooter>Downloaded, not streamed. © 2026 Cleophis. All rights reserved.</SiteFooter>
    </div>
  );
}
