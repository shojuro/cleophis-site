import '../fonts.css';
import './investors.css';
import BrandMark from '../../components/BrandMark';

export const metadata = {
  title: 'For investors · Cleophis',
  description:
    'Cleophis is an offline algebra tutor for homeschool teens at $10 a month per family: a single, on-device AI tutor in place of a patchwork of workbooks and apps.',
};

const DECK = 'mailto:invest@cleophis.com';

// Content follows the pitch deck (v8.1). Update both together.
const STATS = [
  ['39M', 'students whose parents piece tutoring together themselves'],
  ['$16B', 'spent each year on the K–12 DIY patchwork, at most'],
  ['$100M+', 'starting market: grades 6–12 homeschoolers'],
  ['$10', 'a month per family'],
];

const SOLUTION_CARDS = [
  { big: '$10/mo', title: 'One price per family', desc: 'Human tutors run $40 to $80 an hour, per child.' },
  { big: '100% on-device', title: 'Private by design', desc: 'Khanmigo, ChatGPT and other cloud AI send student work to their servers. Cleophis does not.' },
  { big: 'Airplane mode', title: 'Distraction-free and offline', desc: 'No browser and no Wi-Fi needed, so there is nothing else on the screen to wander off to.' },
];

const HOW = [
  { title: 'Socratic guidance', desc: 'Walks through each step with math checked by a real calculator, never giving away the answer.' },
  { title: 'Practice till it sticks', desc: 'Generates targeted practice problems until the student solves them solo.' },
];

const GTM = [
  { phase: 'Now', when: 'Months 1–6', title: 'Homeschool beta and early adopters', desc: 'Onboard initial grades 6–12 homeschool families through direct outreach and warm introductions into active online homeschool groups, to validate retention.' },
  { phase: 'Next', when: 'Months 7–24', title: 'Co-op and parent content scaling', desc: 'Scale across online homeschool networks, co-ops, educational content and parent-led referrals as the full grades 6–12 library and test prep roll out.' },
  { phase: 'Later', when: 'Year 3+', title: 'Broader K–12 DIY market', desc: 'Expand beyond homeschooling into the $16B K–12 DIY market for everyday families seeking affordable, private tutoring.' },
];

const COMPETE_COLS = ['Cleophis', 'Khanmigo', 'ChatGPT / cloud AI', 'Human tutors'];
const COMPETE_ROWS = [
  ['Family price', '$10 / mo', '$4 / mo', '$0 – $20 / mo (per user)', '$40 – $80 / hr (per kid)'],
  ['Data privacy', '100% on-device', 'Cloud servers', 'Cloud servers', 'In-person / Zoom'],
  ['Distraction-free and offline', 'Works in airplane mode', 'Requires browser + Wi-Fi', 'Requires browser + Wi-Fi', 'Scheduled sessions'],
  ['Teaching approach', 'Socratic + calculator + practice', 'Socratic', 'Gives direct answers', 'Varies by tutor'],
];

const TEAM = [
  { title: 'Educator & Builder', desc: '10 years classroom teaching, 5 years private tutoring, and built the working offline tutor solo.' },
  { title: 'Field IT & Operations', desc: 'Former U.S. military IT lead (deployed 2,000+ hospital and clinic computers) and forward-deployed Marine Expeditionary Unit medical logistics coordinator.' },
  { title: 'Solo + AI Execution', desc: 'Near-zero-burn operation pairing founder domain expertise with AI tooling across engineering, training, and growth.' },
];

const TRACTION = [
  { title: 'Product', desc: 'Offline math tutor running on Windows and 4 GB Android phones. Ready for beta; cross-device sync in progress.' },
  { title: 'Customers', desc: 'Pre-revenue. Onboarding initial beta families to convert first paying subscribers.' },
  { title: 'Growth', desc: 'Launching first paying cohort, targeting a 100% doubling cadence from initial adopters.' },
];

const FOOT = [
  ['Download', '/download'],
  ['How it works', '/how-it-works'],
  ['Feedback', '/feedback'],
  ['Privacy', '/privacy'],
  ['For co-ops', '/co-ops'],
  ['For investors', '/investors'],
  ['Have a code?', '/download#code'],
  ['Contact: hello@cleophis.com', 'mailto:hello@cleophis.com'],
];

function Cards({ items, min = 260 }) {
  return (
    <div className="iv-cards" style={{ '--min': min + 'px' }}>
      {items.map((c) => (
        <div key={c.title} className="iv-card">
          {c.big && <span className="iv-big">{c.big}</span>}
          <h3>{c.title}</h3>
          <p>{c.desc}</p>
        </div>
      ))}
    </div>
  );
}

function Buttons() {
  return (
    <div className="iv-actions">
      <a href={DECK} className="iv-btn">
        Request the investor deck <span aria-hidden="true">→</span>
      </a>
      <a href="/" className="iv-btn2">
        Visit the product site
      </a>
    </div>
  );
}

export default function InvestorsPage() {
  return (
    <div id="top" className="iv">
      <header className="iv-top">
        <a className="iv-brand" href="/">
          <BrandMark />
          <span>Cleophis</span>
        </a>
        <nav aria-label="Main" className="iv-nav">
          <a href="/">Product</a>
          <a href="#problem">Problem</a>
          <a href="#solution">Solution</a>
          <a href="#market">Market</a>
          <a href="#team">Team</a>
          <a href="#traction">Traction</a>
          <a href={DECK} className="iv-navbtn">
            Request the deck
          </a>
        </nav>
      </header>

      <section className="iv-hero">
        <img className="iv-plate" src="/home/plate.svg" alt="" width="420" height="460" />
        <div className="iv-wrap">
          <p className="iv-k">For investors</p>
          <h1>An offline algebra tutor for homeschool teens. $10 a month.</h1>
          <p className="iv-lede">
            Cleophis replaces a fragmented patchwork of workbooks and apps with a{' '}
            <strong>single, on-device AI tutor</strong>: structured, kid-safe tutoring that works even in airplane mode.
          </p>
          <Buttons />
        </div>
      </section>

      <section aria-label="Key numbers" className="iv-stats">
        <div className="iv-wrap iv-stats-grid">
          {STATS.map(([n, label]) => (
            <div key={label}>
              <span className="iv-n">{n}</span>
              <span className="iv-l">{label}</span>
            </div>
          ))}
        </div>
      </section>

      <section id="problem" className="iv-sec">
        <div className="iv-wrap iv-narrow">
          <p className="iv-k">Problem</p>
          <p className="iv-statement">
            Parents of <em>39 million</em> students already spend up to <em>$16 billion</em> a year on a fragmented DIY
            patchwork of workbooks and apps, compensating for human tutors they can’t afford and cloud AI tools they
            don’t trust with their kids’ data.
          </p>
        </div>
      </section>

      <section id="solution" className="iv-sec">
        <div className="iv-wrap">
          <p className="iv-k">Solution</p>
          <p className="iv-statement">
            Cleophis replaces that fragmented patchwork with a single, on-device AI tutor, giving students structured,
            kid-safe tutoring starting at $10 a month per family.
          </p>
          <Cards items={SOLUTION_CARDS} />
        </div>
      </section>

      <section id="market" className="iv-sec iv-band">
        <div className="iv-wrap iv-narrow">
          <p className="iv-k">Market</p>
          <p className="iv-statement">
            We are starting with grades 6–12 homeschoolers, a <em>$100M+</em> DIY market, before expanding into the
            broader <em>$16 billion</em> K–12 DIY market.
          </p>
        </div>
      </section>

      <section id="how" className="iv-sec">
        <div className="iv-wrap">
          <p className="iv-k">How it works</p>
          <h2>Private math tutoring directly on the student’s device, even in airplane mode.</h2>
          <Cards items={HOW} min={320} />
        </div>
      </section>

      <section id="gtm" className="iv-sec iv-band">
        <div className="iv-wrap">
          <p className="iv-k">Go-to-market strategy</p>
          <h2>Start with homeschool families, then scale.</h2>
          <p className="iv-sub">
            We start with grades 6–12 homeschool families and co-ops, then scale into the $16B K–12 DIY market.
          </p>
          <ol className="iv-gtm">
            {GTM.map((g) => (
              <li key={g.phase}>
                <span className="iv-phase">
                  {g.phase} · {g.when}
                </span>
                <h3>{g.title}</h3>
                <p>{g.desc}</p>
              </li>
            ))}
          </ol>
        </div>
      </section>

      <section id="competition" className="iv-sec">
        <div className="iv-wrap">
          <p className="iv-k">Competition</p>
          <h2>Parents want private, distraction-free tutoring their kids can use anywhere.</h2>
          <div className="iv-table" role="region" aria-label="Comparison table" tabIndex={0}>
            <table>
              <thead>
                <tr>
                  <th scope="col">What parents need</th>
                  {COMPETE_COLS.map((c, i) => (
                    <th key={c} scope="col" className={i === 0 ? 'us' : undefined}>
                      {c}
                    </th>
                  ))}
                </tr>
              </thead>
              <tbody>
                {COMPETE_ROWS.map(([need, ...cells]) => (
                  <tr key={need}>
                    <th scope="row">{need}</th>
                    {cells.map((c, i) => (
                      <td key={i} className={i === 0 ? 'us' : undefined}>
                        {c}
                      </td>
                    ))}
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </div>
      </section>

      <section id="team" className="iv-sec iv-band">
        <div className="iv-wrap">
          <p className="iv-k">Team</p>
          <h2>Patrick Jackson, Founder. The teacher and the builder are the same person.</h2>
          <Cards items={TEAM} />
        </div>
      </section>

      <section id="traction" className="iv-sec">
        <div className="iv-wrap">
          <p className="iv-k">Traction</p>
          <h2>A working offline math tutor on Windows and 4 GB Android phones, ready for beta testing.</h2>
          <Cards items={TRACTION} />
        </div>
      </section>

      <section id="contact" className="iv-sec iv-close">
        <div className="iv-wrap iv-narrow">
          <p className="iv-k">Contact</p>
          <h2>An algebra tutor for every family priced out of one.</h2>
          <p className="iv-sub">Join us in bringing private, on-device tutoring to the families priced out of it.</p>
          <Buttons />
          <p className="iv-sign">
            Patrick Jackson, Founder &amp; System Architect · <a href="mailto:invest@cleophis.com">invest@cleophis.com</a>
          </p>
        </div>
      </section>

      <footer className="iv-foot">
        <nav aria-label="Footer">
          {FOOT.map(([t, h]) => (
            <a key={h} href={h}>
              {t}
            </a>
          ))}
        </nav>
        <p>Downloaded, not streamed. © 2026 Cleophis. All rights reserved.</p>
      </footer>
    </div>
  );
}
