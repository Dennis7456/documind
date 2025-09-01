import { useState } from 'react'
import { motion } from 'framer-motion'
import { Button } from '@/components/ui/button'
import { Input } from '@/components/ui/input'
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card'
import { Badge } from '@/components/ui/badge'
import { MessageSquare, Send, Brain, Sparkles } from 'lucide-react'
import { useDocument } from '@/contexts/DocumentContext'

export const QueryInterface = () => {
  const [question, setQuestion] = useState('')
  const [conversations, setConversations] = useState([])
  const [loading, setLoading] = useState(false)
  const { queryDocuments } = useDocument()

  const handleSubmit = async (e) => {
    e.preventDefault()
    if (!question.trim()) return

    setLoading(true)
    const userMessage = { type: 'user', content: question, timestamp: new Date() }
    setConversations(prev => [...prev, userMessage])
    
    const currentQuestion = question
    setQuestion('')

    const result = await queryDocuments(currentQuestion)
    
    const aiMessage = {
      type: 'ai',
      content: result.success ? result.data.answer : 'Sorry, I couldn\'t process your question. Please try again.',
      timestamp: new Date(),
      cypher: result.data?.cypher_query,
      chunks: result.data?.relevant_chunks
    }
    
    setConversations(prev => [...prev, aiMessage])
    setLoading(false)
  }

  const suggestedQuestions = [
    "What are the main topics covered in my documents?",
    "Who are the key people mentioned?",
    "What skills are most frequently mentioned?",
    "Summarize the key findings from the uploaded documents"
  ]

  return (
    <Card className="w-full max-w-4xl mx-auto h-[600px] flex flex-col">
      <CardHeader>
        <CardTitle className="flex items-center gap-2">
          <Brain className="h-5 w-5 text-purple-600" />
          AI Document Assistant
        </CardTitle>
        <CardDescription>
          Ask questions about your uploaded documents in natural language
        </CardDescription>
      </CardHeader>
      
      <CardContent className="flex-1 flex flex-col">
        {/* Conversation Area */}
        <div className="flex-1 overflow-y-auto space-y-4 mb-4 p-4 bg-gray-50 rounded-lg">
          {conversations.length === 0 ? (
            <div className="text-center py-8">
              <MessageSquare className="h-12 w-12 text-gray-400 mx-auto mb-4" />
              <p className="text-gray-500 mb-4">Start a conversation with your documents</p>
              <div className="space-y-2">
                <p className="text-sm font-medium text-gray-700">Try asking:</p>
                {suggestedQuestions.map((q, index) => (
                  <button
                    key={index}
                    onClick={() => setQuestion(q)}
                    className="block w-full text-left p-2 text-sm text-blue-600 hover:bg-blue-50 rounded border border-blue-200 hover:border-blue-300 transition-colors"
                  >
                    {q}
                  </button>
                ))}
              </div>
            </div>
          ) : (
            conversations.map((message, index) => (
              <motion.div
                key={index}
                initial={{ opacity: 0, y: 10 }}
                animate={{ opacity: 1, y: 0 }}
                className={`flex ${message.type === 'user' ? 'justify-end' : 'justify-start'}`}
              >
                <div
                  className={`max-w-[80%] p-3 rounded-lg ${
                    message.type === 'user'
                      ? 'bg-blue-600 text-white'
                      : 'bg-white border shadow-sm'
                  }`}
                >
                  {message.type === 'ai' && (
                    <div className="flex items-center gap-2 mb-2">
                      <Sparkles className="h-4 w-4 text-purple-600" />
                      <span className="text-sm font-medium text-purple-600">AI Assistant</span>
                    </div>
                  )}
                  <p className="text-sm whitespace-pre-wrap">{message.content}</p>
                  
                  {message.cypher && (
                    <div className="mt-2 p-2 bg-gray-100 rounded text-xs">
                      <p className="font-medium text-gray-700 mb-1">Generated Query:</p>
                      <code className="text-gray-600">{message.cypher}</code>
                    </div>
                  )}
                  
                  {message.chunks && message.chunks.length > 0 && (
                    <div className="mt-2">
                      <p className="text-xs text-gray-500 mb-1">Sources:</p>
                      <div className="flex flex-wrap gap-1">
                        {message.chunks.map((chunk, i) => (
                          <Badge key={i} variant="secondary" className="text-xs">
                            Chunk {i + 1}
                          </Badge>
                        ))}
                      </div>
                    </div>
                  )}
                  
                  <p className="text-xs opacity-70 mt-2">
                    {message.timestamp.toLocaleTimeString()}
                  </p>
                </div>
              </motion.div>
            ))
          )}
          
          {loading && (
            <motion.div
              initial={{ opacity: 0, y: 10 }}
              animate={{ opacity: 1, y: 0 }}
              className="flex justify-start"
            >
              <div className="bg-white border shadow-sm p-3 rounded-lg">
                <div className="flex items-center gap-2">
                  <div className="w-2 h-2 bg-purple-600 rounded-full animate-bounce" />
                  <div className="w-2 h-2 bg-purple-600 rounded-full animate-bounce" style={{ animationDelay: '0.1s' }} />
                  <div className="w-2 h-2 bg-purple-600 rounded-full animate-bounce" style={{ animationDelay: '0.2s' }} />
                  <span className="text-sm text-gray-500 ml-2">AI is thinking...</span>
                </div>
              </div>
            </motion.div>
          )}
        </div>

        {/* Input Area */}
        <form onSubmit={handleSubmit} className="flex gap-2">
          <Input
            value={question}
            onChange={(e) => setQuestion(e.target.value)}
            placeholder="Ask a question about your documents..."
            className="flex-1"
            disabled={loading}
          />
          <Button
            type="submit"
            disabled={loading || !question.trim()}
            className="bg-gradient-to-r from-blue-600 to-purple-600 hover:from-blue-700 hover:to-purple-700"
          >
            <Send className="h-4 w-4" />
          </Button>
        </form>
      </CardContent>
    </Card>
  )
}

