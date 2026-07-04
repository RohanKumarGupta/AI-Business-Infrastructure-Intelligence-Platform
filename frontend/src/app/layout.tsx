/**
 * Root Layout
 * ------------
 * App-level layout with Inter font and global styles.
 */

import type { Metadata } from 'next';
import './globals.css';

export const metadata: Metadata = {
    title: 'Promppr — AI Business Intelligence',
    description:
        'Promppr: AI-powered platform for market analysis, infrastructure cost estimation, and business feasibility studies.',
};

export default function RootLayout({
    children,
}: {
    children: React.ReactNode;
}) {
    return (
        <html lang="en">
            <body>{children}</body>
        </html>
    );
}
