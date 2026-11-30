import '../fonts.css';
import './download.css';
import DownloadPage from '../../components/DownloadPage';

export const metadata = {
  title: 'Download Cleophis for Windows',
  description: 'Free to install. You pay inside the app when you pick your first subject. Windows 10 or newer, 4 GB of memory or more.',
};

export default function Page() {
  return <DownloadPage />;
}
