"""
Error page for global errors
"""
"use client";

import { useEffect } from "react";
import { Navigation } from "@/components/Navigation";

export default function Error({
  error,
  reset,
}: {
  error: Error & { digest?: string };
  reset: () => void;
}) {
  useEffect(() => {
    // Log error
    console.error(error);
  }, [error]);

  return (
    <>
      <Navigation />
      <main className="min-h-screen flex items-center justify-center bg-gray-50">
        <div className="text-center max-w-md">
          <h1 className="text-4xl font-bold text-gray-900 mb-4">
            Something went wrong
          </h1>
          <p className="text-gray-600 mb-8">{error.message}</p>
          <button onClick={() => reset()} className="btn-primary">
            Try again
          </button>
        </div>
      </main>
    </>
  );
}
