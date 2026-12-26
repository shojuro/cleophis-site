import { preload } from 'react-dom';
import './founding.css';
import FoundingForm from '../../components/FoundingForm';
import SiteFooter from '../../components/SiteFooter';
import SiteHeader from '../../components/SiteHeader';

// The founding-families email page. Signups go through /api/beta into the Supabase
// "signups" table with role "Founding families" (plus the ?ref= or ?utm_source= tag, if any).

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
  // the $5 is the largest thing on a phone's first screen, so its font loads with the first two
  preload('/fonts/source-serif-4-latin-600-normal.woff2', { as: 'font', type: 'font/woff2', crossOrigin: 'anonymous' });
  return (
    <div className="site fp">
      <SiteHeader />

      <main id="content" tabIndex={-1}>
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

        <div className="fp-copy">
          <h1>Be one of the first hundred families.</h1>
          <p className="lede">
            Cleophis is a patient tutor that lives on your family’s own computer. It works without the internet, and
            nothing your child types ever leaves the house.
          </p>

          <section className="card fp-offer" aria-label="Founding-family price">
            <p className="price">
              <s>
                <span className="sr">Regular price </span>$10
              </s>
              <b>
                <span className="sr">Founding price </span>$5
              </b>
              <span>a month</span>
            </p>
            <p className="fp-terms">
              The first 100 families to subscribe keep $5 a month for as long as they stay. One subscription covers the
              whole family.
            </p>
            <FoundingForm />
          </section>

          <p className="fp-why">The name comes from Cleophis, the queen who defended Massaga and kept her throne.</p>
        </div>

        <p className="fp-foot">Windows 10 or newer today.</p>
      </main>

      <SiteFooter>Downloaded, not streamed. © 2026 Cleophis</SiteFooter>
    </div>
  );
}
