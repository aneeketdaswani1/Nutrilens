"use client";

import Link from "next/link";

export function Navigation() {
  return (
    <nav className="sticky top-0 z-50 bg-white border-b border-gray-200 shadow-sm">
      <div className="max-w-6xl mx-auto px-4 py-4 flex items-center justify-between">
        <Link href="/" className="flex items-center gap-2">
          <div className="text-2xl">🍽️</div>
          <span className="font-bold text-xl text-primary">NutriLens</span>
        </Link>

        <div className="flex items-center gap-6">
          <Link
            href="/dashboard"
            className="hover:text-primary transition font-medium text-sm"
          >
            Dashboard
          </Link>
          <Link
            href="/analytics"
            className="hover:text-primary transition font-medium text-sm"
          >
            Analytics
          </Link>
          <Link
            href="/profile"
            className="hover:text-primary transition font-medium text-sm"
          >
            Profile
          </Link>
        </div>
      </div>
    </nav>
  );
}

export default Navigation;
