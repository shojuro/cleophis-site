import { preload } from 'react-dom';
import './tokens.css';
import './fonts.css';
import './ui.css';

export const metadata = {
  metadataBase: new URL('https://www.cleophis.com'),
  title: 'Cleophis — A Private Tutor That Lives on Your Device',
  description:
    'A patient AI tutor for your kid — downloaded, not streamed. Sign in once; tutoring works fully offline, and every conversation stays on your device. $10/month.',
  openGraph: {
    title: 'Cleophis — A Private Tutor That Lives on Your Device',
    description:
      'A patient AI tutor that runs on your device — tutoring works fully offline, and every conversation stays at home. $10/month.',
    url: 'https://www.cleophis.com',
    siteName: 'Cleophis',
    type: 'website',
  },
  twitter: {
    card: 'summary',
    title: 'Cleophis — Private, Offline AI Tutoring on Any Device',
    description:
      'A full academic tutor for $10/month that works 100% offline, with data that never leaves the device.',
  },
};

const FIRST_FONTS = ['cormorant-garamond-latin-500-normal', 'source-sans-3-latin-400-normal'];

export default function RootLayout({ children }) {
  for (const f of FIRST_FONTS) preload(`/fonts/${f}.woff2`, { as: 'font', type: 'font/woff2', crossOrigin: 'anonymous' });
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  );
}
