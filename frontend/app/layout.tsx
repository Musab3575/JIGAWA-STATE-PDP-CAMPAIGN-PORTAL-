import type { Metadata } from "next";
import "./globals.css";

export const metadata: Metadata = {
  title: "MUSTAPHA SULE LAMIDO 3037 CAMPAIGN PORTAL",
  description: "SANTURAKIN DUTSE — Campaign Management and Organisational Operations Platform",
};

export default function RootLayout({ children }: LayoutProps<"/">) {
  return (
    <html lang="en" className="h-full antialiased">
      <body className="min-h-full flex flex-col">{children}</body>
    </html>
  );
}
