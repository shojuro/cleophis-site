import './not-found.css';
import SiteFooter from '../components/SiteFooter';
import SiteHeader from '../components/SiteHeader';
import Plate from '../components/Plate';

export const metadata = {
  title: 'Page not found · Cleophis',
  robots: { index: false, follow: true },
};

const PLACES = [
  ['The homepage', '/', 'The story of what Cleophis is.'],
  ['How it works', '/how-it-works', 'Where it runs, what is inside, who built it.'],
  ['Download', '/download', 'Free to install on Windows 10 or newer.'],
  ['Feedback board', '/feedback', 'Suggest a subject or a feature.'],
];

// Shown for any address on cleophis.com that does not exist.
export default function NotFound() {
  return (
    <div className="site">
      <SiteHeader />
      <main id="content" tabIndex={-1}>
        <Plate />
        <div className="hero">
          <p className="kick nf-code">404</p>
          <h1 className="hero-l">That page isn’t on the shelf.</h1>
          <p className="lede">
            The address may be mistyped, or the page may have moved. Here is where most people are headed:
          </p>
          <ul className="nf-places">
            {PLACES.map(([t, h, d]) => (
              <li key={h}>
                <a className="lnk" href={h}><span>{t}</span></a>
                <span>{d}</span>
              </li>
            ))}
          </ul>
          <p className="note">
            Still lost? Write to <a href="mailto:hello@cleophis.com">hello@cleophis.com</a> and a person will point the
            way.
          </p>
        </div>
      </main>

      <SiteFooter>Downloaded, not streamed. © 2026 Cleophis</SiteFooter>
    </div>
  );
}
