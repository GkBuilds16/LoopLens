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

interface AIAnalysis {
  topics: TopicItem[];
  matched_problems: MatchedProblem[];
}

interface ContributionResult {
  ai_analysis: AIAnalysis;
}
export default function ContributePage() {

  const [
    company,
    setCompany,
  ] = useState("");

  const [
    role,
    setRole,
  ] = useState("swe");

  const [
    level,
    setLevel,
  ] = useState("l4");

  const [
    pattern,
    setPattern,
  ] = useState("");

  const [
    description,
    setDescription,
  ] = useState("");

  const [
    loading,
    setLoading,
  ] = useState(false);

  const [
    success,
    setSuccess,
  ] = useState("");

  const [
    error,
    setError,
  ] = useState("");

  const [
  result,
  setResult,
] = useState<ContributionResult | null>(
  null
);
  // =========================
  // SUBMIT
  // =========================

  const handleSubmit =
    async () => {

      try {
        if (!company.trim()) {

  setError(
    "Company is required"
  );

  return;
}

if (
  description.trim().length < 20
) {

  setError(
    "Description must be at least 20 characters"
  );

  return;
}
        setLoading(true);

        setError("");

        setSuccess("");
        setResult(null);

        const response =
          await api.post(
            "/experience/add",
            {
              company,
              role,
              level,
              pattern,
              description,
            }
          );

        setResult(
          response.data
        );

        setSuccess(
          "Experience submitted successfully"
        );

        setCompany("");

        setPattern("");

        setDescription("");

      } catch (err) {

        console.error(err);

        setError(
          "Submission failed"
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
          Contribute Experience
        </h1>

        <p
          className="
            text-slate-400
          "
        >
          Help improve the AI dataset
          by contributing interview experiences
        </p>

      </div>

      {/* FORM */}

      <div
        className="
          grid

          gap-6

          max-w-4xl
        "
      >

        {/* COMPANY */}

        <input
          value={company}
          onChange={(e) =>
            setCompany(
              e.target.value
            )
          }
          placeholder="Company"
          className="
            bg-slate-900

            border
            border-slate-800

            rounded-xl

            p-4
          "
        />

        {/* ROLE */}

        <select
          value={role}
          onChange={(e) =>
            setRole(
              e.target.value
            )
          }
          className="
            bg-slate-900

            border
            border-slate-800

            rounded-xl

            p-4
          "
        >

          <option value="swe">
            Software Engineer
          </option>

          <option value="data scientist">
            Data Scientist
          </option>

        </select>

        {/* LEVEL */}

        <select
          value={level}
          onChange={(e) =>
            setLevel(
              e.target.value
            )
          }
          className="
            bg-slate-900

            border
            border-slate-800

            rounded-xl

            p-4
          "
        >

          <option value="l3">
            L3
          </option>

          <option value="l4">
            L4
          </option>

          <option value="l5">
            L5
          </option>

        </select>

        {/* PATTERN */}

        <input
          value={pattern}
          onChange={(e) =>
            setPattern(
              e.target.value
            )
          }
          placeholder="
Interview pattern
          "
          className="
            bg-slate-900

            border
            border-slate-800

            rounded-xl

            p-4
          "
        />

        {/* DESCRIPTION */}

        <textarea
          value={description}
          onChange={(e) =>
            setDescription(
              e.target.value
            )
          }
          placeholder="
Describe the interview experience...
          "
          className="
            h-64

            bg-slate-900

            border
            border-slate-800

            rounded-2xl

            p-6

            resize-none
          "
        />

        {/* BUTTON */}

        <button
          onClick={
            handleSubmit
          }
          disabled={
    loading ||
    !company.trim() ||
    !pattern.trim() ||
    description.trim().length < 20
  }
          className="
            bg-indigo-600

            rounded-xl

            p-4

            hover:bg-indigo-500

            transition
          "
        >

          {loading
            ? "Submitting..."
            : "Submit Experience"}

        </button>

        {/* SUCCESS */}

        {success && (

          <div
            className="
              text-green-400
            "
          >
            {success}
          </div>
        )}

        {/* ERROR */}

        {error && (

          <div
            className="
              text-red-400
            "
          >
            {error}
          </div>
        )}

      </div>

      {/* AI RESULT */}

      {result?.ai_analysis && (

        <div
          className="
            mt-12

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
            AI Analysis
          </h2>

          {/* TOPICS */}

          <div
            className="
              mb-8
            "
          >

            <h3
              className="
                font-semibold

                mb-4
              "
            >
              Extracted Topics
            </h3>

            <div
              className="
                flex

                gap-3

                flex-wrap
              "
            >
              {result.ai_analysis.topics?.length === 0 && (

  <div
    className="
      text-slate-400
    "
  >
    No topics extracted.
  </div>

)}
              
              {result.ai_analysis.topics?.map(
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

        px-4
        py-2

        rounded-xl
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

          {/* MATCHES */}

          <div
            className="
              mb-8
            "
          >

            <h3
              className="
                font-semibold

                mb-4
              "
            >
              Matched Problems
            </h3>

            <div
              className="
                space-y-3
              "
            >
            {result.ai_analysis.matched_problems?.length === 0 && (

  <div
    className="
      text-slate-400
    "
  >
    No matching problems found.
  </div>

)}
              
               
              {result.ai_analysis.matched_problems?.map(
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
        {item.score.toFixed(2)}
      </p>

    </div>
  )
)}
            </div>

          </div>

        </div>
      )}

    </main>
  );
}