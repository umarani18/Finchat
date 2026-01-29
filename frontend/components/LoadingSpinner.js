'use client';

export default function LoadingSpinner() {
  return (
    <div className="flex flex-col items-center justify-center py-20">
      {/* Animated spinner */}
      <div className="relative w-20 h-20 mb-8">
        {/* Outer circle */}
        <div className="absolute inset-0 rounded-full border-4 border-blue-100"></div>
        {/* Rotating circle */}
        <div className="absolute inset-0 rounded-full border-4 border-transparent border-t-blue-600 border-r-blue-400 animate-spin"></div>
        {/* Center icon */}
        <div className="absolute inset-0 flex items-center justify-center text-3xl animate-pulse">
          📊
        </div>
      </div>

      {/* Loading text */}
      <p className="text-xl font-bold text-gray-900 mb-2">Analyzing Funds</p>
      <p className="text-gray-600 text-center mb-6 max-w-xs">
        Searching through 2000+ mutual funds to find your best options...
      </p>

      {/* Progress indicators */}
      <div className="flex flex-col items-start space-y-3 text-sm">
        <div className="flex items-center space-x-2">
          <div className="w-2 h-2 bg-blue-600 rounded-full animate-pulse"></div>
          <span className="text-gray-600">Fetching fund database</span>
        </div>
        <div className="flex items-center space-x-2">
          <div className="w-2 h-2 bg-blue-600 rounded-full animate-pulse" style={{ animationDelay: '0.2s' }}></div>
          <span className="text-gray-600">Processing with AI model</span>
        </div>
        <div className="flex items-center space-x-2">
          <div className="w-2 h-2 bg-blue-600 rounded-full animate-pulse" style={{ animationDelay: '0.4s' }}></div>
          <span className="text-gray-600">Generating recommendations</span>
        </div>
      </div>

      {/* Estimated time */}
      <p className="text-xs text-gray-500 mt-8">Estimated time: 30-45 seconds</p>
    </div>
  );
}
