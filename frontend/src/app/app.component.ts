import { Component, ViewChild, ElementRef } from '@angular/core';
import { CommonModule } from '@angular/common';
import { PredictionService } from './services/prediction.service';
import { PredictionResponse } from './models/prediction.model';

const GAUGE_RADIUS = 58;
const GAUGE_CIRCUMFERENCE = 2 * Math.PI * GAUGE_RADIUS;

@Component({
  selector: 'app-root',
  standalone: true,
  imports: [CommonModule],
  templateUrl: './app.component.html',
  styleUrl: './app.component.css',
})
export class AppComponent {
  @ViewChild('fileInput') fileInputRef!: ElementRef<HTMLInputElement>;

  selectedFile: File | null = null;
  previewUrl: string | null = null;
  isDragging = false;
  loading = false;
  errorMsg: string | null = null;
  result: PredictionResponse | null = null;

  readonly circumference = GAUGE_CIRCUMFERENCE;

  constructor(private predictionService: PredictionService) {}

  onDragOver(event: DragEvent): void {
    event.preventDefault();
    this.isDragging = true;
  }

  onDragLeave(event: DragEvent): void {
    event.preventDefault();
    this.isDragging = false;
  }

  onDrop(event: DragEvent): void {
    event.preventDefault();
    this.isDragging = false;
    const file = event.dataTransfer?.files?.[0];
    if (file) {
      this.setFile(file);
    }
  }

  onFileSelected(event: Event): void {
    const input = event.target as HTMLInputElement;
    const file = input.files?.[0];
    if (file) {
      this.setFile(file);
    }
  }

  openFileBrowser(): void {
    this.fileInputRef.nativeElement.click();
  }

  private setFile(file: File): void {
    if (!file.type.startsWith('image/')) {
      this.errorMsg = 'Please choose an image file (JPG, PNG, or WEBP).';
      return;
    }
    this.errorMsg = null;
    this.result = null;
    this.selectedFile = file;

    const reader = new FileReader();
    reader.onload = () => {
      this.previewUrl = reader.result as string;
    };
    reader.readAsDataURL(file);
  }

  analyze(): void {
    if (!this.selectedFile) {
      return;
    }
    this.loading = true;
    this.errorMsg = null;
    this.result = null;

    this.predictionService.predict(this.selectedFile).subscribe({
      next: (response) => {
        this.result = response;
        this.loading = false;
      },
      error: (err) => {
        this.loading = false;
        if (err.status === 0) {
          this.errorMsg = 'Cannot reach the backend. Is the FastAPI server running on port 8000?';
        } else {
          this.errorMsg = err?.error?.detail || 'Something went wrong while analyzing this image.';
        }
      },
    });
  }

  reset(): void {
    this.selectedFile = null;
    this.previewUrl = null;
    this.result = null;
    this.errorMsg = null;
    if (this.fileInputRef) {
      this.fileInputRef.nativeElement.value = '';
    }
  }

  dashOffset(confidencePercent: number): number {
    const clamped = Math.max(0, Math.min(100, confidencePercent));
    return this.circumference - (clamped / 100) * this.circumference;
  }
}
