import { useState, useEffect } from 'react'
import { motion } from 'framer-motion'
import { Button } from '@/components/ui/button'
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card'
import { Badge } from '@/components/ui/badge'
import { Check, Zap, Crown, Rocket } from 'lucide-react'

export const SubscriptionPlans = ({ onSelectPlan }) => {
  const [plans, setPlans] = useState([])
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    fetchPlans()
  }, [])

  const fetchPlans = async () => {
    try {
      const response = await fetch('/api/payment/plans')
      if (response.ok) {
        const data = await response.json()
        setPlans(data.plans)
      }
    } catch (error) {
      console.error('Error fetching plans:', error)
    } finally {
      setLoading(false)
    }
  }

  const planIcons = {
    'Basic': <Zap className="h-6 w-6" />,
    'Pro': <Crown className="h-6 w-6" />,
    'Enterprise': <Rocket className="h-6 w-6" />
  }

  const planColors = {
    'Basic': 'from-blue-500 to-blue-600',
    'Pro': 'from-purple-500 to-purple-600',
    'Enterprise': 'from-orange-500 to-orange-600'
  }

  if (loading) {
    return (
      <div className="flex justify-center items-center py-12">
        <div className="w-8 h-8 border-4 border-blue-600 border-t-transparent rounded-full animate-spin" />
      </div>
    )
  }

  return (
    <div className="py-12">
      <div className="text-center mb-12">
        <h2 className="text-4xl font-bold mb-4">Choose Your Plan</h2>
        <p className="text-xl text-gray-600 max-w-2xl mx-auto">
          Select the perfect plan for your document processing needs
        </p>
      </div>

      <div className="grid md:grid-cols-3 gap-8 max-w-6xl mx-auto">
        {plans.map((plan, index) => (
          <motion.div
            key={plan.id}
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.5, delay: index * 0.1 }}
            className={`relative ${plan.name === 'Pro' ? 'scale-105' : ''}`}
          >
            {plan.name === 'Pro' && (
              <Badge className="absolute -top-3 left-1/2 transform -translate-x-1/2 bg-gradient-to-r from-purple-500 to-purple-600 text-white">
                Most Popular
              </Badge>
            )}
            
            <Card className={`h-full ${plan.name === 'Pro' ? 'border-purple-200 shadow-lg' : ''}`}>
              <CardHeader className="text-center">
                <div className={`mx-auto w-12 h-12 rounded-full bg-gradient-to-r ${planColors[plan.name] || 'from-gray-500 to-gray-600'} flex items-center justify-center text-white mb-4`}>
                  {planIcons[plan.name] || <Zap className="h-6 w-6" />}
                </div>
                <CardTitle className="text-2xl">{plan.name}</CardTitle>
                <CardDescription className="text-base">
                  {plan.description}
                </CardDescription>
                <div className="mt-4">
                  <span className="text-4xl font-bold">${plan.price}</span>
                  <span className="text-gray-500">/{plan.billing_interval}</span>
                </div>
              </CardHeader>
              
              <CardContent className="space-y-4">
                <div className="space-y-3">
                  <div className="flex items-center gap-3">
                    <Check className="h-5 w-5 text-green-600" />
                    <span>{plan.max_documents} documents</span>
                  </div>
                  <div className="flex items-center gap-3">
                    <Check className="h-5 w-5 text-green-600" />
                    <span>{plan.max_queries_per_month} queries per month</span>
                  </div>
                  <div className="flex items-center gap-3">
                    <Check className="h-5 w-5 text-green-600" />
                    <span>Up to {plan.max_file_size_mb}MB file size</span>
                  </div>
                  <div className="flex items-center gap-3">
                    <Check className="h-5 w-5 text-green-600" />
                    <span>AI-powered Q&A</span>
                  </div>
                  <div className="flex items-center gap-3">
                    <Check className="h-5 w-5 text-green-600" />
                    <span>Knowledge graph creation</span>
                  </div>
                  {plan.name !== 'Basic' && (
                    <div className="flex items-center gap-3">
                      <Check className="h-5 w-5 text-green-600" />
                      <span>Priority support</span>
                    </div>
                  )}
                  {plan.name === 'Enterprise' && (
                    <>
                      <div className="flex items-center gap-3">
                        <Check className="h-5 w-5 text-green-600" />
                        <span>Custom integrations</span>
                      </div>
                      <div className="flex items-center gap-3">
                        <Check className="h-5 w-5 text-green-600" />
                        <span>Dedicated account manager</span>
                      </div>
                    </>
                  )}
                </div>
                
                <Button
                  onClick={() => onSelectPlan(plan)}
                  className={`w-full mt-6 ${
                    plan.name === 'Pro'
                      ? 'bg-gradient-to-r from-purple-500 to-purple-600 hover:from-purple-600 hover:to-purple-700'
                      : 'bg-gradient-to-r from-blue-500 to-blue-600 hover:from-blue-600 hover:to-blue-700'
                  }`}
                >
                  {plan.price === 0 ? 'Get Started Free' : 'Subscribe Now'}
                </Button>
              </CardContent>
            </Card>
          </motion.div>
        ))}
      </div>

      <div className="text-center mt-12">
        <p className="text-gray-600 mb-4">
          All plans include a 14-day free trial. Cancel anytime.
        </p>
        <p className="text-sm text-gray-500">
          Need a custom plan? <a href="#" className="text-blue-600 hover:underline">Contact us</a>
        </p>
      </div>
    </div>
  )
}

