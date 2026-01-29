'use client';

import React, { useState } from 'react';

export default function RecommendationsList({ recommendations }) {
  const [expandedId, setExpandedId] = useState(null);

  const getRiskColor = (level) => {
    switch (level?.toLowerCase()) {
      case 'low':
        return { bg: 'bg-green-50', border: 'border-green-200', text: 'text-green-800', badge: 'bg-green-100 text-green-800' };
      case 'medium':
        return { bg: 'bg-yellow-50', border: 'border-yellow-200', text: 'text-yellow-800', badge: 'bg-yellow-100 text-yellow-800' };
      case 'high':
        return { bg: 'bg-red-50', border: 'border-red-200', text: 'text-red-800', badge: 'bg-red-100 text-red-800' };
      default:
        return { bg: 'bg-gray-50', border: 'border-gray-200', text: 'text-gray-800', badge: 'bg-gray-100 text-gray-800' };
    }
  };

  const getCategoryIcon = (category) => {
    switch (category?.toLowerCase()) {
      case 'equity':
        return '📈';
      case 'debt':
        return '💰';
      case 'hybrid':
        return '⚖️';
      case 'liquid':
        return '💧';
      case 'gilt':
        return '🏛️';
      default:
        return '📊';
    }
  };

  return (
    <div className="space-y-4">
      {recommendations.map((rec, index) => {
        const riskColor = getRiskColor(rec.risk_level);
        const isExpanded = expandedId === rec.rank;

        return (
          <div
            key={rec.rank}
            className={`border-2 rounded-xl transition-all ${
              isExpanded
                ? `border-blue-400 ${riskColor.bg}`
                : `border-gray-200 hover:border-blue-300 bg-white`
            }`}
          >
            {/* Header */}
            <button
              onClick={() => setExpandedId(isExpanded ? null : rec.rank)}
              className="w-full text-left p-6 hover:bg-opacity-50 transition"
            >
              <div className="flex items-start justify-between mb-4">
                {/* Rank and Title */}
                <div className="flex-1">
                  <div className="flex items-center space-x-4 mb-2">
                    {/* Rank Badge */}
                    <div className="w-12 h-12 bg-gradient-to-br from-blue-600 to-indigo-600 rounded-full flex items-center justify-center text-white font-bold text-lg shadow-md">
                      {rec.rank}
                    </div>

                    {/* Fund Info */}
                    <div className="flex-1">
                      <h3 className="text-lg font-bold text-gray-900">{rec.fund_name}</h3>
                      <p className="text-sm text-gray-500">Code: {rec.fund_code}</p>
                    </div>
                  </div>
                </div>

                {/* Score Card */}
                <div className="text-right">
                  <div className="text-4xl font-bold bg-gradient-to-r from-blue-600 to-indigo-600 bg-clip-text text-transparent">
                    {rec.suitability_score?.toFixed(0) || 75}
                  </div>
                  <p className="text-xs text-gray-500 font-semibold">Suitability</p>
                </div>
              </div>

              {/* Quick Info Tags */}
              <div className="flex flex-wrap gap-2 items-center">
                {/* Category */}
                <span className="inline-flex items-center space-x-1 px-3 py-1 bg-blue-50 border border-blue-200 rounded-full text-sm text-blue-800 font-medium">
                  <span>{getCategoryIcon(rec.category)}</span>
                  <span>{rec.category}</span>
                </span>

                {/* Risk Level */}
                <span className={`inline-flex items-center space-x-1 px-3 py-1 border rounded-full text-sm font-medium ${riskColor.badge}`}>
                  <span>⚠️</span>
                  <span className="capitalize">{rec.risk_level} Risk</span>
                </span>

                {/* Expand Indicator */}
                <span className="ml-auto text-gray-400 text-xl transition transform" style={{
                  transform: isExpanded ? 'rotate(180deg)' : 'rotate(0deg)'
                }}>
                  ▼
                </span>
              </div>
            </button>

            {/* Expanded Content */}
            {isExpanded && (
              <div className={`border-t-2 ${riskColor.border} p-6 space-y-6`}>
                {/* Reason */}
                {rec.reason && (
                  <div>
                    <h4 className="font-semibold text-gray-900 mb-2 flex items-center space-x-2">
                      <span>💡</span>
                      <span>Why This Fund?</span>
                    </h4>
                    <p className="text-gray-700 leading-relaxed">{rec.reason}</p>
                  </div>
                )}

                {/* Explanation */}
                {rec.explanation && (
                  <div>
                    <h4 className="font-semibold text-gray-900 mb-2 flex items-center space-x-2">
                      <span>📖</span>
                      <span>About This Fund</span>
                    </h4>
                    <p className="text-gray-700 leading-relaxed">{rec.explanation}</p>
                  </div>
                )}

                {/* Key Highlights */}
                {rec.key_highlights && rec.key_highlights.length > 0 && (
                  <div>
                    <h4 className="font-semibold text-gray-900 mb-3 flex items-center space-x-2">
                      <span>✨</span>
                      <span>Key Highlights</span>
                    </h4>
                    <div className="grid grid-cols-1 md:grid-cols-2 gap-2">
                      {rec.key_highlights.map((highlight, idx) => (
                        <div key={idx} className="flex items-start space-x-2 p-3 bg-white rounded-lg border border-gray-100">
                          <span className="text-green-600 font-bold text-lg flex-shrink-0">✓</span>
                          <span className="text-gray-700 text-sm">{highlight}</span>
                        </div>
                      ))}
                    </div>
                  </div>
                )}

                {/* Metrics */}
                {rec.metrics && (
                  <div>
                    <h4 className="font-semibold text-gray-900 mb-3 flex items-center space-x-2">
                      <span>📊</span>
                      <span>Fund Metrics</span>
                    </h4>
                    <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
                      {rec.metrics.nav && (
                        <div className="p-3 bg-white rounded-lg border border-gray-100">
                          <p className="text-xs text-gray-500 font-semibold">NAV</p>
                          <p className="text-lg font-bold text-gray-900">₹{rec.metrics.nav?.toFixed(2) || 'N/A'}</p>
                        </div>
                      )}
                      {rec.metrics.one_year_return && (
                        <div className="p-3 bg-white rounded-lg border border-gray-100">
                          <p className="text-xs text-gray-500 font-semibold">1Y Return</p>
                          <p className={`text-lg font-bold ${rec.metrics.one_year_return >= 0 ? 'text-green-600' : 'text-red-600'}`}>
                            {rec.metrics.one_year_return?.toFixed(2) || 'N/A'}%
                          </p>
                        </div>
                      )}
                      {rec.metrics.three_year_return && (
                        <div className="p-3 bg-white rounded-lg border border-gray-100">
                          <p className="text-xs text-gray-500 font-semibold">3Y Return</p>
                          <p className={`text-lg font-bold ${rec.metrics.three_year_return >= 0 ? 'text-green-600' : 'text-red-600'}`}>
                            {rec.metrics.three_year_return?.toFixed(2) || 'N/A'}%
                          </p>
                        </div>
                      )}
                      {rec.metrics.five_year_return && (
                        <div className="p-3 bg-white rounded-lg border border-gray-100">
                          <p className="text-xs text-gray-500 font-semibold">5Y Return</p>
                          <p className={`text-lg font-bold ${rec.metrics.five_year_return >= 0 ? 'text-green-600' : 'text-red-600'}`}>
                            {rec.metrics.five_year_return?.toFixed(2) || 'N/A'}%
                          </p>
                        </div>
                      )}
                    </div>
                  </div>
                )}

                {/* Action Buttons */}
                <div className="flex gap-3 pt-4 border-t">
                  {rec.url && (
                    <a
                      href={rec.url}
                      target="_blank"
                      rel="noopener noreferrer"
                      className="flex-1 py-2 px-4 bg-blue-600 text-white rounded-lg font-semibold hover:bg-blue-700 transition text-center"
                    >
                      Learn More →
                    </a>
                  )}
                  <button
                    onClick={() => setExpandedId(null)}
                    className="flex-1 py-2 px-4 bg-gray-100 text-gray-900 rounded-lg font-semibold hover:bg-gray-200 transition"
                  >
                    Collapse
                  </button>
                </div>
              </div>
            )}
          </div>
        );
      })}
    </div>
  );
}
