// The plain Cleophis crown, five standing books on a shelf. The homepage art draws the same
// mark from design/story/gen.py.
export default function Crown({ size = 30 }) {
  return (
    <svg aria-hidden="true" focusable="false" width={size} height={size} viewBox="0 0 30 30">
      <g fill="#123C69">
        <rect x="3" y="11" width="4" height="13" />
        <rect x="8" y="8" width="4" height="16" />
        <rect x="13" y="6" width="4" height="18" />
        <rect x="18" y="8" width="4" height="16" />
        <rect x="23" y="11" width="4" height="13" />
      </g>
      <rect x="2" y="24" width="26" height="3" fill="#8A6136" />
      <g fill="#E8C98A" stroke="#8A6136" strokeWidth="0.8">
        <circle cx="10" cy="4" r="1.8" />
        <circle cx="15" cy="2.6" r="1.8" />
        <circle cx="20" cy="4" r="1.8" />
      </g>
    </svg>
  );
}
