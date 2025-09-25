import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { environment } from '../../environments/environment';
import { InferRequest, SqlGenRequest } from '../models';

@Injectable({ providedIn: 'root' })
export class ApiService {
  private base = environment.apiBase;
  constructor(private http: HttpClient) {}

  generateSql(req: SqlGenRequest) {
    return this.http.post<any>(`${this.base}/generate-sql`, req);
  }
  runSql(sql: string) {
    return this.http.post<any>(`${this.base}/run-sql`, { sql });
  }
  infer(req: any) {
    return this.http.post<any>(`${this.base}/infer`, req);
  }
}
