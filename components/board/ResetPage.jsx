'use client';

import { useState } from 'react';
import { supabase } from '../../lib/supabase';
import { useSession } from '../../lib/board';
import Field, { focusField } from '../Field';
import Chrome from './Chrome';

// Opened from the reset email, which signs the person in for recovery.
export default function ResetPage() {
  const session = useSession();
  const [pw, setPw] = useState('');
  const [pw2, setPw2] = useState('');
  const [err, setErr] = useState('');
  const [at, setAt] = useState(''); // the field the message belongs to, or empty for the whole form
  const [done, setDone] = useState(false);
  const [busy, setBusy] = useState(false);

  const fail = (id, msg) => {
    setErr(msg);
    setAt(id);
    focusField(id);
  };
  const type = (put) => (e) => {
    put(e.target.value);
    setErr('');
    setAt('');
  };

  const submit = async (e) => {
    e.preventDefault();
    if (busy) return;
    if (pw.length < 8) return fail('npw', 'Use a password of 8 or more characters.');
    if (pw !== pw2) return fail('npw2', 'The two passwords do not match.');
    setBusy(true);
    const { error } = await supabase.auth.updateUser({ password: pw });
    setBusy(false);
    if (error) return setErr(error.message);
    setDone(true);
  };

  return (
    <Chrome session={session} narrow>
      <div className="card bd-stack">
        <h1>Choose a new password</h1>
        {session === undefined && <p className="bd-muted">One moment…</p>}
        {session === null && (
          <p className="msg">This link has expired or was already used. <a href="/signin">Ask for a new one</a>.</p>
        )}
        {session && done && (
          <p className="msg msg-ok" role="status">Your password is changed. <a href="/feedback">Go to the board</a></p>
        )}
        {session && !done && (
          <form className="bd-stack" onSubmit={submit} noValidate>
            <Field id="npw" label="New password" type="password" autoComplete="new-password" value={pw} onChange={type(setPw)} error={at === 'npw' && err} />
            <Field id="npw2" label="Confirm new password" type="password" autoComplete="new-password" value={pw2} onChange={type(setPw2)} error={at === 'npw2' && err} />
            {err && !at && <p className="msg msg-err" role="alert">{err}</p>}
            <button type="submit" className="btn" disabled={busy}>{busy ? 'Saving…' : 'Save new password'}</button>
          </form>
        )}
      </div>
    </Chrome>
  );
}
