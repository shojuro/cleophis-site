'use client';

import { useEffect, useRef, useState } from 'react';
import { saveSignup } from '../lib/site';
import { FieldError, focusField } from './Field';

const EMAIL = /^\S+@\S+\.\S+$/;
const SHARE_URL = 'https://www.cleophis.com/founding';

// Email form for the founding-families page. Saves through /api/beta with role
// "Founding families", tagged with ?ref= or ?utm_source= so each channel can be counted.
export default function FoundingForm() {
  const [status, setStatus] = useState('idle'); // idle | sending | done | bad (no usable address) | error
  const [copied, setCopied] = useState(false);
  const tag = useRef('');
  const doneBox = useRef(null);

  useEffect(() => {
    const q = new URLSearchParams(window.location.search);
    tag.current = (q.get('ref') || q.get('utm_source') || '').replace(/[^\w.\- ]/g, '').slice(0, 40);
  }, []);

  useEffect(() => {
    if (status === 'done') doneBox.current?.focus();
  }, [status]);

  async function onSubmit(e) {
    e.preventDefault();
    const email = String(new FormData(e.currentTarget).get('email') || '').trim();
    if (!EMAIL.test(email)) {
      setStatus('bad');
      focusField('fp-email');
      return;
    }
    setStatus('sending');
    try {
      await saveSignup({ email, role: 'Founding families' + (tag.current ? ` (${tag.current})` : '') });
      setStatus('done');
    } catch {
      setStatus('error');
    }
  }

  async function share() {
    try {
      if (navigator.share && window.matchMedia('(pointer: coarse)').matches) {
        await navigator.share({ title: 'Cleophis founding families', url: SHARE_URL });
        return;
      }
      await navigator.clipboard.writeText(SHARE_URL);
      setCopied(true);
    } catch {
      // Sharing was cancelled or the clipboard is unavailable; nothing to do.
    }
  }

  if (status === 'done') {
    return (
      <div className="fp-done" ref={doneBox} tabIndex={-1} role="status">
        <p className="fp-done-head">You’re on the list.</p>
        <p>We’ll write to you once, the day founding spots open.</p>
        <button type="button" className="btn btn-line" onClick={share}>
          {copied ? 'Link copied' : 'Send this to another family'}
        </button>
      </div>
    );
  }

  return (
    <form className="fp-form fld" onSubmit={onSubmit} noValidate>
      <label htmlFor="fp-email">Your email</label>
      <div className="fp-row">
        <input
          id="fp-email"
          name="email"
          type="email"
          required
          maxLength={320}
          autoComplete="email"
          inputMode="email"
          placeholder="you@example.com"
          aria-invalid={status === 'bad' || undefined}
          aria-describedby={status === 'bad' ? 'fp-email-err fp-note' : 'fp-note'}
          onChange={() => status === 'bad' && setStatus('idle')}
        />
        <button type="submit" className="btn" disabled={status === 'sending'}>
          {status === 'sending' ? 'Saving…' : 'Email me first'}
        </button>
      </div>
      {status === 'bad' && <FieldError id="fp-email">Enter your email address.</FieldError>}
      {status === 'error' ? (
        <p id="fp-note" className="msg msg-err" role="alert">
          That didn’t go through. Please try again, or write to hello@cleophis.com.
        </p>
      ) : (
        <p id="fp-note" className="fld-hint">
          One email, the day spots open. No newsletter, and we never share your address.
        </p>
      )}
    </form>
  );
}
