import Crown from './Crown';

const LINKS = [
  ['Download', '/download'],
  ['How it works', '/how-it-works'],
  ['Feedback', '/feedback'],
  ['Privacy', '/privacy'],
  ['Subjects', '/how-it-works#h-subjects'],
  ['For co-ops', '/co-ops'],
  ['For investors', '/investors'],
  ['Have a code?', '/download#code'],
  ['Contact: hello@cleophis.com', 'mailto:hello@cleophis.com'],
];

// One footer for every page but the homepage, whose footer has the same links drawn into its story
// (design/story). `children` is the page's own closing line.
export default function SiteFooter({ children }) {
  return (
    <footer className="sf">
      <nav aria-label="Footer">
        {LINKS.map(([text, href]) => (
          <a key={href} className="lnk" href={href}>
            <span>{text}</span>
          </a>
        ))}
      </nav>
      <div className="sf-end">
        <a className="sh-brand" href="/">
          <Crown />
          <span>Cleophis</span>
        </a>
        <p>{children}</p>
      </div>
    </footer>
  );
}
