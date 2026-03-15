import type { Metadata } from "next";
import { Toaster } from "react-hot-toast";
import "./globals.css";

export const metadata: Metadata = {
  title: "NutriLens - Food Recognition & Nutrition Tracker",
  description: "AI-powered food recognition and nutrition tracking app",
};

export default function RootLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <html lang="en">
      <body className="bg-light">
        {children}
        <Toaster position="top-right" />
      </body>
    </html>
  );
}
