import type { Metadata } from "next";
import { Inter } from "next/font/google";
import "./globals.css";

const inter = Inter({
  subsets: ["latin"],
  variable: "--font-inter",
  display: "swap",
});

export const metadata: Metadata = {
  title: "SeatWise Kerala - Exam Seating Platform",
  description:
    "Generalizing a seating-allocation tool already running a real college exam cell into a platform any school, polytechnic or university in Kerala can use.",
  openGraph: {
    title: "SeatWise Kerala - Exam Seating Platform",
    description:
      "One platform. Every exam hall in Kerala. A multi-tenant exam seating allocation platform for Kerala institutions.",
    type: "website",
  },
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html lang="en" className={inter.variable}>
      <body className="antialiased">{children}</body>
    </html>
  );
}
