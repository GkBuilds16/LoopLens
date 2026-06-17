export interface Prediction {
  pair: string;
  probability: number;
  ml_prob: number;
  smart_score: number;
}

export interface TopicInsight {

  topic: string;

  probability: number;

  top_patterns: string[];
}

export interface PredictionResponse {

  predictions: Prediction[];

  topic_insights?: TopicInsight[];
}

export interface ProbabilityResponse {

  topic_probability: number;

  pattern_probability: number;

  final_probability: number;

  confidence: string;
}