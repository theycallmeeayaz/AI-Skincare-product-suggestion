"use client";

import Link from "next/link";
import { Sparkles, Sun, Droplet, ShieldCheck, ScanFace, ClipboardList, ListChecks } from "lucide-react";

const BENEFITS = [
  {
    icon: Sparkles,
    title: "Prevents Premature Aging",
    desc: "A consistent routine protects collagen and elasticity, slowing down fine lines and wrinkles.",
  },
  {
    icon: Sun,
    title: "Shields Against Sun Damage",
    desc: "Daily sun protection prevents pigmentation, tanning, and long-term UV damage — especially important in Indian climates.",
  },
  {
    icon: Droplet,
    title: "Keeps Your Skin Barrier Healthy",
    desc: "The right products maintain hydration and prevent irritation, breakouts, and sensitivity.",
  },
  {
    icon: ShieldCheck,
    title: "Boosts Confidence",
    desc: "Clearer, healthier skin isn't just about looks — it genuinely improves how you feel day to day.",
  },
];

const STEPS = [
  {
    icon: ClipboardList,
    title: "Answer a Few Questions",
    desc: "A quick 7-question quiz about how your skin behaves throughout the day.",
  },
  {
    icon: ScanFace,
    title: "Upload a Selfie",
    desc: "Our AI analyzes your skin for acne, pigmentation, dark circles, and overall health.",
  },
  {
    icon: ListChecks,
    title: "Get Personalized Picks",
    desc: "We rank real Indian skincare products by how well they match your skin type, concerns, price, and rating.",
  },
];

export default function LandingPage() {
  return (
    <div className="min-h-screen bg-white">
      {/* Top Nav */}
      <nav className="flex items-center justify-between px-6 md:px-12 py-5 border-b">
        <span className="text-xl font-bold text-gray-900">SkinSense</span>
        <Link
          href="/login"
          className="bg-blue-600 text-white px-5 py-2 rounded-lg text-sm font-medium hover:bg-blue-700"
        >
          Login
        </Link>
      </nav>

      {/* Hero */}
      <section className="text-center px-6 py-20 bg-gradient-to-b from-blue-50 to-white">
        <h1 className="text-4xl md:text-5xl font-bold text-gray-900 mb-4">
          Find Skincare That Actually Suits You
        </h1>
        <p className="text-lg text-gray-600 max-w-xl mx-auto mb-8">
          AI-powered skin analysis + a quick questionnaire — matched against real, affordable
          products available across India.
        </p>
        <Link
          href="/login"
          className="inline-block bg-blue-600 text-white px-8 py-3 rounded-lg font-medium hover:bg-blue-700"
        >
          Get Started — It&apos;s Free
        </Link>
      </section>

      {/* Why skincare matters */}
      <section className="px-6 md:px-12 py-16 max-w-5xl mx-auto">
        <h2 className="text-2xl md:text-3xl font-bold text-gray-900 text-center mb-12">
          Why Skincare Actually Matters
        </h2>
        <div className="grid grid-cols-1 sm:grid-cols-2 gap-8">
          {BENEFITS.map((b) => (
            <div key={b.title} className="flex gap-4">
              <div className="bg-blue-100 text-blue-600 p-3 rounded-lg h-fit">
                <b.icon size={24} />
              </div>
              <div>
                <h3 className="font-semibold text-gray-900 mb-1">{b.title}</h3>
                <p className="text-gray-600 text-sm">{b.desc}</p>
              </div>
            </div>
          ))}
        </div>
      </section>

      {/* Tutorial video */}
      <section className="px-6 md:px-12 py-16 bg-gray-50">
        <div className="max-w-3xl mx-auto text-center">
          <h2 className="text-2xl md:text-3xl font-bold text-gray-900 mb-4">
            New to Skincare? Start Here
          </h2>
          <p className="text-gray-600 mb-8">
            A dermatologist walks through the basics of a simple, effective daily routine.
          </p>
          <div className="aspect-video w-full rounded-lg overflow-hidden shadow-md">
            <iframe
              className="w-full h-full"
              src="https://www.youtube.com/embed/hRTCMtsQWtY"
              title="Dermatologist's Skin Care Routine"
              allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture"
              allowFullScreen
            />
          </div>
        </div>
      </section>

      {/* How it works */}
      <section className="px-6 md:px-12 py-16 max-w-5xl mx-auto">
        <h2 className="text-2xl md:text-3xl font-bold text-gray-900 text-center mb-12">
          How SkinSense Works
        </h2>
        <div className="grid grid-cols-1 md:grid-cols-3 gap-8">
          {STEPS.map((s, i) => (
            <div key={s.title} className="text-center">
              <div className="bg-blue-600 text-white w-10 h-10 rounded-full flex items-center justify-center mx-auto mb-4 font-semibold">
                {i + 1}
              </div>
              <s.icon className="mx-auto mb-3 text-blue-600" size={28} />
              <h3 className="font-semibold text-gray-900 mb-1">{s.title}</h3>
              <p className="text-gray-600 text-sm">{s.desc}</p>
            </div>
          ))}
        </div>
        <div className="text-center mt-12">
          <Link
            href="/login"
            className="inline-block bg-blue-600 text-white px-8 py-3 rounded-lg font-medium hover:bg-blue-700"
          >
            Start Your Skin Analysis
          </Link>
        </div>
      </section>

      {/* Footer */}
      <footer className="text-center text-gray-400 text-sm py-8 border-t">
        Built by Ayush & Muskan— SkinSense Project
      </footer>
    </div>
  );
}