import type { Metadata } from "next";
import { ThemeProvider } from "@/components/providers/ThemeProvider";
import "./globals.css";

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
    <html lang="en" suppressHydrationWarning>
      <body className="antialiased">
        <ThemeProvider>{children}</ThemeProvider>
      </body>
    </html>
  );
}
