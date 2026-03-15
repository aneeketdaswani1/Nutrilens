"use client";

import Link from "next/link";
import { Navigation } from "@/components/Navigation";

export default function Home() {
  return (
    <>
      <Navigation />
      <main className="min-h-screen">
        {/* Hero Section */}
        <div className="bg-gradient-to-br from-primary to-green-600 text-white py-20">
          <div className="max-w-6xl mx-auto px-4 text-center">
            <h1 className="text-5xl font-bold mb-4">🍽️ NutriLens</h1>
            <p className="text-xl mb-2">
              AI-Powered Food Recognition & Nutrition Tracker
            </p>
            <p className="text-green-100 mb-8">
              Scan your food, get instant nutrition insights
            </p>
            <Link
              href="/dashboard"
              className="inline-block bg-white text-primary font-bold py-3 px-8 rounded-lg hover:bg-gray-100 transition"
            >
              Start Scanning →
            </Link>
          </div>
        </div>

        {/* Features Section */}
        <div className="max-w-6xl mx-auto px-4 py-16">
          <h2 className="text-3xl font-bold text-center mb-12">Features</h2>
          <div className="grid md:grid-cols-3 gap-8">
            <div className="card text-center">
              <div className="text-5xl mb-4">📸</div>
              <h3 className="text-xl font-bold mb-2">Instant Scanning</h3>
              <p className="text-gray-600">
                Simply point your camera at food and get instant recognition
              </p>
            </div>
            <div className="card text-center">
              <div className="text-5xl mb-4">🥗</div>
              <h3 className="text-xl font-bold mb-2">Nutrition Breakdown</h3>
              <p className="text-gray-600">
                Get detailed calorie, protein, carbs, and fat information
              </p>
            </div>
            <div className="card text-center">
              <div className="text-5xl mb-4">📊</div>
              <h3 className="text-xl font-bold mb-2">Analytics Dashboard</h3>
              <p className="text-gray-600">
                Track your nutrition trends and progress over time
              </p>
            </div>
          </div>
        </div>

        {/* CTA Section */}
        <div className="bg-primary text-white py-16">
          <div className="max-w-6xl mx-auto px-4 text-center">
            <h2 className="text-3xl font-bold mb-4">
              Ready to transform your nutrition tracking?
            </h2>
            <p className="mb-8">Get started free with 50 scans per month</p>
            <Link
              href="/dashboard"
              className="inline-block bg-white text-primary font-bold py-3 px-8 rounded-lg hover:bg-gray-100 transition"
            >
              Launch App
            </Link>
          </div>
        </div>
      </main>
    </>
  );
}
