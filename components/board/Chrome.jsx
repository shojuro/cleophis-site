'use client';

import { supabase } from '../../lib/supabase';
import Plate from '../Plate';
import SiteFooter from '../SiteFooter';
import SiteHeader from '../SiteHeader';

// Shared frame for the board, account and sign-in pages. `session` is undefined while it is being
// looked up, null when signed out. `narrow` is a single column with the drawing beside it.
export default function Chrome({ session, current, narrow, children }) {
  const signOut = async () => {
    await supabase.auth.signOut();
    window.location.href = '/';
  };
  return (
    <div className="site bd">
      <SiteHeader current={current && '/' + current} session={session === undefined ? false : session} onSignOut={signOut} />
      <main id="content" tabIndex={-1}>
        {narrow && <Plate />}
        <div className={'bd-main' + (narrow ? ' bd-narrow' : '')}>{children}</div>
      </main>
      <SiteFooter>© 2026 Cleophis. What your student types in the app never leaves the device.</SiteFooter>
    </div>
  );
}
