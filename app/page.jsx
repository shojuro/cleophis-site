import { preload } from 'react-dom';
import './fonts.css';
import './home.css';
import SiteHeader from '../components/SiteHeader';
import { DESKTOP_HTML, MOBILE_HTML } from '../components/home/storyMarkup';
import HomeRunner from '../components/home/HomeRunner';

export const metadata = {
  title: 'Cleophis: An Offline Tutor on Your Student’s Own Device',
  description:
    'A patient tutor that runs on your own computer. Works without internet, and what your student types never leaves the device. $5 a month for founding families.',
  openGraph: {
    title: 'Cleophis: a tutor that lives on your family’s shelf',
    description:
      'A patient tutor that runs on your own computer. Works without internet, and what your student types never leaves the device.',
    url: 'https://www.cleophis.com',
    siteName: 'Cleophis',
    type: 'website',
    images: [{ url: '/home/og.jpg', width: 1200, height: 630 }],
  },
  twitter: { card: 'summary_large_image', images: ['/home/og.jpg'] },
};

// If the desktop story has not started after a few seconds (its script failed to load), show the
// phone story, which reads as an ordinary page. HomeRunner undoes this if it starts late.
const FALLBACK = `setTimeout(function(){if(!window.__story)document.documentElement.classList.add('no-story')},6000)`;

// The page is two renderings of one story. CSS shows the one that fits the screen
// (see app/home.css); HomeRunner starts its scroll animation.
export default function Home() {
  preload('/fonts/cormorant-garamond-latin-500-normal.woff2', { as: 'font', type: 'font/woff2', crossOrigin: 'anonymous' });
  preload('/fonts/source-sans-3-latin-400-normal.woff2', { as: 'font', type: 'font/woff2', crossOrigin: 'anonymous' });
  return (
    <>
      <SiteHeader home />
      <main className="home" id="content" tabIndex={-1}>
        <div className="home-d" dangerouslySetInnerHTML={{ __html: DESKTOP_HTML }} />
        <div className="home-m" dangerouslySetInnerHTML={{ __html: MOBILE_HTML }} />
        <HomeRunner />
        <script dangerouslySetInnerHTML={{ __html: FALLBACK }} />
      </main>
    </>
  );
}
