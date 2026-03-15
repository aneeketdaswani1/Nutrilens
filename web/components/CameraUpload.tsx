"use client";

import { useState, useRef } from "react";
import { api } from "@/lib/api";
import toast from "react-hot-toast";

interface CameraUploadProps {
  onSuccess?: (result: any) => void;
}

export function CameraUpload({ onSuccess }: CameraUploadProps) {
  const [isLoading, setIsLoading] = useState(false);
  const [preview, setPreview] = useState<string | null>(null);
  const fileInputRef = useRef<HTMLInputElement>(null);

  const handleFileSelect = async (file: File) => {
    // Show preview
    const reader = new FileReader();
    reader.onload = (e) => {
      setPreview(e.target?.result as string);
    };
    reader.readAsDataURL(file);

    // Upload to API
    setIsLoading(true);
    try {
      const response = await api.scanFood(file);
      toast.success("Food scanned successfully!");
      onSuccess?.(response.data);
    } catch (error: any) {
      toast.error(error.response?.data?.detail || "Failed to scan food");
    } finally {
      setIsLoading(false);
    }
  };

  const handleFileChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    const file = e.target.files?.[0];
    if (file) {
      handleFileSelect(file);
    }
  };

  return (
    <div className="w-full">
      <input
        ref={fileInputRef}
        type="file"
        accept="image/*"
        onChange={handleFileChange}
        className="hidden"
      />

      {preview ? (
        <div className="relative w-full aspect-video rounded-lg overflow-hidden bg-gray-100">
          <img
            src={preview}
            alt="Preview"
            className="w-full h-full object-cover"
          />
          {isLoading && (
            <div className="absolute inset-0 bg-black bg-opacity-50 flex items-center justify-center">
              <div className="text-white text-center">
                <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-white mx-auto mb-2"></div>
                <p>Analyzing food...</p>
              </div>
            </div>
          )}
          <button
            onClick={() => {
              setPreview(null);
              if (fileInputRef.current) fileInputRef.current.value = "";
            }}
            disabled={isLoading}
            className="absolute top-2 right-2 bg-red-500 hover:bg-red-600 text-white rounded-full p-2"
          >
            ✕
          </button>
        </div>
      ) : (
        <button
          onClick={() => fileInputRef.current?.click()}
          disabled={isLoading}
          className="w-full aspect-video rounded-lg border-2 border-dashed border-primary hover:bg-green-50 transition flex flex-col items-center justify-center bg-white"
        >
          <div className="text-4xl mb-2">📷</div>
          <p className="text-primary font-medium">Take a photo or upload image</p>
          <p className="text-xs text-gray-500 mt-1">JPG, PNG up to 10MB</p>
        </button>
      )}
    </div>
  );
}

export default CameraUpload;
