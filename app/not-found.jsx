import './fonts.css';
import './not-found.css';
import BrandMark from '../components/BrandMark';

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
    <div className="nf">
      <header className="nf-top">
        <a className="nf-brand" href="/">
          <BrandMark />
          <span>Cleophis</span>
        </a>
        <a className="nf-btn" href="/download">
          Download
        </a>
      </header>
      <main className="nf-main">
        <img className="nf-plate" src="/home/plate.svg" alt="" width="420" height="460" />
        <p className="nf-code">404</p>
        <h1>That page isn’t on the shelf.</h1>
        <p className="nf-lede">
          The address may be mistyped, or the page may have moved. Here is where most people are headed:
        </p>
        <ul className="nf-places">
          {PLACES.map(([t, h, d]) => (
            <li key={h}>
              <a href={h}>{t}</a>
              <span>{d}</span>
            </li>
          ))}
        </ul>
        <p className="nf-small">
          Still lost? Write to <a href="mailto:hello@cleophis.com">hello@cleophis.com</a> and a person will point the
          way.
        </p>
      </main>
    </div>
  );
}
