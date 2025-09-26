'use client'

import { useState } from 'react'
import { Bot, Sliders, Play, RotateCcw, Plus } from 'lucide-react'
import { Button } from '@/components/ui/button'
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card'
import { Dialog, DialogContent, DialogDescription, DialogFooter, DialogHeader, DialogTitle } from '@/components/ui/dialog'
import { Input } from '@/components/ui/input'
import { Label } from '@/components/ui/label'
import { Textarea } from '@/components/ui/textarea'

export default function AgentsPage() {
  const [selectedAgent, setSelectedAgent] = useState<string | null>(null)
  const [isCreateVariantOpen, setIsCreateVariantOpen] = useState(false)
  const [variantForm, setVariantForm] = useState({
    name: '',
    baseAgent: '',
    parameters: {},
  })

  const agents = [
    {
      id: 'creative',
      name: 'Creative Writer',
      description: 'Generates engaging and creative social media content',
      status: 'active',
      performance: 92,
      lastUsed: '2 hours ago',
      parameters: {
        creativity: 0.8,
        tone: 'enthusiastic',
        length: 'medium',
      },
    },
    {
      id: 'professional',
      name: 'Professional Tone',
      description: 'Creates formal and business-appropriate content',
      status: 'active',
      performance: 88,
      lastUsed: '1 day ago',
      parameters: {
        creativity: 0.4,
        tone: 'professional',
        length: 'concise',
      },
    },
    {
      id: 'viral',
      name: 'Viral Content Creator',
      description: 'Optimized for maximum engagement and shares',
      status: 'active',
      performance: 95,
      lastUsed: '5 hours ago',
      parameters: {
        creativity: 0.9,
        tone: 'trendy',
        length: 'short',
      },
    },
    {
      id: 'storyteller',
      name: 'Storyteller',
      description: 'Weaves narratives and emotional connections',
      status: 'active',
      performance: 90,
      lastUsed: '3 days ago',
      parameters: {
        creativity: 0.7,
        tone: 'narrative',
        length: 'long',
      },
    },
    {
      id: 'analyzer',
      name: 'Content Analyzer',
      description: 'Provides insights and optimization suggestions',
      status: 'active',
      performance: 87,
      lastUsed: '1 week ago',
      parameters: {
        creativity: 0.3,
        tone: 'analytical',
        length: 'detailed',
      },
    },
  ]

  const testAgent = (agentId: string) => {
    console.log(`Testing agent: ${agentId}`)
  }

  const resetAgent = (agentId: string) => {
    console.log(`Resetting agent: ${agentId}`)
  }

  return (
    <div className="container mx-auto px-4 py-8">
      <div className="flex justify-between items-center mb-8">
        <div>
          <h1 className="text-3xl font-bold text-foreground">Agent Management</h1>
          <p className="text-muted-foreground mt-2">
            Create and manage AI agent variants with custom parameters
          </p>
        </div>
        <Button onClick={() => setIsCreateVariantOpen(true)}>
          <Plus className="h-4 w-4 mr-2" />
          Create Variant
        </Button>
      </div>

      {/* Agent Cards */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6 mb-8">
        {agents.map((agent) => (
          <Card
            key={agent.id}
            className={`hover:shadow-lg transition-shadow cursor-pointer ${
              selectedAgent === agent.id ? 'ring-2 ring-primary' : ''
            }`}
            onClick={() => setSelectedAgent(agent.id)}
          >
            <CardHeader>
              <div className="flex justify-between items-start">
                <Bot className="h-8 w-8 text-primary" />
                <span
                  className={`text-xs px-2 py-1 rounded ${
                    agent.status === 'active'
                      ? 'bg-green-100 text-green-700'
                      : 'bg-gray-100 text-gray-700'
                  }`}
                >
                  {agent.status}
                </span>
              </div>
              <CardTitle className="mt-2">{agent.name}</CardTitle>
              <CardDescription>{agent.description}</CardDescription>
            </CardHeader>
            <CardContent>
              <div className="space-y-3">
                <div className="flex justify-between items-center">
                  <span className="text-sm text-muted-foreground">Performance</span>
                  <span className="text-sm font-semibold">{agent.performance}%</span>
                </div>
                <div className="w-full bg-gray-200 dark:bg-gray-700 rounded-full h-2">
                  <div
                    className="bg-primary h-2 rounded-full"
                    style={{ width: `${agent.performance}%` }}
                  />
                </div>
                <div className="flex justify-between items-center text-xs text-gray-500">
                  <span>Last used: {agent.lastUsed}</span>
                </div>
                <div className="flex gap-2 mt-4">
                  <Button
                    variant="outline"
                    size="sm"
                    onClick={(e) => {
                      e.stopPropagation()
                      testAgent(agent.id)
                    }}
                  >
                    <Play className="h-3 w-3 mr-1" />
                    Test
                  </Button>
                  <Button
                    variant="outline"
                    size="sm"
                    onClick={(e) => {
                      e.stopPropagation()
                      resetAgent(agent.id)
                    }}
                  >
                    <RotateCcw className="h-3 w-3 mr-1" />
                    Reset
                  </Button>
                </div>
              </div>
            </CardContent>
          </Card>
        ))}
      </div>

      {/* Agent Parameters Panel */}
      {selectedAgent && (
        <Card>
          <CardHeader>
            <CardTitle className="flex items-center gap-2">
              <Sliders className="h-5 w-5" />
              Agent Parameters
            </CardTitle>
            <CardDescription>
              Fine-tune parameters for {agents.find((a) => a.id === selectedAgent)?.name}
            </CardDescription>
          </CardHeader>
          <CardContent>
            <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
              <div className="space-y-2">
                <Label htmlFor="creativity">Creativity Level</Label>
                <input
                  id="creativity"
                  type="range"
                  min="0"
                  max="1"
                  step="0.1"
                  defaultValue={agents.find((a) => a.id === selectedAgent)?.parameters.creativity}
                  className="w-full"
                />
                <div className="text-sm text-gray-500 flex justify-between">
                  <span>Conservative</span>
                  <span>Creative</span>
                </div>
              </div>
              <div className="space-y-2">
                <Label htmlFor="tone">Tone</Label>
                <select
                  id="tone"
                  className="w-full p-2 border rounded-md dark:bg-gray-800"
                  defaultValue={agents.find((a) => a.id === selectedAgent)?.parameters.tone}
                >
                  <option value="enthusiastic">Enthusiastic</option>
                  <option value="professional">Professional</option>
                  <option value="casual">Casual</option>
                  <option value="trendy">Trendy</option>
                  <option value="narrative">Narrative</option>
                  <option value="analytical">Analytical</option>
                </select>
              </div>
              <div className="space-y-2">
                <Label htmlFor="length">Content Length</Label>
                <select
                  id="length"
                  className="w-full p-2 border rounded-md dark:bg-gray-800"
                  defaultValue={agents.find((a) => a.id === selectedAgent)?.parameters.length}
                >
                  <option value="short">Short (&lt; 100 words)</option>
                  <option value="medium">Medium (100-300 words)</option>
                  <option value="long">Long (300+ words)</option>
                  <option value="detailed">Detailed (500+ words)</option>
                </select>
              </div>
            </div>
            <div className="mt-6 flex justify-end">
              <Button>Save Parameters</Button>
            </div>
          </CardContent>
        </Card>
      )}

      {/* Create Variant Dialog */}
      <Dialog open={isCreateVariantOpen} onOpenChange={setIsCreateVariantOpen}>
        <DialogContent>
          <DialogHeader>
            <DialogTitle>Create Agent Variant</DialogTitle>
            <DialogDescription>
              Create a custom variant based on an existing agent
            </DialogDescription>
          </DialogHeader>
          <div className="space-y-4">
            <div className="space-y-2">
              <Label htmlFor="variant-name">Variant Name</Label>
              <Input
                id="variant-name"
                value={variantForm.name}
                onChange={(e) => setVariantForm({ ...variantForm, name: e.target.value })}
                placeholder="e.g., Ultra Creative Writer"
              />
            </div>
            <div className="space-y-2">
              <Label htmlFor="base-agent">Base Agent</Label>
              <select
                id="base-agent"
                className="w-full p-2 border rounded-md"
                value={variantForm.baseAgent}
                onChange={(e) => setVariantForm({ ...variantForm, baseAgent: e.target.value })}
              >
                <option value="">Select a base agent</option>
                {agents.map((agent) => (
                  <option key={agent.id} value={agent.id}>
                    {agent.name}
                  </option>
                ))}
              </select>
            </div>
            <div className="space-y-2">
              <Label htmlFor="custom-params">Custom Parameters (JSON)</Label>
              <Textarea
                id="custom-params"
                placeholder='{"creativity": 0.9, "tone": "unique"}'
                rows={4}
              />
            </div>
          </div>
          <DialogFooter>
            <Button variant="outline" onClick={() => setIsCreateVariantOpen(false)}>
              Cancel
            </Button>
            <Button>Create Variant</Button>
          </DialogFooter>
        </DialogContent>
      </Dialog>
    </div>
  )
}