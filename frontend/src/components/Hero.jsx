import { useNavigate } from 'react-router-dom'
import { motion } from 'framer-motion'
import { Sparkles, Target, TrendingUp, Users, ArrowRight, CheckCircle } from 'lucide-react'

export default function Hero() {
  const navigate = useNavigate()

  return (
    <div className="min-h-screen">
      {/* Navigation */}
      <nav className="bg-white/80 backdrop-blur-sm border-b border-gray-200 sticky top-0 z-50">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex justify-between items-center h-16">
            <div className="flex items-center space-x-2">
              <Sparkles className="w-8 h-8 text-primary" />
              <span className="text-2xl font-bold bg-gradient-to-r from-purple-600 to-blue-600 bg-clip-text text-transparent">
                CareerCompass AI
              </span>
            </div>
            <button
              onClick={() => navigate('/chat')}
              className="text-gray-600 hover:text-primary transition-colors"
            >
              Chat with AI →
            </button>
          </div>
        </div>
      </nav>

      {/* Hero Section */}
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-20">
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.6 }}
          className="text-center"
        >
          {/* Badge */}
          <div className="inline-flex items-center space-x-2 bg-primary/10 text-primary px-4 py-2 rounded-full text-sm font-medium mb-8">
            <Sparkles className="w-4 h-4" />
            <span>AI-Powered Career Counseling for India</span>
          </div>

          {/* Main Heading */}
          <h1 className="text-5xl sm:text-6xl font-bold text-gray-900 mb-6">
            Your AI Career Coach for
            <span className="block bg-gradient-to-r from-purple-600 via-blue-600 to-green-600 bg-clip-text text-transparent">
              Smart Career Decisions
            </span>
          </h1>

          <p className="text-xl text-gray-600 mb-12 max-w-3xl mx-auto">
            Personalized career guidance for Indian professionals with 1-5 years of experience.
            Get AI-powered roadmaps, salary insights, and expert advice tailored to the Indian job market.
          </p>

          {/* CTA Buttons */}
          <div className="flex flex-col sm:flex-row gap-4 justify-center mb-16">
            <motion.button
              whileHover={{ scale: 1.05 }}
              whileTap={{ scale: 0.95 }}
              onClick={() => navigate('/assessment')}
              className="bg-gradient-to-r from-purple-600 to-blue-600 text-white px-8 py-4 rounded-xl font-semibold text-lg shadow-lg hover:shadow-xl transition-shadow flex items-center justify-center space-x-2"
            >
              <span>Start Career Assessment</span>
              <ArrowRight className="w-5 h-5" />
            </motion.button>

            <motion.button
              whileHover={{ scale: 1.05 }}
              whileTap={{ scale: 0.95 }}
              onClick={() => navigate('/chat')}
              className="bg-white text-gray-800 px-8 py-4 rounded-xl font-semibold text-lg border-2 border-gray-200 hover:border-primary transition-colors"
            >
              Chat with AI Counselor
            </motion.button>
          </div>

          {/* Social Proof */}
          <div className="flex items-center justify-center space-x-6 text-sm text-gray-500">
            <div className="flex items-center space-x-1">
              <CheckCircle className="w-4 h-4 text-green-500" />
              <span>10 min assessment</span>
            </div>
            <div className="flex items-center space-x-1">
              <CheckCircle className="w-4 h-4 text-green-500" />
              <span>India-specific data</span>
            </div>
            <div className="flex items-center space-x-1">
              <CheckCircle className="w-4 h-4 text-green-500" />
              <span>Instant AI roadmap</span>
            </div>
          </div>
        </motion.div>

        {/* Features Grid */}
        <motion.div
          initial={{ opacity: 0, y: 40 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.6, delay: 0.2 }}
          className="grid md:grid-cols-3 gap-8 mt-24"
        >
          <FeatureCard
            icon={<Target className="w-8 h-8" />}
            title="Personalized Career Paths"
            description="Get 3 tailored career paths based on your experience, goals, and market realities. From IC tracks to management to pivots."
          />
          <FeatureCard
            icon={<TrendingUp className="w-8 h-8" />}
            title="Real Salary Data"
            description="India-specific salary benchmarks for 1-5 YOE across Bangalore, Mumbai, NCR, Pune, and Hyderabad. Know your worth."
          />
          <FeatureCard
            icon={<Users className="w-8 h-8" />}
            title="AI Career Counselor"
            description="Chat with AI trained on Indian job market. Get answers on switching, upskilling, MBA ROI, and more."
          />
        </motion.div>

        {/* How It Works */}
        <motion.div
          initial={{ opacity: 0, y: 40 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.6, delay: 0.4 }}
          className="mt-32"
        >
          <h2 className="text-4xl font-bold text-center mb-16 text-gray-900">
            How It Works
          </h2>
          <div className="grid md:grid-cols-4 gap-6">
            <Step
              number="1"
              title="Take Assessment"
              description="Answer 10 questions about your career, goals, and concerns"
            />
            <Step
              number="2"
              title="AI Analysis"
              description="Our AI analyzes your profile and market data"
            />
            <Step
              number="3"
              title="Get Roadmap"
              description="Receive personalized career paths with salary projections"
            />
            <Step
              number="4"
              title="Chat & Refine"
              description="Ask follow-up questions to the AI counselor"
            />
          </div>
        </motion.div>

        {/* CTA Footer */}
        <motion.div
          initial={{ opacity: 0 }}
          animate={{ opacity: 1 }}
          transition={{ duration: 0.6, delay: 0.6 }}
          className="mt-32 text-center bg-gradient-to-r from-purple-600 to-blue-600 rounded-3xl p-12 text-white"
        >
          <h2 className="text-3xl font-bold mb-4">
            Ready to Take Control of Your Career?
          </h2>
          <p className="text-lg mb-8 opacity-90">
            Join thousands of Indian professionals making smarter career decisions
          </p>
          <button
            onClick={() => navigate('/assessment')}
            className="bg-white text-primary px-8 py-4 rounded-xl font-semibold text-lg hover:shadow-2xl transition-shadow"
          >
            Start Your Free Assessment →
          </button>
        </motion.div>
      </div>
    </div>
  )
}

function FeatureCard({ icon, title, description }) {
  return (
    <motion.div
      whileHover={{ y: -5 }}
      className="bg-white p-8 rounded-2xl shadow-lg border border-gray-100"
    >
      <div className="text-primary mb-4">{icon}</div>
      <h3 className="text-xl font-bold mb-3 text-gray-900">{title}</h3>
      <p className="text-gray-600">{description}</p>
    </motion.div>
  )
}

function Step({ number, title, description }) {
  return (
    <div className="text-center">
      <div className="w-12 h-12 bg-gradient-to-r from-purple-600 to-blue-600 text-white rounded-full flex items-center justify-center text-xl font-bold mx-auto mb-4">
        {number}
      </div>
      <h3 className="font-semibold text-lg mb-2 text-gray-900">{title}</h3>
      <p className="text-gray-600 text-sm">{description}</p>
    </div>
  )
}
