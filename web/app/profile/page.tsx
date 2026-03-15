"""
Profile page for user settings
"""
"use client";

import { useState, useEffect } from "react";
import { Navigation } from "@/components/Navigation";
import { api } from "@/lib/api";
import useStore from "@/lib/store";
import toast from "react-hot-toast";

export default function Profile() {
  const { userGoals, setUserGoals } = useStore();
  const [goals, setGoals] = useState(userGoals);
  const [loading, setLoading] = useState(false);

  useEffect(() => {
    // Load user goals
    api
      .getUserGoals()
      .then((res) => {
        setGoals(res.data);
        setUserGoals(res.data);
      })
      .catch((err) => {
        toast.error("Failed to load goals");
      });
  }, []);

  const handleSave = async () => {
    setLoading(true);
    try {
      await api.updateUserGoals(goals);
      setUserGoals(goals);
      toast.success("Goals updated!");
    } catch (err: any) {
      toast.error(err.response?.data?.detail || "Failed to update goals");
    } finally {
      setLoading(false);
    }
  };

  return (
    <>
      <Navigation />
      <main className="min-h-screen bg-gray-50 py-8">
        <div className="max-w-2xl mx-auto px-4">
          <h1 className="text-4xl font-bold text-gray-900 mb-8">Profile Settings</h1>

          <div className="card">
            <h2 className="text-2xl font-bold mb-6">Daily Nutrition Goals</h2>

            <div className="space-y-4">
              {Object.entries(goals).map(([key, value]) => (
                <div key={key}>
                  <label className="block text-sm font-medium text-gray-700 mb-2">
                    {key.replace("_target", "").replace(/_/g, " ").toUpperCase()}
                  </label>
                  <input
                    type="number"
                    value={value}
                    onChange={(e) =>
                      setGoals({
                        ...goals,
                        [key]: parseInt(e.target.value),
                      })
                    }
                    className="input"
                  />
                </div>
              ))}
            </div>

            <button
              onClick={handleSave}
              disabled={loading}
              className="btn-primary w-full mt-6"
            >
              {loading ? "Saving..." : "Save Goals"}
            </button>
          </div>
        </div>
      </main>
    </>
  );
}
