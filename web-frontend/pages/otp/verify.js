import { useState } from 'react';
import { useRouter } from 'next/router'
import LoginButton from '../../components/LoginButton';

export default function VerifyOTPLogin() {

    const router = useRouter();
    const { token, refno } = router.query;

    const [pin, setPin] = useState('')
    const [message, setMessage] = useState('')

    const handleVerifyOTP = async (e) => {

        e.preventDefault();

        if (!token) return;

        const res = await fetch('http://localhost:8000/auth/otp/verify', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ token, pin }),
        });

        const data = await res.json();

        if (res.ok) {
            setMessage('OTP Verified Successfully!');
        } else {
            setMessage('Verification Failed');
        }
    };

    return (
        <div style={{ padding: '2rem', textAlign: 'center', flex: 1, 'justify-items': 'center' }}>

            <h1> Verify OTP </h1>

            <div style={{ fontWeight: 'bold' }}>
                <input
                    type="text"
                    id="pin"
                    value={pin}
                    onChange={(e) => setPin(e.target.value)}
                    placeholder="Enter pin"
                    required
                    style={styles.input}
                />

                <div style={{ display: 'flex', flexDirection: 'column', flex: 1 }}>
                    refno: {refno}
                </div>

                <button
                    type="submit"
                    style={styles.button}
                    onClick={handleVerifyOTP}
                >
                    Verify otp
                </button>

                <LoginButton
                    url="/"
                    color='#000000'
                    label="Home"
                />

                {message && (
                    <div
                        style={{
                            ...styles.message
                        }}
                    >
                        {message}
                    </div>
                )}
            </div>

        </div>
    )
}

const styles = {
    input: {
        padding: '10px',
        fontSize: '16px',
        border: '1px solid #ccc',
        borderRadius: '4px',
        outline: 'none',
    },
    button: {
        width: '100%',
        padding: '0.75rem',
        backgroundColor: "#000000",
        color: 'white',
        border: 'none',
        borderRadius: '8px',
        fontSize: '1rem',
        cursor: 'pointer',
        marginTop: '10px'
    },
    message: {
        marginTop: '20px',
        padding: '10px',
        borderRadius: '4px',
        textAlign: 'center',
        fontWeight: 'bold',
    }
};