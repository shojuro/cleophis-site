import '../fonts.css';
import './how.css';
import BrandMark from '../../components/BrandMark';

export const metadata = {
  title: 'How Cleophis works',
  description:
    'Downloaded, not streamed: a patient tutor that runs on your own computer. What is inside, where it runs, which subjects are on the shelf, and who built it.',
  alternates: { canonical: '/how-it-works' },
  openGraph: {
    title: 'How Cleophis works',
    description: 'A patient tutor that runs on your own computer, with nothing sent anywhere.',
    url: 'https://www.cleophis.com/how-it-works',
    siteName: 'Cleophis',
    type: 'website',
    images: [{ url: '/home/og.jpg', width: 1200, height: 630 }],
  },
};

const STUDY = [
  ['Teach it from your own books', 'Turn your materials into knowledge packs. The tutor answers from them and cites its sources, or says honestly when the answer isn’t in there.'],
  ['Bring your files', 'PDFs, Word docs, EPUBs, text and notes: if it’s readable, it can join the library.'],
  ['Private folders', 'Keep chats organized by kid, class or project, with search and archive for when things pile up.'],
  ['Your chats, yours to keep', 'Export any conversation whenever you like. Nothing is locked in, because nothing ever left your device.'],
];

const SHELF = [
  ['Algebra I', 'On the shelf now', '#7E2A2E'],
  ['Pre-Algebra', 'Coming next', '#5E4026'],
  ['Geometry', 'Coming next', '#2E2620'],
  ['SAT Math', 'Coming next', '#123C69'],
  ['English', 'Coming next', '#5E4026'],
];

const LINKS = [
  ['Download', '/download'],
  ['Feedback', '/feedback'],
  ['Privacy', '/privacy'],
  ['For co-ops', '/co-ops'],
  ['For investors', '/investors'],
  ['Have a code?', '/download#code'],
  ['Contact: hello@cleophis.com', 'mailto:hello@cleophis.com'],
];

export default function Page() {
  return (
    <div className="hw">
      <header className="hw-top">
        <a className="hw-brand" href="/">
          <BrandMark />
          <span>Cleophis</span>
        </a>
        <nav aria-label="Main" className="hw-nav">
          <a href="/#get">Pricing</a>
          <a className="hw-btn" href="/download">
            Download
          </a>
        </nav>
      </header>

      <main>
        <section className="hw-hero">
          <img className="hw-plate" src="/home/plate.svg" alt="" width="420" height="460" />
          <h1>How Cleophis works.</h1>
          <p className="hw-lede">
            A patient tutor, downloaded to your own computer. Here is where it runs, what your family can keep in it,
            which subjects are on the shelf, and who built it.
          </p>
        </section>

        <section className="hw-sec" aria-labelledby="h-device">
          <h2 id="h-device">Downloaded, not streamed.</h2>
          <p>
            Most AI tutors live in a data center. Your child reaches them through the internet, and their questions
            travel with them. Cleophis works the way software used to: you download it, and it’s yours. The tutor
            itself, the AI, is installed on your computer, sized to fit the memory it has. That’s why tutoring works
            with no Wi-Fi, and why the conversations never leave the house.
          </p>
          <div className="hw-pair">
            <div className="hw-card hw-dim">
              <span className="hw-k">Cloud AI</span>
              <p>Questions travel to someone else’s computer.</p>
            </div>
            <div className="hw-card">
              <span className="hw-k">Cleophis</span>
              <p>The tutor lives on yours.</p>
            </div>
          </div>
        </section>

        <section className="hw-sec" aria-labelledby="h-private">
          <h2 id="h-private">Their questions never leave the house.</h2>
          <p>
            What your student types never leaves the device. The tutor runs on your own computer, so their questions,
            homework and conversations have nowhere else to go. The app never reports back to us on how it is used.
            Your account is only a key: it signs you in and manages your subscription.
          </p>
          <p className="hw-proof">The proof: turn off your Wi-Fi. It still works.</p>
          <p className="hw-small">Conversations stay on the device. No tracking. No usage reports.</p>
        </section>

        <section className="hw-sec" aria-labelledby="h-study">
          <h2 id="h-study">Their books, their notes, their tutor.</h2>
          <p>
            Cleophis is a whole study space your family fills with its own materials. And like everything else, it all
            stays on the device.
          </p>
          <ul className="hw-grid">
            {STUDY.map(([t, d]) => (
              <li key={t}>
                <h3>{t}</h3>
                <p>{d}</p>
              </li>
            ))}
          </ul>
        </section>

        <section className="hw-sec" aria-labelledby="h-subjects">
          <h2 id="h-subjects">Built subject by subject, on purpose.</h2>
          <p>
            Each subject is its own specialist: a tutor trained deeply for that one topic. The library keeps growing,
            and every tutor in it is part of the same subscription.
          </p>
          <ul className="hw-shelf" aria-label="Subjects">
            {SHELF.map(([t, s, c]) => (
              <li key={t} className={s === 'On the shelf now' ? 'on' : ''}>
                <span className="hw-spine" style={{ background: c }} aria-hidden="true" />
                <span className="hw-st">{t}</span>
                <span className="hw-ss">{s}</span>
              </li>
            ))}
          </ul>
        </section>

        <section className="hw-sec" aria-labelledby="h-who">
          <h2 id="h-who">Who built it.</h2>
          <p>
            Patrick Jackson, founder. The teacher and the builder are the same person. “I have taught and tutored
            students from kindergarten to age 77, and I have seen what extra one-on-one help does for a student. I have
            also watched children’s privacy get traded away to provide it. Cleophis is that extra help without the
            trade.”
          </p>
          <dl className="hw-cred">
            <div>
              <dt>Educator and builder</dt>
              <dd>10 years of classroom teaching, 5 years of private tutoring, and built the working offline tutor solo.</dd>
            </div>
            <div>
              <dt>Field IT and operations</dt>
              <dd>
                Former U.S. military IT lead (deployed 2,000+ hospital and clinic computers) and forward-deployed Marine
                Expeditionary Unit medical logistics coordinator.
              </dd>
            </div>
          </dl>
          <p className="hw-small">
            Write to Patrick: <a href="mailto:cleophis.actual@cleophis.com">cleophis.actual@cleophis.com</a>
          </p>
        </section>

        <section className="hw-cta" aria-labelledby="h-cta">
          <h2 id="h-cta">Founding families pay $5 a month.</h2>
          <p>
            For the first 100 families to subscribe, for as long as they stay. Free to install on Windows 10 or newer
            with 4 GB of memory.
          </p>
          <div className="hw-actions">
            <a className="hw-btn" href="/download">
              Download for Windows
            </a>
            <a href="/#get">See pricing</a>
          </div>
        </section>
      </main>

      <footer className="hw-foot">
        <nav aria-label="Footer">
          {LINKS.map(([t, h]) => (
            <a key={h} href={h}>
              {t}
            </a>
          ))}
        </nav>
        <p className="hw-small">Downloaded, not streamed. © 2026 Cleophis</p>
      </footer>
    </div>
  );
}
