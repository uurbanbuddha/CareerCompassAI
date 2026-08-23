import { useState } from 'react'
import { useNavigate } from 'react-router-dom'
import { motion } from 'framer-motion'
import { ArrowLeft, ArrowRight, Loader2 } from 'lucide-react'
import { submitAssessment } from '../api'

const QUESTIONS = [
  {
    id: 'current_role',
    question: 'What is your current role?',
    type: 'select',
    options: [
      'Software Engineer',
      'Product Manager',
      'Data Analyst',
      'Business Analyst',
      'Marketing Manager',
      'Consultant',
      'Designer',
      'Other'
    ]
  },
  {
    id: 'years_of_experience',
    question: 'How many years of work experience do you have?',
    type: 'select',
    options: ['0-1 years', '1-2 years', '2-3 years', '3-4 years', '4-5 years', '5+ years']
  },
  {
    id: 'location',
    question: 'Which city are you based in?',
    type: 'select',
    options: ['Bangalore', 'Mumbai', 'NCR (Delhi/Gurgaon/Noida)', 'Pune', 'Hyderabad', 'Chennai', 'Other']
  },
  {
    id: 'current_ctc',
    question: 'What is your current annual CTC? (Optional)',
    type: 'select',
    optional: true,
    options: ['0-5 LPA', '5-10 LPA', '10-15 LPA', '15-20 LPA', '20-30 LPA', '30+ LPA', 'Prefer not to say']
  },
  {
    id: 'career_goals',
    question: 'What are your primary career goals? (Select all that apply)',
    type: 'multiselect',
    options: [
      'Higher salary',
      'Learn new skills',
      'Work-life balance',
      'Switch industries',
      'Leadership role',
      'Start my own thing'
    ]
  },
  {
    id: 'biggest_concern',
    question: "What's your biggest career concern right now?",
    type: 'textarea',
    placeholder: 'e.g., Not sure if I should switch companies or stay for learning...'
  },
  {
    id: 'satisfaction_level',
    question: 'How satisfied are you with your current role? (1-10)',
    type: 'slider',
    min: 1,
    max: 10
  },
  {
    id: 'considering_mba',
    question: 'Are you considering an MBA or specialized certification?',
    type: 'radio',
    options: [
      'Yes, actively planning',
      'Maybe, exploring options',
      'No, prefer on-the-job learning',
      'Already completed'
    ]
  },
  {
    id: 'skills_to_develop',
    question: 'What skills do you want to develop? (Select up to 3)',
    type: 'multiselect',
    maxSelect: 3,
    options: [
      'Technical skills',
      'Leadership',
      'Communication',
      'Data analysis',
      'Product management',
      'Sales & negotiation',
      'Design thinking'
    ]
  },
  {
    id: 'expert_question',
    question: 'If you could ask a career expert one question, what would it be?',
    type: 'textarea',
    optional: true,
    placeholder: 'e.g., Should I aim for FAANG or join a startup?'
  }
]

export default function Assessment() {
  const navigate = useNavigate()
  const [currentStep, setCurrentStep] = useState(0)
  const [answers, setAnswers] = useState({})
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')

  const currentQuestion = QUESTIONS[currentStep]
  const progress = ((currentStep + 1) / QUESTIONS.length) * 100

  const handleAnswer = (value) => {
    if (currentQuestion.type === 'multiselect') {
      const current = answers[currentQuestion.id] || []
      const maxSelect = currentQuestion.maxSelect || 999

      if (current.includes(value)) {
        setAnswers({
          ...answers,
          [currentQuestion.id]: current.filter(v => v !== value)
        })
      } else if (current.length < maxSelect) {
        setAnswers({
          ...answers,
          [currentQuestion.id]: [...current, value]
        })
      }
    } else {
      setAnswers({
        ...answers,
        [currentQuestion.id]: value
      })
    }
  }

  const canProceed = () => {
    if (currentQuestion.optional) return true
    const answer = answers[currentQuestion.id]
    if (!answer) return false
    if (Array.isArray(answer)) return answer.length > 0
    return true
  }

  const handleNext = () => {
    if (currentStep < QUESTIONS.length - 1) {
      setCurrentStep(currentStep + 1)
    } else {
      handleSubmit()
    }
  }

  const handleBack = () => {
    if (currentStep > 0) {
      setCurrentStep(currentStep - 1)
    } else {
      navigate('/')
    }
  }

  const handleSubmit = async () => {
    setLoading(true)
    setError('')

    try {
      const payload = {
        current_role: answers.current_role,
        years_of_experience: answers.years_of_experience,
        location: answers.location,
        current_ctc: answers.current_ctc || null,
        career_goals: answers.career_goals || [],
        biggest_concern: answers.biggest_concern,
        satisfaction_level: answers.satisfaction_level,
        considering_mba: answers.considering_mba,
        skills_to_develop: answers.skills_to_develop || [],
        expert_question: answers.expert_question || null
      }

      const roadmap = await submitAssessment(payload)
      navigate(`/roadmap/${roadmap.id}`)
    } catch (err) {
      setError(err.response?.data?.detail || 'Failed to generate roadmap. Please try again.')
      setLoading(false)
    }
  }

  return (
    <div className="min-h-screen py-8 px-4">
      <div className="max-w-3xl mx-auto">
        {/* Header */}
        <div className="mb-8">
          <button
            onClick={handleBack}
            className="flex items-center space-x-2 text-gray-600 hover:text-primary transition-colors mb-4"
          >
            <ArrowLeft className="w-5 h-5" />
            <span>Back</span>
          </button>

          <h1 className="text-3xl font-bold text-gray-900 mb-2">Career Assessment</h1>
          <p className="text-gray-600">
            Question {currentStep + 1} of {QUESTIONS.length}
          </p>

          {/* Progress Bar */}
          <div className="mt-4 h-2 bg-gray-200 rounded-full overflow-hidden">
            <motion.div
              className="h-full bg-gradient-to-r from-purple-600 to-blue-600"
              initial={{ width: 0 }}
              animate={{ width: `${progress}%` }}
              transition={{ duration: 0.3 }}
            />
          </div>
        </div>

        {/* Question Card */}
        <motion.div
          key={currentStep}
          initial={{ opacity: 0, x: 20 }}
          animate={{ opacity: 1, x: 0 }}
          exit={{ opacity: 0, x: -20 }}
          className="bg-white rounded-2xl shadow-lg p-8 mb-8"
        >
          <h2 className="text-2xl font-semibold text-gray-900 mb-6">
            {currentQuestion.question}
            {currentQuestion.optional && (
              <span className="text-sm text-gray-500 font-normal ml-2">(Optional)</span>
            )}
          </h2>

          {/* Answer Input */}
          {currentQuestion.type === 'select' && (
            <div className="space-y-3">
              {currentQuestion.options.map((option) => (
                <button
                  key={option}
                  onClick={() => handleAnswer(option)}
                  className={`w-full text-left px-6 py-4 rounded-xl border-2 transition-all ${
                    answers[currentQuestion.id] === option
                      ? 'border-primary bg-primary/5 font-semibold'
                      : 'border-gray-200 hover:border-primary/50'
                  }`}
                >
                  {option}
                </button>
              ))}
            </div>
          )}

          {currentQuestion.type === 'radio' && (
            <div className="space-y-3">
              {currentQuestion.options.map((option) => (
                <button
                  key={option}
                  onClick={() => handleAnswer(option)}
                  className={`w-full text-left px-6 py-4 rounded-xl border-2 transition-all ${
                    answers[currentQuestion.id] === option
                      ? 'border-primary bg-primary/5 font-semibold'
                      : 'border-gray-200 hover:border-primary/50'
                  }`}
                >
                  {option}
                </button>
              ))}
            </div>
          )}

          {currentQuestion.type === 'multiselect' && (
            <div className="space-y-3">
              {currentQuestion.options.map((option) => {
                const isSelected = (answers[currentQuestion.id] || []).includes(option)
                return (
                  <button
                    key={option}
                    onClick={() => handleAnswer(option)}
                    className={`w-full text-left px-6 py-4 rounded-xl border-2 transition-all ${
                      isSelected
                        ? 'border-primary bg-primary/5 font-semibold'
                        : 'border-gray-200 hover:border-primary/50'
                    }`}
                  >
                    <div className="flex items-center justify-between">
                      <span>{option}</span>
                      {isSelected && <span className="text-primary">✓</span>}
                    </div>
                  </button>
                )
              })}
              {currentQuestion.maxSelect && (
                <p className="text-sm text-gray-500 mt-2">
                  Selected: {(answers[currentQuestion.id] || []).length} / {currentQuestion.maxSelect}
                </p>
              )}
            </div>
          )}

          {currentQuestion.type === 'textarea' && (
            <textarea
              value={answers[currentQuestion.id] || ''}
              onChange={(e) => handleAnswer(e.target.value)}
              placeholder={currentQuestion.placeholder}
              rows={5}
              className="w-full px-4 py-3 border-2 border-gray-200 rounded-xl focus:border-primary focus:outline-none resize-none"
            />
          )}

          {currentQuestion.type === 'slider' && (
            <div>
              <input
                type="range"
                min={currentQuestion.min}
                max={currentQuestion.max}
                value={answers[currentQuestion.id] || currentQuestion.min}
                onChange={(e) => handleAnswer(parseInt(e.target.value))}
                className="w-full h-2 bg-gray-200 rounded-lg appearance-none cursor-pointer accent-primary"
              />
              <div className="flex justify-between mt-2 text-sm text-gray-500">
                <span>{currentQuestion.min}</span>
                <span className="text-2xl font-bold text-primary">
                  {answers[currentQuestion.id] || currentQuestion.min}
                </span>
                <span>{currentQuestion.max}</span>
              </div>
            </div>
          )}
        </motion.div>

        {/* Error Message */}
        {error && (
          <div className="bg-red-50 border-2 border-red-200 rounded-xl p-4 mb-8">
            <p className="text-red-800">{error}</p>
          </div>
        )}

        {/* Navigation Buttons */}
        <div className="flex justify-between">
          <button
            onClick={handleBack}
            className="px-6 py-3 text-gray-600 hover:text-gray-900 transition-colors"
          >
            ← Back
          </button>

          <button
            onClick={handleNext}
            disabled={!canProceed() || loading}
            className="bg-gradient-to-r from-purple-600 to-blue-600 text-white px-8 py-3 rounded-xl font-semibold disabled:opacity-50 disabled:cursor-not-allowed hover:shadow-lg transition-shadow flex items-center space-x-2"
          >
            {loading ? (
              <>
                <Loader2 className="w-5 h-5 animate-spin" />
                <span>Generating Roadmap...</span>
              </>
            ) : (
              <>
                <span>{currentStep === QUESTIONS.length - 1 ? 'Get My Roadmap' : 'Next'}</span>
                <ArrowRight className="w-5 h-5" />
              </>
            )}
          </button>
        </div>
      </div>
    </div>
  )
}
