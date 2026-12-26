// A labelled field with its message underneath. `error` outlines the field and reads the message out;
// `hint` sits below it. `as` can be input, select or textarea.
export default function Field({ id, label, error, hint, as: Tag = 'input', children, ...rest }) {
  const about = [error && id + '-err', hint && id + '-hint'].filter(Boolean).join(' ');
  return (
    <div className="fld">
      <label htmlFor={id}>{label}</label>
      <Tag id={id} aria-invalid={error ? true : undefined} aria-describedby={about || undefined} {...rest}>
        {children}
      </Tag>
      {error && <FieldError id={id}>{error}</FieldError>}
      {hint && <span id={id + '-hint'} className="fld-hint">{hint}</span>}
    </div>
  );
}

export function FieldError({ id, children }) {
  return (
    <p id={id + '-err'} className="fld-err" role="alert">
      {children}
    </p>
  );
}

// Put the cursor in the field that needs attention.
export const focusField = (id) => document.getElementById(id)?.focus();
