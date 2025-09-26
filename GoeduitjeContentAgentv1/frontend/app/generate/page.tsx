'use client'

import { useState } from 'react'
import { Sparkles, Copy, Download, Share2, Crown } from 'lucide-react'
import { Button } from '@/components/ui/button'
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card'
import { Label } from '@/components/ui/label'
import { Textarea } from '@/components/ui/textarea'
import { useBands, useTemplates, useCategories, useGenerateContent } from '@/hooks/use-api'
import { useToast } from '@/hooks/use-toast'

export default function GeneratePage() {
  const { data: bands } = useBands()
  const { data: templates } = useTemplates()
  const { data: categories } = useCategories()
  const generateContent = useGenerateContent()
  const { toast } = useToast()

  const [selectedBand, setSelectedBand] = useState<number | null>(null)
  const [selectedTemplate, setSelectedTemplate] = useState<number | null>(null)
  const [customPrompt, setCustomPrompt] = useState('')
  const [generatedContent, setGeneratedContent] = useState('')
  const [isGenerating, setIsGenerating] = useState(false)

  const handleGenerate = async () => {
    if (!selectedBand || !selectedTemplate) {
      toast({
        title: 'Missing Selection',
        description: 'Please select both a company profile and a template',
        variant: 'destructive',
      })
      return
    }

    setIsGenerating(true)
    generateContent.mutate(
      {
        band_id: selectedBand,
        category_id: selectedTemplate,
        topic: customPrompt || 'Generated content',
        language: 'dutch',
      },
      {
        onSuccess: (data) => {
          setGeneratedContent(data.content_dutch || data.content_english || 'No content generated')
          setIsGenerating(false)
        },
        onError: () => {
          setIsGenerating(false)
        },
      }
    )
  }

  const copyToClipboard = () => {
    navigator.clipboard.writeText(generatedContent)
    toast({
      title: 'Copied!',
      description: 'Content copied to clipboard',
    })
  }

  const downloadContent = () => {
    const blob = new Blob([generatedContent], { type: 'text/plain' })
    const url = URL.createObjectURL(blob)
    const a = document.createElement('a')
    a.href = url
    a.download = `content-${Date.now()}.txt`
    document.body.appendChild(a)
    a.click()
    document.body.removeChild(a)
  }

  return (
    <div className="container mx-auto px-4 py-8">
      <div className="max-w-6xl mx-auto">
        <div className="text-center mb-8">
          <div className="flex justify-center mb-4">
            <Crown className="h-12 w-12 text-yellow-600 dark:text-yellow-400" />
          </div>
          <h1 className="text-3xl font-bold text-foreground mb-2">
            Content Studio
          </h1>
          <p className="text-muted-foreground">
            Generate AI-powered social media content with live agent tracking
          </p>
        </div>

        <div className="grid grid-cols-1 lg:grid-cols-2 gap-8">
          {/* Configuration Panel */}
          <div className="space-y-6">
            <Card>
              <CardHeader>
                <CardTitle>Configuration</CardTitle>
                <CardDescription>Select company profile and template for content generation</CardDescription>
              </CardHeader>
              <CardContent className="space-y-4">
                <div className="space-y-2">
                  <Label htmlFor="band-select">Select Company Profile</Label>
                  <select
                    id="band-select"
                    className="w-full p-2 border rounded-md dark:bg-gray-800"
                    value={selectedBand || ''}
                    onChange={(e) => setSelectedBand(Number(e.target.value))}
                  >
                    <option value="">Choose a company profile...</option>
                    {bands?.map((band: any) => (
                      <option key={band.id} value={band.id}>
                        {band.name}
                      </option>
                    ))}
                  </select>
                </div>

                <div className="space-y-2">
                  <Label htmlFor="template-select">Select Template</Label>
                  <select
                    id="template-select"
                    className="w-full p-2 border rounded-md dark:bg-gray-800"
                    value={selectedTemplate || ''}
                    onChange={(e) => setSelectedTemplate(Number(e.target.value))}
                  >
                    <option value="">Choose a template...</option>
                    {categories?.map((category: any) => (
                      <optgroup key={category.id} label={category.name}>
                        {templates
                          ?.filter((t: any) => t.category_id === category.id)
                          .map((template: any) => (
                            <option key={template.id} value={template.id}>
                              {template.name}
                            </option>
                          ))}
                      </optgroup>
                    ))}
                  </select>
                </div>

                <div className="space-y-2">
                  <Label htmlFor="custom-prompt">Custom Instructions (Optional)</Label>
                  <Textarea
                    id="custom-prompt"
                    value={customPrompt}
                    onChange={(e) => setCustomPrompt(e.target.value)}
                    placeholder="Add any specific instructions or context for this post..."
                    rows={4}
                  />
                </div>

                <Button
                  onClick={handleGenerate}
                  disabled={isGenerating || !selectedBand || !selectedTemplate}
                  className="w-full"
                  size="lg"
                >
                  {isGenerating ? (
                    <>
                      <div className="h-4 w-4 animate-spin rounded-full border-2 border-white border-t-transparent mr-2" />
                      Generating...
                    </>
                  ) : (
                    <>
                      <Sparkles className="h-4 w-4 mr-2" />
                      Generate Content
                    </>
                  )}
                </Button>
              </CardContent>
            </Card>

            {/* AI Agent Status */}
            <Card>
              <CardHeader>
                <CardTitle>AI Agent Status</CardTitle>
                <CardDescription>Live tracking of content generation</CardDescription>
              </CardHeader>
              <CardContent>
                <div className="space-y-3">
                  <div className="flex items-center justify-between">
                    <span className="text-sm font-medium">Creative Agent</span>
                    <span className={`text-xs px-2 py-1 rounded ${isGenerating ? 'bg-green-100 text-green-700' : 'bg-gray-100 text-gray-700'}`}>
                      {isGenerating ? 'Active' : 'Idle'}
                    </span>
                  </div>
                  <div className="flex items-center justify-between">
                    <span className="text-sm font-medium">Tone Analyzer</span>
                    <span className="text-xs px-2 py-1 rounded bg-gray-100 text-gray-700">
                      Ready
                    </span>
                  </div>
                  <div className="flex items-center justify-between">
                    <span className="text-sm font-medium">Content Optimizer</span>
                    <span className="text-xs px-2 py-1 rounded bg-gray-100 text-gray-700">
                      Ready
                    </span>
                  </div>
                </div>
              </CardContent>
            </Card>
          </div>

          {/* Generated Content Panel */}
          <div>
            <Card className="h-full">
              <CardHeader>
                <div className="flex justify-between items-center">
                  <div>
                    <CardTitle>Generated Content</CardTitle>
                    <CardDescription>Your AI-generated social media post</CardDescription>
                  </div>
                  {generatedContent && (
                    <div className="flex gap-2">
                      <Button variant="outline" size="icon" onClick={copyToClipboard}>
                        <Copy className="h-4 w-4" />
                      </Button>
                      <Button variant="outline" size="icon" onClick={downloadContent}>
                        <Download className="h-4 w-4" />
                      </Button>
                      <Button variant="outline" size="icon">
                        <Share2 className="h-4 w-4" />
                      </Button>
                    </div>
                  )}
                </div>
              </CardHeader>
              <CardContent>
                {generatedContent ? (
                  <div className="prose dark:prose-invert max-w-none">
                    <div className="whitespace-pre-wrap p-4 bg-gray-50 dark:bg-gray-800 rounded-lg">
                      {generatedContent}
                    </div>
                  </div>
                ) : (
                  <div className="text-center py-12">
                    <Sparkles className="h-12 w-12 text-gray-400 mx-auto mb-4" />
                    <p className="text-gray-500 dark:text-gray-400">
                      {isGenerating
                        ? 'AI agents are crafting your content...'
                        : 'Configure settings and generate content to see it here'}
                    </p>
                  </div>
                )}
              </CardContent>
            </Card>
          </div>
        </div>
      </div>
    </div>
  )
}