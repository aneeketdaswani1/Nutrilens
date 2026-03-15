"use client";

import { Navigation } from "@/components/Navigation";
import Link from "next/link";

export default function Analytics() {
  return (
    <>
      <Navigation />
      <main className="min-h-screen bg-gray-50 py-8">
        <div className="max-w-6xl mx-auto px-4">
          <div className="mb-8">
            <h1 className="text-4xl font-bold text-gray-900 mb-2">Analytics</h1>
            <p className="text-gray-600">
              Track your nutrition trends and progress
            </p>
          </div>

          <div className="grid md:grid-cols-2 gap-8">
            {/* Daily Summary */}
            <div className="card">
              <h2 className="text-2xl font-bold mb-4">Daily Summary</h2>
              <p className="text-gray-600 text-center py-8">
                Chart will display here with daily nutrition data
              </p>
            </div>

            {/* Weekly Trends */}
            <div className="card">
              <h2 className="text-2xl font-bold mb-4">Weekly Trends</h2>
              <p className="text-gray-600 text-center py-8">
                Chart will display here with weekly aggregated data
              </p>
            </div>

            {/* Macro Distribution */}
            <div className="card">
              <h2 className="text-2xl font-bold mb-4">Macro Distribution</h2>
              <p className="text-gray-600 text-center py-8">
                Pie chart showing protein, carbs, and fat breakdown
              </p>
            </div>

            {/* Goals Progress */}
            <div className="card">
              <h2 className="text-2xl font-bold mb-4">Goals Progress</h2>
              <p className="text-gray-600 text-center py-8">
                Progress bars showing current month progress towards goals
              </p>
            </div>
          </div>

          <div className="mt-8 text-center">
            <Link href="/dashboard" className="btn-primary">
              ← Back to Dashboard
            </Link>
          </div>
        </div>
      </main>
    </>
  );
}
