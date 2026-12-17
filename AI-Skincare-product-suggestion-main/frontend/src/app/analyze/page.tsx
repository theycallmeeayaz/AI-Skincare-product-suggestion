"use client";

import { useState } from "react";
import { useRouter } from "next/navigation";
import Link from "next/link";
import { ScanFace, Upload, CheckCircle2 } from "lucide-react";
import { analyzeSkin, getToken } from "@/lib/api";

const QUESTIONS = [
  {
    key: "midday_shine",
    label: "Does your face get shiny by midday?",
    options: [
      { value: "yes_all_over", label: "Yes, all over" },
      { value: "yes_tzone_only", label: "Yes, but only T-zone" },
      { value: "no", label: "No" },
    ],
  },
  {
    key: "after_wash_feel",
    label: "How does your skin feel right after washing your face?",
    options: [
      { value: "tight_dry", label: "Tight / dry" },
      { value: "comfortable", label: "Comfortable" },
      { value: "still_oily", label: "Still oily" },
    ],
  },
  {
    key: "visible_pores",
    label: "How visible are your pores?",
    options: [
      { value: "yes_large", label: "Large and visible" },
      { value: "some", label: "Somewhat visible" },
      { value: "barely", label: "Barely visible" },
      { value: "no", label: "Not visible" },
    ],
  },
  {
    key: "flaking_or_rough_patches",
    label: "Do you experience flaking or rough patches?",
    options: [
      { value: "yes_often", label: "Often" },
      { value: "sometimes", label: "Sometimes" },
      { value: "rarely", label: "Rarely" },
      { value: "never", label: "Never" },
    ],
  },
  {
    key: "acne_frequency",
    label: "How often do you get acne/breakouts?",
    options: [
      { value: "frequent", label: "Frequent" },
      { value: "occasional", label: "Occasional" },
      { value: "rare", label: "Rare" },
      { value: "never", label: "Never" },
    ],
  },
  {
    key: "reacts_to_new_products",
    label: "Does your skin react badly to new products?",
    options: [
      { value: "yes_often", label: "Yes, often" },
      { value: "sometimes", label: "Sometimes" },
      { value: "rarely", label: "Rarely" },
      { value: "never", label: "Never" },
    ],
  },
  {
    key: "oiliness_by_evening",
    label: "By evening, how does your skin feel?",
    options: [
      { value: "very_oily", label: "Very oily" },
      { value: "slightly_oily", label: "Slightly oily" },
      { value: "normal", label: "Normal" },
      { value: "dry", label: "Dry" },
    ],
  },
];

export default function AnalyzePage() {
  const [answers, setAnswers] = useState<Record<string, string>>({});
  const [image, setImage] = useState<File | null>(null);
  const [imagePreview, setImagePreview] = useState<string | null>(null);
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);
  const router = useRouter();

  const answeredCount = Object.keys(answers).length;
  const progressPercent = Math.round((answeredCount / QUESTIONS.length) * 100);

  function handleAnswer(key: string, value: string) {
    setAnswers((prev) => ({ ...prev, [key]: value }));
  }

  function handleImageChange(file: File | null) {
    setImage(file);
    if (file) {
      setImagePreview(URL.createObjectURL(file));
    } else {
      setImagePreview(null);
    }
  }

  async function handleSubmit(e: React.FormEvent) {
    e.preventDefault();
    setError("");

    if (!getToken()) {
      router.push("/login");
      return;
    }
    if (!image) {
      setError("Please upload a photo.");
      return;
    }
    if (answeredCount < QUESTIONS.length) {
      setError("Please answer all questions.");
      return;
    }

    setLoading(true);
    try {
      const formData = new FormData();
      Object.entries(answers).forEach(([key, value]) => formData.append(key, value));
      formData.append("image", image);

      const result = await analyzeSkin(formData);
      sessionStorage.setItem("latest_analysis", JSON.stringify(result));
      router.push(`/results/${result.skin_profile_id}`);
    } catch (err) {
      setError(err instanceof Error ? err.message : "Analysis failed");
    } finally {
      setLoading(false);
    }
  }

  return (
    <div className="min-h-screen bg-gray-50">
      <nav className="px-6 md:px-12 py-5 bg-white border-b">
        <Link href="/" className="text-xl font-bold text-gray-900">
          SkinSense
        </Link>
      </nav>

      <div className="max-w-2xl mx-auto px-4 py-10">
        <div className="text-center mb-8">
          <div className="inline-flex bg-blue-100 text-blue-600 p-3 rounded-full mb-3">
            <ScanFace size={28} />
          </div>
          <h1 className="text-2xl font-bold text-gray-900">Let&apos;s Analyze Your Skin</h1>
          <p className="text-gray-500 text-sm mt-1">Answer a few quick questions and upload a photo</p>
        </div>

        {/* Progress bar */}
        <div className="mb-8">
          <div className="flex justify-between text-xs text-gray-500 mb-1">
            <span>{answeredCount} of {QUESTIONS.length} answered</span>
            <span>{progressPercent}%</span>
          </div>
          <div className="w-full bg-gray-200 rounded-full h-2">
            <div
              className="bg-blue-600 h-2 rounded-full transition-all duration-300"
              style={{ width: `${progressPercent}%` }}
            />
          </div>
        </div>

        <form onSubmit={handleSubmit} className="space-y-5">
          {QUESTIONS.map((q, idx) => (
            <div key={q.key} className="bg-white rounded-xl shadow-sm border border-gray-100 p-5">
              <div className="flex items-start gap-2 mb-3">
                {answers[q.key] ? (
                  <CheckCircle2 size={18} className="text-green-500 mt-0.5 flex-shrink-0" />
                ) : (
                  <span className="text-xs font-semibold text-gray-400 bg-gray-100 rounded-full w-[18px] h-[18px] flex items-center justify-center mt-0.5 flex-shrink-0">
                    {idx + 1}
                  </span>
                )}
                <p className="font-medium text-gray-900">{q.label}</p>
              </div>
              <div className="flex flex-wrap gap-2 ml-6">
                {q.options.map((opt) => (
                  <button
                    type="button"
                    key={opt.value}
                    onClick={() => handleAnswer(q.key, opt.value)}
                    className={`px-3 py-1.5 rounded-lg border text-sm transition ${
                      answers[q.key] === opt.value
                        ? "bg-blue-600 text-white border-blue-600"
                        : "bg-white text-gray-700 border-gray-200 hover:border-blue-300"
                    }`}
                  >
                    {opt.label}
                  </button>
                ))}
              </div>
            </div>
          ))}

          <div className="bg-white rounded-xl shadow-sm border border-gray-100 p-5">
            <p className="font-medium text-gray-900 mb-3">Upload a clear, front-facing photo</p>
            <label className="flex flex-col items-center justify-center border-2 border-dashed border-gray-200 rounded-lg py-8 cursor-pointer hover:border-blue-300 transition">
              {imagePreview ? (
                // eslint-disable-next-line @next/next/no-img-element
                <img src={imagePreview} alt="Preview" className="h-32 rounded-lg object-cover mb-2" />
              ) : (
                <Upload size={28} className="text-gray-400 mb-2" />
              )}
              <span className="text-sm text-gray-500">
                {image ? image.name : "Click to choose a photo"}
              </span>
              <input
                type="file"
                accept="image/*"
                onChange={(e) => handleImageChange(e.target.files?.[0] || null)}
                className="hidden"
              />
            </label>
          </div>

          {error && <p className="text-red-500 text-sm text-center">{error}</p>}

          <button
            type="submit"
            disabled={loading}
            className="w-full bg-blue-600 text-white py-3 rounded-lg font-medium hover:bg-blue-700 disabled:opacity-50 transition"
          >
            {loading ? "Analyzing your skin..." : "Analyze My Skin"}
          </button>
        </form>
      </div>
    </div>
  );
}