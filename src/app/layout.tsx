import type { Metadata } from "next";
import Script from "next/script";
import { MotionConfig } from "motion/react";
import { bricolage, figtree } from "./fonts";
import "./globals.css";
import "leaflet/dist/leaflet.css";
import "./rivinity.css";


export const metadata: Metadata = {
  title: "RivinityADS | The ad exchange for both sides",
  description: "Launch campaigns you can test first, or fill the ad slots on your own site.",
};

export default function RootLayout({ children }: LayoutProps<"/">) {
  return (
    <html lang="en" data-scroll-behavior="smooth" className={`${figtree.variable} ${bricolage.variable} h-full antialiased`} suppressHydrationWarning>
      <body className="min-h-full flex flex-col">
        <Script id="reel-motion" strategy="beforeInteractive">
          {"document.documentElement.classList.add('rl-js')"}
        </Script>
        <MotionConfig reducedMotion="user">{children}</MotionConfig>
      </body>
    </html>
  );
}
