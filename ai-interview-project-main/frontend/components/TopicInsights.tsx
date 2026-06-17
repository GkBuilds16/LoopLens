import {
  TopicInsight,
} from "@/types/prediction";

interface Props {

  insights: TopicInsight[];
}

export default function TopicInsights({
  insights,
}: Props) {

  if (
    !insights ||
    insights.length === 0
  ) {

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
        Topic Insights
      </h2>

      <div
        className="
          grid

          gap-5
        "
      >

        {insights.map(
          (
            item,
            index
          ) => (

            <div
              key={index}
              className="
                bg-slate-800

                rounded-xl

                p-5
              "
            >

              {/* HEADER */}

              <div
                className="
                  flex

                  justify-between

                  items-center

                  mb-4
                "
              >

                <h3
                  className="
                    text-xl

                    font-semibold
                  "
                >
                  {item.topic}
                </h3>

                <div
                  className="
                    text-indigo-400

                    font-bold
                  "
                >
                  {item.probability}%
                </div>

              </div>

              {/* PATTERNS */}

              <div
                className="
                  flex

                  flex-wrap

                  gap-3
                "
              >

                {item.top_patterns.map(
                  (
                    pattern,
                    idx
                  ) => (

                    <div
                      key={idx}
                      className="
                        px-4
                        py-2

                        rounded-xl

                        bg-indigo-600/20

                        border
                        border-indigo-500/20

                        text-sm
                      "
                    >
                      {pattern}
                    </div>
                  )
                )}

              </div>

            </div>
          )
        )}

      </div>

    </div>
  );
}