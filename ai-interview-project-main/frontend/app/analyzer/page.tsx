"use client";
import { useState } from "react";

import api from "@/services/api";
interface TopicItem {
  topic: string;
  confidence: number;
}

interface MatchedProblem {
  problem: string;
  score: number;
}

interface Recommendation {
  problem: string;
  difficulty: string;
  topic: string;
  leetcode_link: string;
}

interface AnalysisResult {
  topics: TopicItem[];
  matched_problems: MatchedProblem[];
  recommendations: Recommendation[];
}

export default function AnalyzerPage() {

  const [
    discussion,
    setDiscussion,
  ] = useState("");

  const [
    loading,
    setLoading,
  ] = useState(false);
  
  const [
  result,
  setResult,
] = useState<AnalysisResult | null>(
  null
);
  const [
    error,
    setError,
  ] = useState("");

  // =========================
  // ANALYZE
  // =========================

  const handleAnalyze =
    async () => {

      try {

        setLoading(true);

        setError("");

        const response =
          await api.post(
            "/analyze-discussion",
            {
              discussion,
            }
          );

        setResult(
          response.data
        );

      } catch (err) {

        console.error(err);

        setError(
          "Analysis failed"
        );

      } finally {

        setLoading(false);
      }
    };

  return (

    <main
      className="
        min-h-screen

        bg-slate-950

        text-white

        p-8
      "
    >

      {/* HEADER */}

      <div
        className="
          mb-10
        "
      >

        <h1
          className="
            text-4xl

            font-bold

            mb-3
          "
        >
          NLP Discussion Analyzer
        </h1>

        <p
          className="
            text-slate-400
          "
        >
          Analyze interview discussions
          using semantic AI models
        </p>

      </div>

      {/* INPUT */}

      <div
        className="
          mb-6
        "
      >

        <textarea
          value={discussion}
          onChange={(e) =>
            setDiscussion(
              e.target.value
            )
          }
          placeholder="
Paste interview discussion here...
          "
          className="
            w-full

            h-64

            bg-slate-900

            border
            border-slate-800

            rounded-2xl

            p-6

            text-white

            resize-none
          "
        />

      </div>

      {/* BUTTON */}

      <button
        onClick={
          handleAnalyze
        }
        disabled={
          loading ||
           discussion.trim().length < 20
        }
        className="
          px-8
          py-4

          bg-indigo-600

          rounded-xl

          hover:bg-indigo-500

          transition

          mb-10
        "
      >

        {loading
          ? "Analyzing..."
          : "Analyze Discussion"}

      </button>

      {/* ERROR */}

      {error && (

        <div
          className="
            text-red-400

            mb-6
          "
        >
          {error}
        </div>
      )}

      {/* RESULTS */}

      {result && (

        <div
          className="
            space-y-8
          "
        >

          {/* TOPICS */}

          <div
            className="
              bg-slate-900

              border
              border-slate-800

              rounded-2xl

              p-6
            "
          >

            <h2
              className="
                text-2xl

                font-bold

                mb-6
              "
            >
              Detected Topics
            </h2>

            <div
              className="
                flex

                flex-wrap

                gap-4
              "
            >

              {result.topics?.map(
                (
                  item: TopicItem,
  index: number
                ) => (

                  <div
                   key={index} 
                    className="
                      bg-indigo-600/20

                      border
                      border-indigo-500/20

                      rounded-xl

                      px-5
                      py-3
                    "
                  >

                    <p
                      className="
                        font-semibold
                      "
                    >
                      {item.topic}
                    </p>

                    <p
                      className="
                        text-sm

                        text-slate-400
                      "
                    >
                      Confidence:
                      {" "}
                      {item.confidence.toFixed(2)}
                    </p>

                  </div>
                )
              )}

            </div>

          </div>

          {/* MATCHED PROBLEMS */}

          <div
            className="
              bg-slate-900

              border
              border-slate-800

              rounded-2xl

              p-6
            "
          >

            <h2
              className="
                text-2xl

                font-bold

                mb-6
              "
            >
              Semantic Matches
            </h2>

            <div
              className="
                space-y-4
              "
            >

              {result.matched_problems?.map(
                (
                  item: MatchedProblem,
                  index: number
                ) => (

                  <div
                    key={index}
                    className="
                      bg-slate-800

                      rounded-xl

                      p-4

                      flex

                      justify-between
                    "
                  >

                    <p>
                      {item.problem}
                    </p>

                    <p
                      className="
                        text-indigo-400
                      "
                    >
                      {item.score}
                    </p>

                  </div>
                )
              )}

            </div>

          </div>

          {/* RECOMMENDATIONS */}

          <div
            className="
              bg-slate-900

              border
              border-slate-800

              rounded-2xl

              p-6
            "
          >

            <h2
              className="
                text-2xl

                font-bold

                mb-6
              "
            >
              Recommended Problems
            </h2>

            <div
              className="
                space-y-4
              "
            >

              {result.recommendations?.map(
                (
                  
              item: Recommendation,
              index: number

                ) => (

                 <a
  key={index}
  href={
    item.leetcode_link
  }
  target="_blank"
  rel="noopener noreferrer"
  className="
                      block

                      bg-slate-800

                      rounded-xl

                      p-5

                      hover:bg-slate-700

                      transition
                    "
                  >

                    <div
                      className="
                        flex

                        justify-between

                        mb-2
                      "
                    >

                      <h3
                        className="
                          font-semibold
                        "
                      >
                        {item.problem}
                      </h3>

                      <span
                        className="
                          text-indigo-400
                        "
                      >
                        {
                          item.difficulty
                        }
                      </span>

                    </div>

                    <p
                      className="
                        text-slate-400

                        text-sm
                      "
                    >
                      {item.topic}
                    </p>

                  </a>
                )
              )}

            </div>

          </div>

        </div>
      )}

    </main>
  );
}