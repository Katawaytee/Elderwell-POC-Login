'use client';

import LoginButton from '../components/LoginButton';

export default function Home() {

    // Google
    const googleLoginURL = "http://localhost:8000/auth/google/login"

    // Facebook
    const facebookLoginURL = "http://localhost:8000/auth/facebook/login"

    // Line
    const lineLoginURL = "http://localhost:8000/auth/line/login"

    return (
            <div style={{ padding: '2rem', textAlign: 'center', justifyItems: 'center' }}>
                
                <h1>Sign in</h1>
                
                <LoginButton
                    url={googleLoginURL}
                    color='#000000'
                    label="Sign in with Google"
                />

                <LoginButton
                    url={facebookLoginURL}
                    color='#1877f2'
                    label="Sign in with Facebook"
                />

                <LoginButton
                    url={lineLoginURL}
                    color='#00c300'
                    label="Sign in with LINE"
                />

                <LoginButton
                    url="/otp"
                    color='#000000'
                    label="OTP"
                />

            </div>
    )
}
