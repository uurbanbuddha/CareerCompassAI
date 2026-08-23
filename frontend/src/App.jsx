import { BrowserRouter as Router, Routes, Route } from 'react-router-dom'
import Hero from './components/Hero'
import Assessment from './components/Assessment'
import Roadmap from './components/Roadmap'
import Chat from './components/Chat'

function App() {
  return (
    <Router>
      <div className="min-h-screen bg-gradient-to-br from-purple-50 via-blue-50 to-green-50">
        <Routes>
          <Route path="/" element={<Hero />} />
          <Route path="/assessment" element={<Assessment />} />
          <Route path="/roadmap/:roadmapId" element={<Roadmap />} />
          <Route path="/chat" element={<Chat />} />
          <Route path="/chat/:sessionId" element={<Chat />} />
        </Routes>
      </div>
    </Router>
  )
}

export default App
