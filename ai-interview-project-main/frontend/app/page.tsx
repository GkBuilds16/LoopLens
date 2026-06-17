"use client";

import Link from "next/link";

export default function HomePage() {

  return (

    <main
      className="
        min-h-screen

        bg-slate-950

        text-white

        flex
        flex-col

        items-center
        justify-center

        px-6
      "
    >

      <div
        className="
          max-w-4xl

          text-center
        "
      >

        <p
          className="
            text-indigo-400

            mb-4

            font-semibold
          "
        >
          AI Interview Intelligence Platform
        </p>

        <h1
          className="
            text-6xl

            font-bold

            leading-tight

            mb-6
          "
        >
          Predict Interview
          Topics Using AI
        </h1>

        <p
          className="
            text-slate-400

            text-lg

            leading-8

            mb-10
          "
        >
          ML-powered interview forecasting,
          semantic NLP analysis,
          and intelligent LeetCode recommendations.
        </p>

        <div
          className="
            flex

            gap-4

            justify-center

            flex-wrap
          "
        >

          <Link
            href="/dashboard"
            className="
              px-8
              py-4

              rounded-xl

              bg-indigo-600

              hover:bg-indigo-500

              transition
            "
          >
            Open Dashboard
          </Link>

          <Link
            href="/analyzer"
            className="
              px-8
              py-4

              rounded-xl

              border
              border-slate-700

              hover:bg-slate-900

              transition
            "
          >
            NLP Analyzer
          </Link>

        </div>

      </div>

    </main>
  );
}