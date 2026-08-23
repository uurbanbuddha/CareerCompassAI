import { useState, useEffect } from 'react'
import { useParams, useNavigate } from 'react-router-dom'
import { motion } from 'framer-motion'
import { ArrowLeft, Download, MessageCircle, TrendingUp, Target, Lightbulb, AlertCircle, BookOpen } from 'lucide-react'
import { getRoadmap } from '../api'

export default function Roadmap() {
  const { roadmapId } = useParams()
  const navigate = useNavigate()
  const [roadmap, setRoadmap] = useState(null)
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState('')

  useEffect(() => {
    loadRoadmap()
  }, [roadmapId])

  const loadRoadmap = async () => {
    try {
      const data = await getRoadmap(roadmapId)
      setRoadmap(data)
    } catch (err) {
      setError('Failed to load roadmap')
    } finally {
      setLoading(false)
    }
  }

  if (loading) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <div className="text-center">
          <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-primary mx-auto mb-4"></div>
          <p className="text-gray-600">Loading your personalized roadmap...</p>
        </div>
      </div>
    )
  }

  if (error || !roadmap) {
    return (
      <div className="min-h-screen flex items-center justify-center px-4">
        <div className="text-center">
          <p className="text-red-600 mb-4">{error || 'Roadmap not found'}</p>
          <button
            onClick={() => navigate('/')}
            className="text-primary hover:underline"
          >
            Go back home
          </button>
        </div>
      </div>
    )
  }

  return (
    <div className="min-h-screen py-8 px-4">
      <div className="max-w-5xl mx-auto">
        {/* Header */}
        <div className="mb-8">
          <button
            onClick={() => navigate('/')}
            className="flex items-center space-x-2 text-gray-600 hover:text-primary transition-colors mb-4"
          >
            <ArrowLeft className="w-5 h-5" />
            <span>Back to Home</span>
          </button>

          <div className="flex flex-col md:flex-row md:items-center md:justify-between">
            <div>
              <h1 className="text-4xl font-bold text-gray-900 mb-2">Your Career Roadmap</h1>
              <p className="text-gray-600">AI-generated personalized guidance</p>
            </div>
            <div className="mt-4 md:mt-0 flex space-x-3">
              <button
                onClick={() => navigate('/chat')}
                className="flex items-center space-x-2 px-4 py-2 bg-white border-2 border-primary text-primary rounded-lg hover:bg-primary/5 transition-colors"
              >
                <MessageCircle className="w-4 h-4" />
                <span>Chat with AI</span>
              </button>
              <button className="flex items-center space-x-2 px-4 py-2 bg-primary text-white rounded-lg hover:shadow-lg transition-shadow">
                <Download className="w-4 h-4" />
                <span>Download PDF</span>
              </button>
            </div>
          </div>
        </div>

        {/* Current Analysis */}
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          className="bg-gradient-to-r from-purple-600 to-blue-600 text-white rounded-2xl p-8 mb-8"
        >
          <h2 className="text-2xl font-bold mb-4">Where You Are Now</h2>
          <p className="text-lg leading-relaxed opacity-95">{roadmap.current_analysis}</p>
        </motion.div>

        {/* Career Paths */}
        <div className="mb-12">
          <div className="flex items-center space-x-2 mb-6">
            <TrendingUp className="w-6 h-6 text-primary" />
            <h2 className="text-3xl font-bold text-gray-900">3 Career Paths for You</h2>
          </div>
          <div className="space-y-6">
            {roadmap.career_paths.map((path, idx) => (
              <PathCard key={idx} path={path} index={idx} />
            ))}
          </div>
        </div>

        {/* Skills to Develop */}
        <div className="mb-12">
          <div className="flex items-center space-x-2 mb-6">
            <Target className="w-6 h-6 text-primary" />
            <h2 className="text-3xl font-bold text-gray-900">Skills to Develop</h2>
          </div>
          <div className="grid md:grid-cols-2 gap-4">
            {roadmap.recommended_skills.map((skill, idx) => (
              <SkillCard key={idx} skill={skill} />
            ))}
          </div>
        </div>

        {/* Next Steps */}
        <div className="grid md:grid-cols-2 gap-6 mb-12">
          <div>
            <div className="flex items-center space-x-2 mb-4">
              <Lightbulb className="w-6 h-6 text-primary" />
              <h2 className="text-2xl font-bold text-gray-900">Next Steps (30 Days)</h2>
            </div>
            <div className="bg-white rounded-xl p-6 shadow-lg">
              <ul className="space-y-3">
                {roadmap.next_steps.map((step, idx) => (
                  <li key={idx} className="flex items-start space-x-3">
                    <span className="flex-shrink-0 w-6 h-6 bg-primary text-white rounded-full flex items-center justify-center text-sm font-bold">
                      {idx + 1}
                    </span>
                    <span className="text-gray-700">{step}</span>
                  </li>
                ))}
              </ul>
            </div>
          </div>

          <div>
            <div className="flex items-center space-x-2 mb-4">
              <Target className="w-6 h-6 text-primary" />
              <h2 className="text-2xl font-bold text-gray-900">6-Month Goals</h2>
            </div>
            <div className="bg-white rounded-xl p-6 shadow-lg">
              <ul className="space-y-3">
                {roadmap.six_month_goals.map((goal, idx) => (
                  <li key={idx} className="flex items-start space-x-3">
                    <span className="text-primary text-xl">🎯</span>
                    <span className="text-gray-700">{goal}</span>
                  </li>
                ))}
              </ul>
            </div>
          </div>
        </div>

        {/* Challenges */}
        <div className="mb-12">
          <div className="flex items-center space-x-2 mb-4">
            <AlertCircle className="w-6 h-6 text-orange-500" />
            <h2 className="text-2xl font-bold text-gray-900">Potential Challenges</h2>
          </div>
          <div className="bg-orange-50 border-2 border-orange-200 rounded-xl p-6">
            <ul className="space-y-2">
              {roadmap.challenges.map((challenge, idx) => (
                <li key={idx} className="flex items-start space-x-2 text-orange-900">
                  <span>⚠️</span>
                  <span>{challenge}</span>
                </li>
              ))}
            </ul>
          </div>
        </div>

        {/* Resources */}
        <div className="mb-12">
          <div className="flex items-center space-x-2 mb-4">
            <BookOpen className="w-6 h-6 text-primary" />
            <h2 className="text-2xl font-bold text-gray-900">Recommended Resources</h2>
          </div>
          <div className="grid md:grid-cols-3 gap-4">
            {roadmap.resources.map((resource, idx) => (
              <div key={idx} className="bg-white rounded-xl p-4 shadow-lg border border-gray-100">
                <div className="text-primary font-semibold mb-1">{resource.type}</div>
                <div className="font-bold text-gray-900 mb-2">{resource.name}</div>
                <div className="text-sm text-gray-600 mb-2">{resource.why}</div>
                {resource.link && (
                  <a
                    href={resource.link.startsWith('http') ? resource.link : `https://${resource.link}`}
                    target="_blank"
                    rel="noopener noreferrer"
                    className="text-sm text-primary hover:underline"
                  >
                    Learn more →
                  </a>
                )}
              </div>
            ))}
          </div>
        </div>

        {/* CTA */}
        <div className="bg-gradient-to-r from-purple-600 to-blue-600 rounded-2xl p-8 text-center text-white">
          <h2 className="text-2xl font-bold mb-4">Have Questions?</h2>
          <p className="mb-6 opacity-90">Chat with our AI counselor for personalized advice</p>
          <button
            onClick={() => navigate('/chat')}
            className="bg-white text-primary px-6 py-3 rounded-lg font-semibold hover:shadow-xl transition-shadow"
          >
            Start Chatting →
          </button>
        </div>
      </div>
    </div>
  )
}

function PathCard({ path, index }) {
  return (
    <motion.div
      initial={{ opacity: 0, x: -20 }}
      animate={{ opacity: 1, x: 0 }}
      transition={{ delay: index * 0.1 }}
      className="bg-white rounded-2xl p-6 shadow-lg border border-gray-100"
    >
      <div className="flex items-start justify-between mb-4">
        <h3 className="text-xl font-bold text-gray-900">{path.title}</h3>
        <span className="px-3 py-1 bg-primary/10 text-primary rounded-full text-sm font-semibold">
          Path {index + 1}
        </span>
      </div>
      <p className="text-gray-700 mb-4">{path.description}</p>
      <div className="grid md:grid-cols-2 gap-4 mb-4">
        <div>
          <div className="text-sm text-gray-500 mb-1">Timeline</div>
          <div className="font-semibold text-gray-900">{path.timeline}</div>
        </div>
        <div>
          <div className="text-sm text-gray-500 mb-1">Salary Trajectory</div>
          <div className="font-semibold text-gray-900">{path.salary_trajectory}</div>
        </div>
      </div>
      <div className="grid md:grid-cols-2 gap-4">
        <div>
          <div className="text-sm font-semibold text-green-600 mb-2">✓ Pros</div>
          <ul className="space-y-1 text-sm text-gray-700">
            {path.pros.map((pro, idx) => (
              <li key={idx}>• {pro}</li>
            ))}
          </ul>
        </div>
        <div>
          <div className="text-sm font-semibold text-red-600 mb-2">✗ Cons</div>
          <ul className="space-y-1 text-sm text-gray-700">
            {path.cons.map((con, idx) => (
              <li key={idx}>• {con}</li>
            ))}
          </ul>
        </div>
      </div>
    </motion.div>
  )
}

function SkillCard({ skill }) {
  const priorityColors = {
    High: 'bg-red-100 text-red-700',
    Medium: 'bg-yellow-100 text-yellow-700',
    Low: 'bg-green-100 text-green-700'
  }

  return (
    <div className="bg-white rounded-xl p-4 shadow-lg border border-gray-100">
      <div className="flex items-start justify-between mb-2">
        <h4 className="font-bold text-gray-900">{skill.skill}</h4>
        <span className={`px-2 py-1 rounded text-xs font-semibold ${priorityColors[skill.priority]}`}>
          {skill.priority}
        </span>
      </div>
      <p className="text-sm text-gray-600 mb-2">{skill.why}</p>
      <p className="text-sm text-primary font-medium">{skill.how}</p>
    </div>
  )
}
