'use client';

import { useState } from 'react';
import SearchForm from '../components/SearchForm';
import RecommendationsList from '../components/RecommendationsList';
import LoadingSpinner from '../components/LoadingSpinner';

export default function Home() {
  const [recommendations, setRecommendations] = useState([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');
  const [userQuery, setUserQuery] = useState('');
  const [hasSearched, setHasSearched] = useState(false);

  const API_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000';

  const handleSearch = async (prompt) => {
    setUserQuery(prompt);
    setHasSearched(true);
    setLoading(true);
    setError('');
    setRecommendations([]);

    try {
      const response = await fetch(`${API_URL}/api/v1/suggest`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ prompt }),
      });

      const data = await response.json();

      if (data.status === 'success') {
        setRecommendations(data.recommendations || []);
      } else {
        setError(data.detail || 'Failed to generate recommendations');
      }
    } catch (err) {
      setError('Error connecting to backend. Please try again.');
      console.error('Error:', err);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 via-white to-indigo-50">
      {/* Navigation Bar */}
      <nav className="sticky top-0 z-50 bg-white/80 backdrop-blur-md shadow-sm border-b border-gray-100">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex items-center justify-between h-16">
            <div className="flex items-center space-x-3">
              <div className="w-10 h-10 bg-gradient-to-br from-blue-600 to-indigo-600 rounded-lg flex items-center justify-center shadow-lg">
                <span className="text-white font-bold text-xl">📊</span>
              </div>
              <div>
                <h1 className="text-xl font-bold bg-gradient-to-r from-blue-600 to-indigo-600 bg-clip-text text-transparent">
                  FinChat
                </h1>
                <p className="text-xs text-gray-500">AI-Powered Mutual Fund Advisor</p>
              </div>
            </div>
            <div className="hidden md:flex items-center space-x-6 text-sm text-gray-600">
              <span className="flex items-center space-x-1">
                <span>🔍</span>
                <span>2000+ Funds</span>
              </span>
              <span className="flex items-center space-x-1">
                <span>🤖</span>
                <span>AI-Powered</span>
              </span>
              <span className="flex items-center space-x-1">
                <span>⚡</span>
                <span>Instant Results</span>
              </span>
            </div>
          </div>
        </div>
      </nav>

      {/* Main Content */}
      <main className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-12">
        {/* Hero Section */}
        {recommendations.length === 0 && !loading && !hasSearched && (
          <div className="text-center mb-16">
            <div className="mb-6">
              <h2 className="text-5xl font-bold text-gray-900 mb-4">
                Find Your <span className="bg-gradient-to-r from-blue-600 to-indigo-600 bg-clip-text text-transparent">Perfect Mutual Funds</span>
              </h2>
              <p className="text-xl text-gray-600 max-w-3xl mx-auto mb-8">
                Just describe your investment goals. Our AI analyzes 2000+ mutual funds and gives you personalized recommendations instantly.
              </p>
            </div>

            {/* Stats */}
            <div className="grid grid-cols-3 gap-4 max-w-md mx-auto mb-12">
              <div className="p-4 bg-white rounded-lg shadow-sm border border-gray-100">
                <p className="text-2xl font-bold text-blue-600">2000+</p>
                <p className="text-xs text-gray-600 mt-1">Funds Analyzed</p>
              </div>
              <div className="p-4 bg-white rounded-lg shadow-sm border border-gray-100">
                <p className="text-2xl font-bold text-indigo-600">10</p>
                <p className="text-xs text-gray-600 mt-1">Top Picks</p>
              </div>
              <div className="p-4 bg-white rounded-lg shadow-sm border border-gray-100">
                <p className="text-2xl font-bold text-purple-600">100%</p>
                <p className="text-xs text-gray-600 mt-1">Free</p>
              </div>
            </div>
          </div>
        )}

        {/* Search Form */}
        <div className="mb-12">
          <SearchForm onSearch={handleSearch} loading={loading} />
        </div>

        {/* Loading State */}
        {loading && <LoadingSpinner />}

        {/* Error State */}
        {error && (
          <div className="bg-red-50 border-l-4 border-red-500 p-6 mb-8 rounded-lg shadow-sm">
            <div className="flex items-start">
              <span className="text-2xl mr-4">❌</span>
              <div>
                <p className="text-red-900 font-semibold">Something went wrong</p>
                <p className="text-red-800 text-sm mt-1">{error}</p>
              </div>
            </div>
          </div>
        )}

        {/* Results Section */}
        {recommendations.length > 0 && !loading && (
          <div>
            {/* Query Summary Card */}
            <div className="mb-8 p-6 bg-gradient-to-r from-blue-500 to-indigo-600 rounded-xl shadow-lg text-white">
              <p className="text-sm opacity-90">Your Investment Query</p>
              <p className="text-2xl font-semibold mt-2">"{userQuery}"</p>
            </div>

            {/* Results Header */}
            <div className="mb-8">
              <div className="flex items-center space-x-3 mb-2">
                <div className="w-1 h-8 bg-gradient-to-b from-blue-600 to-indigo-600 rounded"></div>
                <h3 className="text-3xl font-bold text-gray-900">
                  Top {recommendations.length} Recommended Funds
                </h3>
              </div>
              <p className="text-gray-600 ml-4">
                Personalized selections powered by AI analysis of all available mutual funds
              </p>
            </div>

            {/* Recommendations List */}
            <RecommendationsList recommendations={recommendations} />

            {/* Disclaimer */}
            <div className="mt-12 p-6 bg-gradient-to-r from-amber-50 to-orange-50 border-l-4 border-amber-400 rounded-lg shadow-sm">
              <div className="flex items-start space-x-4">
                <span className="text-2xl">⚠️</span>
                <div>
                  <p className="font-semibold text-amber-900">Educational Disclaimer</p>
                  <p className="text-amber-800 text-sm mt-2">
                    This is an AI-powered educational tool analyzing 2000+ mutual funds based on your query. These recommendations are NOT financial advice. 
                    Please consult with a qualified financial advisor or SEBI-registered investment professional before making any investment decisions. 
                    Past performance does not guarantee future results.
                  </p>
                </div>
              </div>
            </div>
          </div>
        )}

        {/* No Results State */}
        {hasSearched && recommendations.length === 0 && !loading && (
          <div className="text-center py-16">
            <div className="mb-4 text-5xl">🔍</div>
            <p className="text-gray-600 text-lg">No recommendations found for your query.</p>
            <p className="text-gray-500 text-sm mt-2">Please try describing your investment goals differently.</p>
          </div>
        )}
      </main>

      {/* Footer */}
      <footer className="bg-white border-t border-gray-200 mt-16">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-12">
          <div className="grid grid-cols-1 md:grid-cols-4 gap-8 mb-8">
            <div>
              <h4 className="font-semibold text-gray-900 mb-4">About FinChat</h4>
              <p className="text-gray-600 text-sm leading-relaxed">
                AI-powered mutual fund advisor analyzing thousands of funds to help you make informed investment decisions.
              </p>
            </div>
            <div>
              <h4 className="font-semibold text-gray-900 mb-4">How It Works</h4>
              <ul className="text-gray-600 text-sm space-y-2">
                <li>✓ Describe your goals</li>
                <li>✓ AI analyzes all funds</li>
                <li>✓ Get top 10 picks</li>
                <li>✓ Make informed decisions</li>
              </ul>
            </div>
            <div>
              <h4 className="font-semibold text-gray-900 mb-4">Fund Data</h4>
              <p className="text-gray-600 text-sm leading-relaxed">
                All mutual fund data sourced from MFAPI - the official Indian mutual fund database, ensuring accuracy and real-time information.
              </p>
            </div>
            <div>
              <h4 className="font-semibold text-gray-900 mb-4">Technology</h4>
              <p className="text-gray-600 text-sm leading-relaxed">
                Powered by Groq Llama 4 Maverick - advanced AI model for intelligent fund analysis and personalized recommendations.
              </p>
            </div>
          </div>

          <div className="border-t border-gray-200 pt-8 text-center text-gray-600 text-sm">
            <p>© 2026 FinChat - AI-Powered Mutual Fund Advisory System. Educational Tool Only.</p>
            <p className="mt-2 text-xs">
              Disclaimer: This tool is for educational purposes. Not financial advice. Consult registered financial advisors.
            </p>
          </div>
        </div>
      </footer>
    </div>
  );
}
