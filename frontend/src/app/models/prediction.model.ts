export interface ClassProbability {
  class_name: string;
  display_name: string;
  confidence: number; // 0-100
}

export interface PredictionResponse {
  predicted_class: string;
  display_name: string;
  crop: string;
  is_healthy: boolean;
  confidence: number; // 0-100
  description: string;
  recommendation: string;
  top_predictions: ClassProbability[];
  inference_time_ms: number;
}
