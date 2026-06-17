import api from "./api";

import {
  PredictionResponse,
} from "@/types/prediction";

export const generatePredictions =
  async (
    role: string,
    level: string
  ): Promise<PredictionResponse> => {

    try {

  const response =
    await api.post(
      "/predict",
      {
        role,
        level,
      }
    );

  return response.data;

} catch (error) {

  console.error(
    "Prediction API Error:",
    error
  );

  throw new Error(
    "Failed to generate predictions."
  );
}
  };
import {
  ProbabilityResponse,
} from "@/types/prediction";
export const fetchProbability =
  async (
    role: string,
    level: string,
    topic: string,
    pattern: string
  ): Promise<ProbabilityResponse> => {

    try {

  const response =
    await api.post(
      "/probability",
      {
        role,
        level,
        topic,
        pattern,
      }
    );

  return response.data;

} catch (error) {

  console.error(
    "Probability API Error:",
    error
  );

  throw new Error(
    "Failed to fetch probability."
  );
}
  };