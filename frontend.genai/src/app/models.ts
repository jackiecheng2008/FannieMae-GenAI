export interface InferRequest {
  modelId: string;
  task:
    | 'classification' | 'summarization' | 'rag_query' | 'redaction'
    | 'sentiment' | 'moderate' | 'embed' | 'batch' | 'cost_estimate'
    | 'tool_plan' | 'json_extract' | 'sql_explain';
  prompt?: string;
  inputs?: string[];
  schemaJson?: any;
  temperature: number;
  maxTokens: number;
  fileBase64?: string;
  fileName?: string;
}
export interface SqlGenRequest {
  modelId: string;
  temperature: number;
  maxTokens: number;
  year: number;
  month_from: number;
  month_to: number;
}
