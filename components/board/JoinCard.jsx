'use client';

import { useState } from 'react';
import { joinBoard, friendly, POST_RULE } from '../../lib/board';
import Field, { FieldError, focusField } from '../Field';
import StaysDemo from './StaysDemo';

// First visit for a member: choose a public handle and agree to the board's ground rules.
export default function JoinCard({ onJoined }) {
  const [handle, setHandle] = useState('');
  const [adult, setAdult] = useState(false);
  const [err, setErr] = useState('');
  const [at, setAt] = useState(''); // the field the message belongs to, or empty for the whole form
  const [busy, setBusy] = useState(false);

  const fail = (id, msg) => {
    setErr(msg);
    setAt(id);
    focusField(id);
  };
  const clear = () => {
    setErr('');
    setAt('');
  };

  const submit = async (e) => {
    e.preventDefault();
    if (busy) return;
    const h = handle.trim();
    if (h.length < 3 || h.length > 30) return fail('hd', 'Choose a handle of 3 to 30 characters.');
    if (!adult) return fail('jadult', 'Tick the box to confirm you are the adult account holder.');
    setBusy(true);
    const { error } = await joinBoard(h, adult);
    setBusy(false);
    if (error) return setErr(friendly(error));
    onJoined(h);
  };

  return (
    <form className="card bd-stack" onSubmit={submit} noValidate>
      <h2>Join the board</h2>
      <p className="msg">
        The board is the one place where what you write leaves your device. Ideas and comments you post here are
        stored on Cleophis servers and shown to other signed-in families under your handle. Nothing from your
        tutoring sessions is ever sent here.
      </p>
      <p className="msg"><strong>What you say stays said.</strong> {POST_RULE} If you close your account, your posts remain, shown as “Former member”.</p>
      <StaysDemo />
      <Field id="hd" label="Your handle" type="text" autoComplete="off" maxLength={30} value={handle} onChange={(e) => { setHandle(e.target.value); clear(); }} error={at === 'hd' && err}
        hint="Shown beside what you post. Your email is never shown. Please do not use a child’s name." />
      <label className="bd-check">
        <input id="jadult" type="checkbox" checked={adult} onChange={(e) => { setAdult(e.target.checked); clear(); }} aria-invalid={at === 'jadult' || undefined} aria-describedby={at === 'jadult' ? 'jadult-err' : undefined} />
        <span>I am the adult account holder, I will not post children’s names or personal details, and I agree to the <a href="/privacy#board-rules" target="_blank" rel="noopener">board rules</a>.</span>
      </label>
      {at === 'jadult' && <FieldError id="jadult">{err}</FieldError>}
      {err && !at && <p className="msg msg-err" role="alert">{err}</p>}
      <button type="submit" className="btn" disabled={busy}>{busy ? 'Joining…' : 'Join the board'}</button>
    </form>
  );
}
