'use client'

import { Crown, Settings, Bot, FileText, BarChart3, Palette, AlertCircle, CheckCircle } from 'lucide-react'
import { Button } from '@/components/ui/button'
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card'
import Link from 'next/link'
import { useHealth, useBands, useCategories } from '@/hooks/use-api'

export default function Home() {
  const { data: health, isLoading: healthLoading } = useHealth()
  const { data: bands, isLoading: bandsLoading } = useBands()
  const { data: categories, isLoading: categoriesLoading } = useCategories()
  return (
    <div className="min-h-screen bg-gray-950">
      <div className="container mx-auto px-4 py-8">
        {/* Header */}
        <div className="text-center mb-12">
          <div className="flex justify-center mb-4">
            <Crown className="h-16 w-16 text-purple-600 dark:text-purple-400" />
          </div>
          <h1 className="text-4xl font-bold text-white mb-4">
            Goeduitje Content Agent v1
          </h1>
          <p className="text-xl text-gray-400 max-w-2xl mx-auto">
            Professional AI-powered social media content generation
          </p>
        </div>

        {/* Quick Stats */}
        <div className="grid grid-cols-1 md:grid-cols-4 gap-6 mb-12">
          <Card className="bg-gray-900/80 border-gray-800">
            <CardHeader className="pb-2">
              <div className="flex items-center gap-2">
                {healthLoading ? (
                  <div className="h-6 w-6 animate-spin rounded-full border-2 border-gray-300 border-t-blue-600" />
                ) : health?.status === 'healthy' ? (
                  <CheckCircle className="h-6 w-6 text-green-600" />
                ) : (
                  <AlertCircle className="h-6 w-6 text-red-600" />
                )}
                <CardTitle className={`text-2xl font-bold ${health?.status === 'healthy' ? 'text-green-500' : 'text-red-500'}`}>
                  {healthLoading ? '...' : health?.status === 'healthy' ? '100%' : 'Error'}
                </CardTitle>
              </div>
              <CardDescription className="text-gray-400">API Health</CardDescription>
            </CardHeader>
          </Card>
          <Card className="bg-gray-900/80 border-gray-800">
            <CardHeader className="pb-2">
              <CardTitle className="text-2xl font-bold text-cyan-400">5</CardTitle>
              <CardDescription className="text-gray-400">AI Agents Ready</CardDescription>
            </CardHeader>
          </Card>
          <Card className="bg-gray-900/80 border-gray-800">
            <CardHeader className="pb-2">
              <CardTitle className="text-2xl font-bold text-purple-500">
                {categoriesLoading ? '...' : categories?.length || 0}
              </CardTitle>
              <CardDescription className="text-gray-400">Content Categories</CardDescription>
            </CardHeader>
          </Card>
          <Card className="bg-gray-900/80 border-gray-800">
            <CardHeader className="pb-2">
              <CardTitle className="text-2xl font-bold text-orange-500">
                {bandsLoading ? '...' : bands?.length || 0}
              </CardTitle>
              <CardDescription className="text-gray-400">Bands Configured</CardDescription>
            </CardHeader>
          </Card>
        </div>

        {/* Feature Cards */}
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
          <Link href="/settings">
            <Card className="hover:shadow-lg transition-shadow cursor-pointer bg-gray-900 border-gray-800">
              <CardHeader>
                <Settings className="h-8 w-8 text-purple-500 mb-2" />
                <CardTitle className="text-white">System Configuration</CardTitle>
                <CardDescription className="text-gray-400">
                  Configure AI models, API keys, and system parameters
                </CardDescription>
              </CardHeader>
              <CardContent>
                <Button variant="outline" className="w-full border-gray-700 text-white hover:bg-gray-800">
                  Configure System
                </Button>
              </CardContent>
            </Card>
          </Link>

          <Link href="/agents">
            <Card className="hover:shadow-lg transition-shadow cursor-pointer bg-gray-900 border-gray-800">
              <CardHeader>
                <Bot className="h-8 w-8 text-cyan-400 mb-2" />
                <CardTitle className="text-white">Agent Management</CardTitle>
                <CardDescription className="text-gray-400">
                  Create and manage AI agent variants with custom parameters
                </CardDescription>
              </CardHeader>
              <CardContent>
                <Button variant="outline" className="w-full border-gray-700 text-white hover:bg-gray-800">
                  Manage Agents
                </Button>
              </CardContent>
            </Card>
          </Link>

          <Link href="/templates">
            <Card className="hover:shadow-lg transition-shadow cursor-pointer bg-gray-900 border-gray-800">
              <CardHeader>
                <FileText className="h-8 w-8 text-green-500 mb-2" />
                <CardTitle className="text-white">Template Studio</CardTitle>
                <CardDescription className="text-gray-400">
                  Design post categories and content templates with CRUD operations
                </CardDescription>
              </CardHeader>
              <CardContent>
                <Button variant="outline" className="w-full border-gray-700 text-white hover:bg-gray-800">
                  Edit Templates
                </Button>
              </CardContent>
            </Card>
          </Link>

          <Link href="/bands">
            <Card className="hover:shadow-lg transition-shadow cursor-pointer bg-gray-900 border-gray-800">
              <CardHeader>
                <Palette className="h-8 w-8 text-primary mb-2" />
                <CardTitle className="text-white">Goeduitje Profile</CardTitle>
                <CardDescription className="text-gray-400">
                  Manage Goeduitje profile with branding, documents, and tone settings
                </CardDescription>
              </CardHeader>
              <CardContent>
                <Button variant="outline" className="w-full border-gray-700 text-white hover:bg-gray-800">
                  Manage Profile
                </Button>
              </CardContent>
            </Card>
          </Link>

          <Link href="/generate">
            <Card className="hover:shadow-lg transition-shadow cursor-pointer bg-gray-900 border-gray-800">
              <CardHeader>
                <Crown className="h-8 w-8 text-yellow-400 mb-2" />
                <CardTitle className="text-white">Content Studio</CardTitle>
                <CardDescription className="text-gray-400">
                  Generate AI-powered social media content with live agent tracking
                </CardDescription>
              </CardHeader>
              <CardContent>
                <Button className="w-full bg-cyan-500 hover:bg-cyan-600 text-white border-0">
                  Generate Content
                </Button>
              </CardContent>
            </Card>
          </Link>

          <Link href="/analytics">
            <Card className="hover:shadow-lg transition-shadow cursor-pointer bg-gray-900 border-gray-800">
              <CardHeader>
                <BarChart3 className="h-8 w-8 text-orange-500 mb-2" />
                <CardTitle className="text-white">Analytics Hub</CardTitle>
                <CardDescription className="text-gray-400">
                  Performance metrics, insights, and AI learning analytics
                </CardDescription>
              </CardHeader>
              <CardContent>
                <Button variant="outline" className="w-full border-gray-700 text-white hover:bg-gray-800">
                  View Analytics
                </Button>
              </CardContent>
            </Card>
          </Link>
        </div>

        {/* Footer */}
        <div className="text-center mt-12 pt-8 border-t border-gray-800">
          <p className="text-gray-500">
            Goeduitje Content Agent v1.0.0 | Professional AI Content Generation
          </p>
        </div>
      </div>
    </div>
  )
}