import Link from 'next/link';

export default function LoginButton(props) {
    return (
        <div style={{ marginTop: '2rem', width: '300px' }}>
            <Link href={props.url}>
                <button style={{
                    width: '100%',
                    padding: '0.75rem',
                    backgroundColor: props.color,
                    color: 'white',
                    border: 'none',
                    borderRadius: '8px',
                    fontSize: '1rem',
                    cursor: 'pointer',
                }}>
                    {props.label}
                </button>
            </Link>
        </div>
    );
}