"use client";

import { useEffect, useState } from "react";
import { useParams } from "next/navigation";
import Link from "next/link";
import { Sparkles, Star, ExternalLink, AlertCircle, Search, Loader2 } from "lucide-react";
import { getRecommendations, getLiveRecommendations } from "@/lib/api";

interface Recommendation {
  product_id: number;
  name: string;
  brand: string;
  category: string;
  price_inr: number;
  rating: number;
  num_reviews: number;
  product_url: string;
  match_score: number;
}

interface ResultsData {
  skin_profile_id: number;
  skin_type: string;
  detected_concerns: string[];
  recommendations: Recommendation[];
}

interface LiveProduct {
  title: string;
  price_inr: number | null;
  rating: number | null;
  rating_count: number | null;
  source: string;
  link: string;
  image_url: string;
  match_score: number;
}

const CATEGORIES = ["sunscreen", "cleanser", "moisturizer", "serum", "face wash"];

const SKIN_TYPE_COLORS: Record<string, string> = {
  oily: "bg-amber-100 text-amber-700",
  dry: "bg-orange-100 text-orange-700",
  combination: "bg-purple-100 text-purple-700",
  normal: "bg-green-100 text-green-700",
  sensitive: "bg-pink-100 text-pink-700",
};

export default function ResultsPage() {
  const params = useParams();
  const id = params.id as string;

  const [data, setData] = useState<ResultsData | null>(null);
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(true);

  const [selectedCategory, setSelectedCategory] = useState(CATEGORIES[0]);
  const [liveResults, setLiveResults] = useState<LiveProduct[] | null>(null);
  const [liveLoading, setLiveLoading] = useState(false);
  const [liveError, setLiveError] = useState("");

  useEffect(() => {
    async function fetchData() {
      try {
        const result = await getRecommendations(Number(id));
        setData(result);
      } catch (err) {
        setError(err instanceof Error ? err.message : "Failed to load results");
      } finally {
        setLoading(false);
      }
    }
    fetchData();
  }, [id]);
  
  async function handleLiveSearch() {
    setLiveLoading(true);
    setLiveError("");
    setLiveResults(null);
    try {
      const result = await getLiveRecommendations(Number(id), selectedCategory);
      setLiveResults(result.live_recommendations);
    } catch (err) {
      setLiveError(err instanceof Error ? err.message : "Live search failed");
    } finally {
      setLiveLoading(false);
    }
  }
  if (loading) {
    return (
      <div className="min-h-screen flex flex-col items-center justify-center bg-gray-50">
        <div className="animate-spin h-8 w-8 border-4 border-blue-600 border-t-transparent rounded-full mb-4" />
        <p className="text-gray-500">Loading your results...</p>
      </div>
    );
  }

  if (error) {
    return (
      <div className="min-h-screen flex flex-col items-center justify-center bg-gray-50 px-4">
        <AlertCircle size={32} className="text-red-500 mb-3" />
        <p className="text-red-500 text-center">{error}</p>
        <Link href="/analyze" className="mt-4 text-blue-600 hover:underline text-sm">
          Try analyzing again
        </Link>
      </div>
    );
  }

  if (!data) return null;

  const skinTypeColor = SKIN_TYPE_COLORS[data.skin_type] || "bg-gray-100 text-gray-700";

  return (
    <div className="min-h-screen bg-gray-50">
      <nav className="px-6 md:px-12 py-5 bg-white border-b">
        <Link href="/" className="text-xl font-bold text-gray-900">
          SkinSense
        </Link>
      </nav>

      <div className="max-w-2xl mx-auto px-4 py-10">
        {/* Summary card */}
        <div className="bg-white rounded-2xl shadow-sm border border-gray-100 p-6 mb-8">
          <div className="flex items-center gap-3 mb-4">
            <div className="bg-blue-100 text-blue-600 p-2.5 rounded-full">
              <Sparkles size={20} />
            </div>
            <h1 className="text-xl font-bold text-gray-900">Your Skin Analysis</h1>
          </div>

          <div className="flex flex-wrap items-center gap-2 mb-4">
            <span className="text-gray-500 text-sm">Skin Type:</span>
            <span className={`px-3 py-1 rounded-full text-sm font-medium capitalize ${skinTypeColor}`}>
              {data.skin_type}
            </span>
          </div>

          <div>
            <span className="text-gray-500 text-sm block mb-2">Detected Concerns:</span>
            {data.detected_concerns.length > 0 ? (
              <div className="flex flex-wrap gap-2">
                {data.detected_concerns.map((concern) => (
                  <span
                    key={concern}
                    className="px-3 py-1 rounded-full text-sm bg-gray-100 text-gray-700 capitalize"
                  >
                    {concern.replace(/_/g, " ")}
                  </span>
                ))}
              </div>
            ) : (
              <span className="text-sm text-gray-400">No significant concerns detected</span>
            )}
          </div>
        </div>

        <h2 className="text-lg font-semibold text-gray-900 mb-4">Recommended For You</h2>

        {data.recommendations.length === 0 ? (
          <div className="bg-white rounded-xl border border-gray-100 p-8 text-center text-gray-500">
            No matching products found yet. Try expanding the product catalog.
          </div>
        ) : (
          <div className="space-y-4">
            {data.recommendations.map((product, idx) => (
              <div
                key={product.product_id}
                className="bg-white rounded-xl shadow-sm border border-gray-100 p-5 flex justify-between items-start gap-4"
              >
                <div className="flex-1 min-w-0">
                  <div className="flex items-center gap-2 mb-1">
                    {idx === 0 && (
                      <span className="bg-blue-600 text-white text-xs font-semibold px-2 py-0.5 rounded-full">
                        Best Match
                      </span>
                    )}
                    <p className="font-semibold text-gray-900 truncate">{product.name}</p>
                  </div>
                  <p className="text-sm text-gray-500 mb-1">
                    {product.brand} · <span className="capitalize">{product.category}</span>
                  </p>
                  <div className="flex items-center gap-3 text-sm text-gray-600">
                    <span className="font-medium text-gray-900">₹{product.price_inr}</span>
                    <span className="flex items-center gap-1">
                      <Star size={14} className="fill-amber-400 text-amber-400" />
                      {product.rating} ({product.num_reviews.toLocaleString()})
                    </span>
                  </div>
                  <div className="mt-2 flex items-center gap-2">
                    <div className="w-24 bg-gray-100 rounded-full h-1.5">
                      <div
                        className="bg-blue-600 h-1.5 rounded-full"
                        style={{ width: `${Math.min(product.match_score, 100)}%` }}
                      />
                    </div>
                    <span className="text-xs text-gray-400">{product.match_score}% match</span>
                  </div>
                </div>
                <a
                  href={product.product_url}
                  target="_blank"
                  rel="noopener noreferrer"
                  className="flex items-center gap-1 bg-blue-600 text-white px-4 py-2 rounded-lg text-sm hover:bg-blue-700 whitespace-nowrap flex-shrink-0"
                >
                  View <ExternalLink size={14} />
                </a>
              </div>
            ))}
          </div>
        )}

        {/* Live Search Agent Section */}
        <div className="mt-10 bg-white rounded-xl shadow-sm border border-gray-100 p-6">
          <div className="flex items-center gap-2 mb-1">
            <Search size={18} className="text-blue-600" />
            <h2 className="text-lg font-semibold text-gray-900">Search Live Across the Web</h2>
          </div>
          <p className="text-sm text-gray-500 mb-4">
            Get real-time results from Indian e-commerce sites, ranked by rating and price.
          </p>

          <div className="flex flex-wrap gap-2 mb-4">
            {CATEGORIES.map((cat) => (
              <button
                key={cat}
                onClick={() => setSelectedCategory(cat)}
                className={`px-3 py-1.5 rounded-lg border text-sm capitalize transition ${
                  selectedCategory === cat
                    ? "bg-blue-600 text-white border-blue-600"
                    : "bg-white text-gray-700 border-gray-200 hover:border-blue-300"
                }`}
              >
                {cat}
              </button>
            ))}
          </div>

          <button
            onClick={handleLiveSearch}
            disabled={liveLoading}
            className="flex items-center justify-center gap-2 bg-blue-600 text-white px-5 py-2.5 rounded-lg text-sm font-medium hover:bg-blue-700 disabled:opacity-50 transition"
          >
            {liveLoading ? (
              <>
                <Loader2 size={16} className="animate-spin" /> Searching live...
              </>
            ) : (
              <>Search Live for {selectedCategory}</>
            )}
          </button>

          {liveError && <p className="text-red-500 text-sm mt-3">{liveError}</p>}

          {liveResults && (
            <div className="space-y-3 mt-5">
              {liveResults.length === 0 ? (
                <p className="text-gray-500 text-sm">No live results found. Try a different category.</p>
              ) : (
                liveResults.map((product, idx) => (
                  <div
                    key={idx}
                    className="border border-gray-100 rounded-lg p-4 flex justify-between items-start gap-4"
                  >
                    <div className="flex-1 min-w-0">
                      <p className="font-medium text-gray-900 truncate">{product.title}</p>
                      <p className="text-sm text-gray-500 mt-0.5">{product.source}</p>
                      <div className="flex items-center gap-3 text-sm text-gray-600 mt-1">
                        {product.price_inr && (
                          <span className="font-medium text-gray-900">₹{product.price_inr}</span>
                        )}
                        {product.rating && (
                          <span className="flex items-center gap-1">
                            <Star size={13} className="fill-amber-400 text-amber-400" />
                            {product.rating}
                            {product.rating_count ? ` (${product.rating_count})` : ""}
                          </span>
                        )}
                      </div>
                    </div>
                    <a
                      href={product.link}
                      target="_blank"
                      rel="noopener noreferrer"
                      className="flex items-center gap-1 text-blue-600 text-sm font-medium hover:underline whitespace-nowrap flex-shrink-0"
                    >
                      View <ExternalLink size={13} />
                    </a>
                  </div>
                ))
              )}
            </div>
          )}
        </div>

        <div className="text-center mt-8">
          <Link href="/analyze" className="text-blue-600 hover:underline text-sm">
            Run another analysis
          </Link>
        </div>
      </div>
    </div>
  );
}