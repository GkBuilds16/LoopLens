

import {
  ProbabilityResponse
} from "@/types/prediction";

interface Props {

  result: ProbabilityResponse | null;
}export default function ProbabilityPanel({
  result,
}: Props) {

  if (!result) {

    return null;
  }

  return (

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
        Probability Analysis
      </h2>

      <div
        className="
          grid

          md:grid-cols-2

          gap-4
        "
      >

        {/* TOPIC */}

        <div
          className="
            bg-slate-800

            rounded-xl

            p-5
          "
        >

          <p
            className="
              text-slate-400

              text-sm

              mb-2
            "
          >
            Topic Probability
          </p>

          <h3
            className="
              text-3xl

              font-bold

              text-indigo-400
            "
          >
           {result.topic_probability.toFixed(2)}%
          </h3>

        </div>

        {/* PATTERN */}

        <div
          className="
            bg-slate-800

            rounded-xl

            p-5
          "
        >

          <p
            className="
              text-slate-400

              text-sm

              mb-2
            "
          >
            Pattern Probability
          </p>

          <h3
            className="
              text-3xl

              font-bold

              text-indigo-400
            "
          >
            {result.pattern_probability.toFixed(2)}%
          </h3>

        </div>

        {/* FINAL */}

        <div
          className="
            bg-slate-800

            rounded-xl

            p-5
          "
        >

          <p
            className="
              text-slate-400

              text-sm

              mb-2
            "
          >
            Final Probability
          </p>

          <h3
            className="
              text-3xl

              font-bold

              text-green-400
            "
          >
           {result.final_probability.toFixed(2)}%
          </h3>

        </div>

        {/* CONFIDENCE */}

        <div
          className="
            bg-slate-800

            rounded-xl

            p-5
          "
        >

          <p
            className="
              text-slate-400

              text-sm

              mb-2
            "
          >
            Confidence
          </p>

          <h3
            className="
              text-3xl

              font-bold

              text-yellow-400
            "
          >
            {result.confidence}
          </h3>

        </div>

      </div>

    </div>
  );
}