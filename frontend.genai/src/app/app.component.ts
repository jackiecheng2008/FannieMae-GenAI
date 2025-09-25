import { Component, computed, signal } from '@angular/core';
import { CommonModule, JsonPipe } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { ApiService } from './services/api.service';

type UseCase =
  | 'sql_generation' | 'classification' | 'summarization' | 'rag_query' | 'redaction'
  | 'sentiment' | 'moderate' | 'embed' | 'batch' | 'cost_estimate' | 'tool_plan' | 'json_extract' | 'sql_explain';

@Component({
  selector: 'app-root',
  standalone: true,
  imports: [CommonModule, FormsModule, JsonPipe],
  templateUrl: './app.component.html',
  styleUrls: ['./app.component.css']
})
export class AppComponent {
  title = 'FNM GenAI Workbench';
  models = [
    { id: 'anthropic.claude-3-5-sonnet-20240620', label: 'Claude 3.5 Sonnet' },
    { id: 'cohere.command-r-plus', label: 'Cohere Command R+' },
    { id: 'meta.llama3-70b-instruct-v1', label: 'Llama 3 70B Instruct' },
    { id: 'mistral.mistral-large-2407', label: 'Mistral Large' },
    { id: 'amazon.titan-text-premier-v1', label: 'Amazon Titan Text' },
  ];
  useCases: { id: UseCase, label: string }[] = [
    { id: 'sql_generation', label: 'Generate Athena SQL' },
    { id: 'sql_explain', label: 'Explain SQL (NL)' },
    { id: 'classification', label: 'Text Classification (risk/delinquency)' },
    { id: 'summarization', label: 'Summarization' },
    { id: 'rag_query', label: 'RAG Query (policies/docs)' },
    { id: 'redaction', label: 'PII Redaction' },
    { id: 'sentiment', label: 'Sentiment Analysis' },
    { id: 'moderate', label: 'Content Moderation' },
    { id: 'embed', label: 'Embeddings (vector preview)' },
    { id: 'cost_estimate', label: 'Cost Estimate' },
    { id: 'batch', label: 'Batch Inference (multi prompts)' },
    { id: 'tool_plan', label: 'Tool-call Planning (JSON)' },
    { id: 'json_extract', label: 'JSON-mode Extraction (schema)' },
  ];

  model = signal(this.models[0].id);
  useCase = signal<UseCase>('sql_generation');
  temperature = signal(0.2);
  maxTokens = signal(1500);

  // SQL params
  year = signal(2025);
  monthFrom = signal(6);
  monthTo = signal(8);

  // prompt and batch inputs
  prompt = signal('');
  batchText = signal(''); // newline separated
  jsonSchema = signal<string>('{"type":"object","properties":{"risk":{"type":"string"}},"required":["risk"]}');

  // file
  fileBase64 = signal<string | null>(null);
  fileName = signal<string | null>(null);

  loading = signal(false);
  result = signal<any | null>(null);
  error = signal<string | null>(null);

  templatePrompt = computed(() => {
    switch (this.useCase()) {
      case 'classification':
        return 'Classify into {"risk":"low|medium|high","rationale":"..."}. Text:';
      case 'summarization':
        return 'Summarize into <=7 bullets with key amounts and dates:';
      case 'rag_query':
        return 'Answer using the provided context (include citations). Question:';
      case 'redaction':
        return 'Redact PII (names, SSNs, addresses, emails, phones) by replacing with [REDACTED]. Text:';
      case 'sentiment':
        return 'Return JSON {"sentiment":"positive|neutral|negative","confidence":0..1,"evidence":[...]} for:';
      case 'moderate':
        return 'Return safety categories and risk levels for the following text:';
      case 'embed':
        return 'Return an embedding vector for the text:';
      case 'cost_estimate':
        return 'Estimate tokens and cost for generating a summary of the following text:';
      case 'tool_plan':
        return 'Given the user request, produce a JSON tool plan with function names and arguments:';
      case 'json_extract':
        return 'Extract values according to the provided JSON schema (fail if missing):';
      case 'sql_explain':
        return 'Explain this SQL in plain language (step-by-step, column by column):';
      default:
        return 'Generate Athena SQL to compute mortgage delinquency flags for the specified time window using partitions year/month.';
    }
  });

  constructor(private api: ApiService) {}

  onFile(e: Event) {
    const input = e.target as HTMLInputElement;
    const file = input.files?.[0];
    if (!file) return;
    this.fileName.set(file.name);
    const reader = new FileReader();
    reader.onload = () => {
      const base64 = (reader.result as string).split(',').pop() || '';
      this.fileBase64.set(base64);
    };
    reader.readAsDataURL(file);
  }

  async onRun() {
    this.loading.set(true); this.error.set(null); this.result.set(null);
    try {
      if (this.useCase() === 'sql_generation') {
        const gen = await this.api.generateSql({
          modelId: this.model(),
          temperature: this.temperature(),
          maxTokens: this.maxTokens(),
          year: this.year(),
          month_from: this.monthFrom(),
          month_to: this.monthTo()
        }).toPromise();
        const run = await this.api.runSql(gen?.sql).toPromise();
        this.result.set({ generated: gen, executed: run });
      } else {
        const inputs = this.batchText().trim()
          ? this.batchText().split('\n').map(s => s.trim()).filter(Boolean)
          : undefined;
        const schemaJson = this.useCase()==='json_extract' ? JSON.parse(this.jsonSchema()) : undefined;
        const out = await this.api.infer({
          modelId: this.model(),
          task: this.useCase(),
          prompt: `${this.templatePrompt()}\n\n${this.prompt()}`,
          temperature: this.temperature(),
          maxTokens: this.maxTokens(),
          inputs,
          schemaJson,
          fileBase64: this.fileBase64(),
          fileName: this.fileName()
        }).toPromise();
        this.result.set(out);
      }
    } catch (e: any) {
      this.error.set(e?.message ?? String(e));
    } finally {
      this.loading.set(false);
    }
  }
}
