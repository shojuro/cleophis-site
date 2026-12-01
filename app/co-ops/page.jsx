import '../fonts.css';
import './coops.css';
import CoopsPage from '../../components/CoopsPage';

export const metadata = {
  title: 'For homeschool co-ops · Cleophis',
  description: 'Bring Cleophis to your co-op: an offline tutor on each family’s own computer, with group pilots this season.',
};

export default function Page() {
  return <CoopsPage />;
}
