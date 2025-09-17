"use client"

import { useState } from 'react';
import LoginButton from '../../components/LoginButton';

export default function OTPLogin() {

    const [phone, setPhone] = useState('');

    const handleSendOTP = async (e) => {

        e.preventDefault();

        const res = await fetch('http://localhost:8000/auth/otp/send', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ phone }),
        });

        const data = await res.json();

        setTimeout(() => {
            window.location.href = `/otp/verify?token=${data.token}&refno=${data.refno}`;
        }, 1500);
    };

    return (
        <div style={{ padding: '2rem', textAlign: 'center', flex: 1, 'justify-items': 'center' }}>

            <h1> OTP Login </h1>

            <div style={{ display: 'flex', flexDirection: 'column', flex: 1 }}>
                <input
                    type="text"
                    id="phone"
                    value={phone}
                    onChange={(e) => setPhone(e.target.value)}
                    placeholder="Enter phone number"
                    required
                    style={styles.input}
                />

                <button
                    type="submit"
                    style={styles.button}
                    onClick={handleSendOTP}
                >
                    Send OTP
                </button>

                <LoginButton
                    url="/"
                    color='#000000'
                    label="Home"
                />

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
    }
};