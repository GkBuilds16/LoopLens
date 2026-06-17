"use client";

import { useState } from "react";

import api from "@/services/api";
interface TopicProbability {

  rank: number;

  topic: string;

  probability: number;
}

export default function TopicsPage() {

  const [role, setRole] =
    useState("swe");

  const [level, setLevel] =
    useState("l4");

  const [loading, setLoading] =
    useState(false);
  const [error, setError] =
  useState("");

  const [topics, setTopics] =
    useState<
      TopicProbability[]
    >([]);
const fetchTopics = async () => {

  try {

    setLoading(true);

    setError("");

    const response =
      await api.post(
        "/topic-probabilities",
        {
          role,
          level,
        }
      );

    setTopics(
      response.data.topics || []
    );

  } catch (error) {

    console.error(
      "TOPIC ERROR:",
      error
    );

    setError(
      "Failed to load topic probabilities"
    );

  } finally {

    setLoading(false);
  }
};
  return (

    <main
      className="
        min-h-screen

        bg-black

        text-white

        p-8
      "
    >

      <div
        className="
          max-w-5xl
          mx-auto
        "
      >

        {/* HEADER */}

        <div
          className="
            mb-10
          "
        >

          <div
            className="
              inline-flex
              items-center
              gap-2

              bg-violet-500/10

              border
              border-violet-500/20

              px-4
              py-2

              rounded-full

              text-violet-300
              text-sm
              font-semibold

              mb-5
            "
          >

            XGBoost Intelligence

          </div>

          <h1
            className="
              text-5xl
              font-black
              tracking-tight
              leading-tight
            "
          >

            Full Topic
            <span
              className="
                text-violet-400
              "
            >
              {" "}
              Rankings
            </span>

          </h1>

          <p
            className="
              text-slate-400
              mt-4
              text-lg
              max-w-2xl
            "
          >

            Explore all predicted
            interview topics ranked
            using XGBoost probability
            scoring.

          </p>

        </div>

        {/* CONTROLS */}

        <div
          className="
            bg-zinc-950

            border
            border-zinc-800

            rounded-3xl

            p-6

            mb-10
          "
        >

          <div
            className="
              grid
              md:grid-cols-3
              gap-4
            "
          >

            {/* ROLE */}

            <select

              value={role}

              onChange={(e) =>
                setRole(
                  e.target.value
                )
              }

              className="
                bg-black

                border
                border-zinc-700

                rounded-2xl

                px-5
                py-4

                text-white
                font-semibold

                outline-none

                focus:border-violet-500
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
                bg-black

                border
                border-zinc-700

                rounded-2xl

                px-5
                py-4

                text-white
                font-semibold

                outline-none

                focus:border-violet-500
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

            {/* BUTTON */}

            <button

              onClick={fetchTopics}

              disabled={loading}

              className="
                bg-violet-600

                hover:bg-violet-500

                rounded-2xl

                font-bold

                transition-all

                duration-300
              "
            >

              {loading
                ? "Generating..."
                : "Generate Rankings"}

            </button>

          </div>

        </div>
        {error && (

  <div
    className="
      bg-red-500/10
      border
      border-red-500/30

      text-red-300

      rounded-2xl

      p-4

      mb-6
    "
  >
    {error}
  </div>
)}

        {/* RESULTS */}

        <div
  className="
    space-y-5
  "
>

  {topics.length === 0 && !loading && (

    <div
      className="
        text-center
        text-slate-400
        py-10
      "
    >
      Generate rankings to see topic probabilities.
    </div>

  )}


          {topics.map(
            (item) => (

              <div

                key={item.rank}

                className="
                  bg-zinc-950

                  border
                  border-zinc-800

                  rounded-3xl

                  p-6

                  flex
                  items-center
                  justify-between

                  hover:border-violet-500/40

                  transition-all
                "
              >

                {/* LEFT */}

                <div
                  className="
                    flex
                    items-center
                    gap-5
                  "
                >

                  <div
                    className="
                      w-14
                      h-14

                      rounded-2xl

                      bg-violet-500/10

                      border
                      border-violet-500/20

                      flex
                      items-center
                      justify-center

                      text-violet-400

                      font-black
                      text-lg
                    "
                  >

                    #{item.rank}

                  </div>

                  <div>

                    <h2
                      className="
                        text-2xl
                        font-black
                        capitalize
                      "
                    >

                      {item.topic}

                    </h2>

                    <p
                      className="
                        text-slate-500
                        mt-1
                      "
                    >

                      Predicted interview
                      frequency ranking

                    </p>

                  </div>

                </div>

                {/* RIGHT */}

                <div
                  className="
                    text-right
                  "
                >

                  <p
                    className="
                      text-4xl
                      font-black

                      text-violet-400
                    "
                  >

                    {item.probability}%

                  </p>

                  <p
                    className="
                      text-slate-500
                      text-sm
                      mt-1
                    "
                  >

                    Probability Score

                  </p>

                </div>

              </div>
            )
          )}

        </div>

      </div>

    </main>
  );
}