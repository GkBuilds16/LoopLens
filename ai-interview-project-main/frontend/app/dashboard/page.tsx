"use client";

import { useState } from "react";
import {
  generatePredictions,
  fetchProbability,
} from "@/services/prediction";
import Link from "next/link";
import {
  Prediction,
  TopicInsight,
  ProbabilityResponse,
} from "@/types/prediction";

import ProbabilityPanel from "@/components/ProbabilityPanel";
import TopicInsights from "@/components/TopicInsights";
export default function DashboardPage() {

  const [
    role,
    setRole,
  ] = useState("swe");

  const [
    level,
    setLevel,
  ] = useState("l4");

  const [
    loading,
    setLoading,
  ] = useState(false);

  const [
    predictions,
    setPredictions,
  ] = useState<Prediction[]>([]);
  const [
  insights,
  setInsights,
] = useState<TopicInsight[]>([]);
  const [
  probability,
  setProbability,
] = useState<ProbabilityResponse | null>(
  null
);

  const [
    selected,
    setSelected,
  ] = useState("");
  const [
  error,
  setError,
] = useState("");

  // =========================
  // GENERATE
  // =========================

  const handleGenerate =
    async () => {

      try {
        setError("");
        setLoading(true);

        const response =
          await generatePredictions(
            role,
            level
          );
        setSelected("");
        setProbability(null);
        setPredictions(
          response.predictions || []
        );
        setInsights(
  response.topic_insights || []
);
      } catch (err) {

        console.error(err);

        setError(
          "Failed to generate predictions."
        );


      } finally {

        setLoading(false);
      }
    };

  // =========================
  // SELECT CARD
  // =========================

  const handleSelect =
    async (
      pair: string
    ) => {

      try {
       setError("");
        setSelected(pair);

        const [
          topic,
          pattern,
        ] = pair
          .split("|")
          .map((v) =>
            v.trim()
          );

        const result =
          await fetchProbability(
            role,
            level,
            topic,
            pattern
          );

        setProbability(
          result
        );

      }catch (err) {

        console.error(err);

        setError(
        "Failed to fetch probability."
        );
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
          AI Interview Dashboard
        </h1>

        <p
          className="
            text-slate-400
          "
        >
          ML-powered interview forecasting
        </p>

      </div>

      {/* CONTROLS */}

      <div
        className="
          grid

          md:grid-cols-3

          gap-4

          mb-10
        "
      >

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

        <button
          onClick={
            handleGenerate
          }
          disabled={loading}
          className="
            bg-indigo-600

            rounded-xl

            p-4

            hover:bg-indigo-500

            transition
          "
        >

          {loading
            ? "Generating..."
            : "Generate Predictions"}

        </button>

      </div>
      {error && (

        <div
          className="
          bg-red-900/30
          border
          border-red-500

          rounded-xl

          p-4

          mb-6

          text-red-300
          "
        >
          {error}
        </div>

      )}

      {/* PREDICTIONS */}

      <div
  className="
    grid
    gap-5
    mb-10
  "
>

  {predictions.length === 0 && !loading && (

    <div
      className="
        text-center
        text-slate-400
        py-10
      "
    >
      Generate predictions to see results.
    </div>

  )}

  {predictions.map(
          (
            item,
            index
          ) => (

            <div
              key={index}
              onClick={() =>
                handleSelect(
                  item.pair
                )
              }
              className={`
                border

                rounded-2xl

                p-6

                cursor-pointer

                transition

                ${
                  selected ===
                  item.pair
                    ? "border-indigo-500 bg-slate-900"
                    : "border-slate-800 bg-slate-900 hover:border-slate-700"
                }
              `}
            >

              <div
                className="
                  flex

                  justify-between

                  items-center

                  mb-4
                "
              >

                <h2
                  className="
                    text-2xl

                    font-semibold
                  "
                >
                  {item.pair}
                </h2>

                <div
                  className="
                    text-indigo-400

                    text-xl

                    font-bold
                  "
                >
                  {item.probability}%
                </div>

              </div>

              <div
                className="
                  grid

                  md:grid-cols-2

                  gap-4
                "
              >

                <div
                  className="
                    bg-slate-800

                    rounded-xl

                    p-4
                  "
                >

                  <p
                    className="
                      text-slate-400

                      text-sm
                    "
                  >
                    ML Probability
                  </p>

                  <h3
                    className="
                      text-2xl

                      font-bold

                      mt-2
                    "
                  >
                    {item.ml_prob}%
              
                  </h3>

                </div>

                <div
                  className="
                    bg-slate-800

                    rounded-xl

                    p-4
                  "
                >

                  <p
                    className="
                      text-slate-400

                      text-sm
                    "
                  >
                    Smart Score
                  </p>

                  <h3
                    className="
                      text-2xl

                      font-bold

                      mt-2
                    "
                  >
                   {item.smart_score}%
                  </h3>

                </div>

              </div>

            </div>
          )
        )}

      </div>
        {/* VIEW ALL TOPICS */}

<div
  className="
    mt-8
    flex
    justify-center
  "
>

  <Link
    href="/topics"
  >

    <button
      className="
        bg-black
        text-white
        px-8
        py-4
        rounded-2xl
        font-bold
        hover:opacity-90
        transition
      "
    >

      View Full Topic Rankings

    </button>

  </Link>

</div>
     {/* TOPIC INSIGHTS */}
{insights.length === 0 &&
 predictions.length > 0 && (

  <div
    className="
      text-center
      text-slate-400
      py-6
    "
  >
    No topic insights available.
  </div>

)}
<TopicInsights
  insights={insights}
/>

{/* PROBABILITY PANEL */}

<div className="mb-10">

</div>

<ProbabilityPanel
  result={probability}
/>

    </main>
  );
}