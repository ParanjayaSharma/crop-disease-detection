import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';
import { environment } from '../../environments/environment';
import { PredictionResponse } from '../models/prediction.model';

@Injectable({ providedIn: 'root' })
export class PredictionService {
  private readonly apiUrl = environment.apiUrl;

  constructor(private http: HttpClient) {}

  predict(file: File): Observable<PredictionResponse> {
    const formData = new FormData();
    formData.append('file', file);
    return this.http.post<PredictionResponse>(`${this.apiUrl}/predict`, formData);
  }

  checkHealth(): Observable<{ status: string; model_loaded: boolean; num_classes: number }> {
    return this.http.get<{ status: string; model_loaded: boolean; num_classes: number }>(
      `${this.apiUrl}/health`
    );
  }
}
