import localFont from 'next/font/local';
import './founding.css';
import BrandMark from '../../components/BrandMark';
import FoundingForm from '../../components/FoundingForm';

// The founding-families email page. Signups go through /api/beta into the Supabase
// "signups" table with role "Founding families" (plus the ?ref= or ?utm_source= tag, if any).

const display = localFont({
  src: [
    { path: './fonts/cormorant-garamond-latin-500-normal.woff2', weight: '500', style: 'normal' },
    { path: './fonts/cormorant-garamond-latin-500-italic.woff2', weight: '500', style: 'italic' },
  ],
  variable: '--fp-display',
  display: 'swap',
});

const text = localFont({
  src: [
    { path: './fonts/source-sans-3-latin-400-normal.woff2', weight: '400', style: 'normal' },
    { path: './fonts/source-sans-3-latin-600-normal.woff2', weight: '600', style: 'normal' },
  ],
  variable: '--fp-text',
  display: 'swap',
});

const TITLE = 'Be one of the first hundred families · Cleophis';
const DESCRIPTION =
  'The first 100 families to subscribe pay $5 a month instead of $10, for as long as they stay. Leave your email and we will write once, the day spots open.';

export const metadata = {
  title: TITLE,
  description: DESCRIPTION,
  alternates: { canonical: '/founding' },
  openGraph: {
    title: 'Be one of the first hundred families',
    description: DESCRIPTION,
    url: 'https://www.cleophis.com/founding',
    siteName: 'Cleophis',
    type: 'website',
  },
  twitter: {
    card: 'summary_large_image',
    title: 'Be one of the first hundred families',
    description: DESCRIPTION,
  },
};

export default function Page() {
  return (
    <div className={`fp ${display.variable} ${text.variable}`}>
      <picture className="fp-art">
        <source media="(min-width: 1100px)" srcSet="/founding/scene.webp" />
        <img
          src="/founding/scene-phone.webp"
          width="880"
          height="850"
          alt="A laptop running Cleophis on a wooden desk, beside a leather book titled Cleophis, Queen of Massaga, and a clay jar of scrolls."
          fetchPriority="high"
        />
      </picture>

      <header className="fp-top">
        <a className="fp-brand" href="/">
          <BrandMark />
          <span>Cleophis</span>
        </a>
        <a className="fp-how" href="/">
          How it works
        </a>
      </header>

      <main className="fp-copy">
        <h1>Be one of the first hundred families.</h1>
        <p className="fp-lede">
          Cleophis is a patient tutor that lives on your family’s own computer. It works without the internet, and
          nothing your child types ever leaves the house.
        </p>

        <section className="fp-offer" aria-label="Founding-family price">
          <p className="fp-price">
            <s className="fp-was">
              <span className="fp-sr">Regular price </span>$10
            </s>
            <b>
              <span className="fp-sr">Founding price </span>$5
            </b>
            <span className="fp-per">a month</span>
          </p>
          <p className="fp-terms">
            The first 100 families to subscribe keep $5 a month for as long as they stay. One subscription covers the
            whole family.
          </p>
          <FoundingForm />
        </section>

        <p className="fp-why">The name comes from Cleophis, the queen who defended Massaga and kept her throne.</p>
      </main>

      <footer className="fp-foot">
        <span>Windows 10 or newer today.</span>
        <a href="mailto:hello@cleophis.com">hello@cleophis.com</a>
        <a href="/privacy">Privacy</a>
      </footer>
    </div>
  );
}
