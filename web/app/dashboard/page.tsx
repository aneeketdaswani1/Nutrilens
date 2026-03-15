"use client";

import { useState, useEffect } from "react";
import { Navigation } from "@/components/Navigation";
import CameraUpload from "@/components/CameraUpload";
import NutritionCard from "@/components/NutritionCard";
import { api } from "@/lib/api";
import useStore from "@/lib/store";

export default function Dashboard() {
  const [scanResult, setScanResult] = useState<any>(null);
  const [dailyAnalytics, setDailyAnalytics] = useState<any>(null);
  const { userGoals } = useStore();

  useEffect(() => {
    // Load today's analytics
    const today = new Date().toISOString().split("T")[0];
    api
      .getDailyAnalytics(today)
      .then((res) => setDailyAnalytics(res.data))
      .catch((err) => console.error(err));
  }, []);

  const handleScanSuccess = async (result: any) => {
    setScanResult(result);

    // Reload daily analytics
    const today = new Date().toISOString().split("T")[0];
    const analytics = await api.getDailyAnalytics(today);
    setDailyAnalytics(analytics.data);
  };

  return (
    <>
      <Navigation />
      <main className="min-h-screen bg-gray-50 py-8">
        <div className="max-w-6xl mx-auto px-4">
          {/* Header */}
          <div className="mb-8">
            <h1 className="text-4xl font-bold text-gray-900 mb-2">Dashboard</h1>
            <p className="text-gray-600">
              Start by scanning your food to get nutrition insights
            </p>
          </div>

          <div className="grid lg:grid-cols-3 gap-8">
            {/* Scanner */}
            <div className="lg:col-span-2">
              <div className="card">
                <h2 className="text-2xl font-bold mb-6">Scan Your Food</h2>
                <CameraUpload onSuccess={handleScanSuccess} />

                {/* Scan Results */}
                {scanResult && (
                  <div className="mt-8 border-t pt-8">
                    <h3 className="text-xl font-bold mb-4">Results</h3>
                    {scanResult.items && scanResult.items.length > 0 ? (
                      <div className="space-y-4">
                        {scanResult.items.map((item: any, idx: number) => (
                          <div
                            key={idx}
                            className="bg-gray-50 p-4 rounded-lg border border-gray-200"
                          >
                            <div className="flex justify-between items-start mb-3">
                              <div>
                                <h4 className="font-bold text-lg capitalize">
                                  {item.name}
                                </h4>
                                <p className="text-sm text-gray-600">
                                  {item.estimated_grams}g · Confidence:{" "}
                                  {(item.confidence * 100).toFixed(1)}%
                                </p>
                              </div>
                              <span className="text-2xl font-bold text-primary">
                                {item.nutrition.calories}
                              </span>
                            </div>
                            <div className="grid grid-cols-2 gap-2 text-sm">
                              <p>
                                <span className="font-medium">Protein:</span>{" "}
                                {item.nutrition.protein_g}g
                              </p>
                              <p>
                                <span className="font-medium">Carbs:</span>{" "}
                                {item.nutrition.carbs_g}g
                              </p>
                              <p>
                                <span className="font-medium">Fat:</span>{" "}
                                {item.nutrition.fat_g}g
                              </p>
                              <p>
                                <span className="font-medium">Fiber:</span>{" "}
                                {item.nutrition.fiber_g}g
                              </p>
                            </div>
                          </div>
                        ))}
                      </div>
                    ) : (
                      <p className="text-gray-600">No food detected. Try again!</p>
                    )}
                  </div>
                )}
              </div>
            </div>

            {/* Today's Summary */}
            <div>
              <div className="card mb-6">
                <h2 className="text-xl font-bold mb-6">Today's Summary</h2>

                {dailyAnalytics ? (
                  <div className="space-y-4">
                    <NutritionCard
                      label="Calories"
                      value={dailyAnalytics.totals?.calories || 0}
                      unit="kcal"
                      target={userGoals.calories_target}
                      color="primary"
                    />
                    <NutritionCard
                      label="Protein"
                      value={dailyAnalytics.totals?.protein_g || 0}
                      unit="g"
                      target={userGoals.protein_target}
                      color="cyan"
                    />
                    <NutritionCard
                      label="Carbs"
                      value={dailyAnalytics.totals?.carbs_g || 0}
                      unit="g"
                      target={userGoals.carbs_target}
                      color="yellow"
                    />
                    <NutritionCard
                      label="Fat"
                      value={dailyAnalytics.totals?.fat_g || 0}
                      unit="g"
                      target={userGoals.fat_target}
                      color="red"
                    />
                  </div>
                ) : (
                  <p className="text-gray-600">Loading...</p>
                )}
              </div>

              <a
                href="/analytics"
                className="btn-primary block text-center w-full"
              >
                View Analytics →
              </a>
            </div>
          </div>
        </div>
      </main>
    </>
  );
}
