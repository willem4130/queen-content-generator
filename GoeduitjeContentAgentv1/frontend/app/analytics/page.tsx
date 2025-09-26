'use client'

import { BarChart3, TrendingUp, Users, FileText, Zap, Calendar } from 'lucide-react'
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card'
import { Tabs, TabsContent, TabsList, TabsTrigger } from '@/components/ui/tabs'
import { Button } from '@/components/ui/button'

export default function AnalyticsPage() {
  return (
    <div className="container mx-auto px-4 py-8">
      <div className="mb-8">
        <h1 className="text-3xl font-bold text-foreground">Analytics Hub</h1>
        <p className="text-muted-foreground mt-2">
          Performance metrics, insights, and AI learning analytics
        </p>
      </div>

      {/* Key Metrics */}
      <div className="grid grid-cols-1 md:grid-cols-4 gap-6 mb-8">
        <Card>
          <CardHeader className="pb-2">
            <div className="flex items-center justify-between">
              <CardDescription>Total Content Generated</CardDescription>
              <FileText className="h-4 w-4 text-gray-400" />
            </div>
            <CardTitle className="text-3xl font-bold">1,284</CardTitle>
            <p className="text-xs text-green-600 dark:text-green-400">
              <TrendingUp className="h-3 w-3 inline mr-1" />
              +12% from last month
            </p>
          </CardHeader>
        </Card>

        <Card>
          <CardHeader className="pb-2">
            <div className="flex items-center justify-between">
              <CardDescription>Avg. Generation Time</CardDescription>
              <Zap className="h-4 w-4 text-gray-400" />
            </div>
            <CardTitle className="text-3xl font-bold">2.4s</CardTitle>
            <p className="text-xs text-green-600 dark:text-green-400">
              <TrendingUp className="h-3 w-3 inline mr-1" />
              -18% faster
            </p>
          </CardHeader>
        </Card>

        <Card>
          <CardHeader className="pb-2">
            <div className="flex items-center justify-between">
              <CardDescription>Active Bands</CardDescription>
              <Users className="h-4 w-4 text-gray-400" />
            </div>
            <CardTitle className="text-3xl font-bold">12</CardTitle>
            <p className="text-xs text-gray-500">
              3 new this week
            </p>
          </CardHeader>
        </Card>

        <Card>
          <CardHeader className="pb-2">
            <div className="flex items-center justify-between">
              <CardDescription>Success Rate</CardDescription>
              <BarChart3 className="h-4 w-4 text-gray-400" />
            </div>
            <CardTitle className="text-3xl font-bold">98.2%</CardTitle>
            <p className="text-xs text-gray-500">
              Last 7 days
            </p>
          </CardHeader>
        </Card>
      </div>

      <Tabs defaultValue="performance" className="space-y-6">
        <TabsList className="grid w-full grid-cols-4">
          <TabsTrigger value="performance">Performance</TabsTrigger>
          <TabsTrigger value="content">Content Analysis</TabsTrigger>
          <TabsTrigger value="agents">Agent Metrics</TabsTrigger>
          <TabsTrigger value="trends">Trends</TabsTrigger>
        </TabsList>

        <TabsContent value="performance" className="space-y-6">
          <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
            <Card>
              <CardHeader>
                <CardTitle>Generation Performance</CardTitle>
                <CardDescription>Content generation speed over time</CardDescription>
              </CardHeader>
              <CardContent>
                <div className="h-64 flex items-center justify-center bg-gray-50 dark:bg-gray-800 rounded">
                  <p className="text-gray-500">Performance chart visualization</p>
                </div>
              </CardContent>
            </Card>

            <Card>
              <CardHeader>
                <CardTitle>API Usage</CardTitle>
                <CardDescription>Token consumption and API calls</CardDescription>
              </CardHeader>
              <CardContent>
                <div className="h-64 flex items-center justify-center bg-gray-50 dark:bg-gray-800 rounded">
                  <p className="text-gray-500">API usage chart</p>
                </div>
              </CardContent>
            </Card>
          </div>

          <Card>
            <CardHeader>
              <CardTitle>System Health</CardTitle>
              <CardDescription>Real-time system performance metrics</CardDescription>
            </CardHeader>
            <CardContent>
              <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
                <div className="p-4 bg-gray-50 dark:bg-gray-800 rounded">
                  <p className="text-sm text-muted-foreground">CPU Usage</p>
                  <p className="text-2xl font-bold">24%</p>
                  <div className="w-full bg-gray-200 dark:bg-gray-700 rounded-full h-2 mt-2">
                    <div className="bg-green-600 h-2 rounded-full" style={{ width: '24%' }} />
                  </div>
                </div>
                <div className="p-4 bg-gray-50 dark:bg-gray-800 rounded">
                  <p className="text-sm text-muted-foreground">Memory</p>
                  <p className="text-2xl font-bold">3.2GB</p>
                  <div className="w-full bg-gray-200 dark:bg-gray-700 rounded-full h-2 mt-2">
                    <div className="bg-primary h-2 rounded-full" style={{ width: '40%' }} />
                  </div>
                </div>
                <div className="p-4 bg-gray-50 dark:bg-gray-800 rounded">
                  <p className="text-sm text-muted-foreground">Cache Hit Rate</p>
                  <p className="text-2xl font-bold">87%</p>
                  <div className="w-full bg-gray-200 dark:bg-gray-700 rounded-full h-2 mt-2">
                    <div className="bg-purple-600 h-2 rounded-full" style={{ width: '87%' }} />
                  </div>
                </div>
              </div>
            </CardContent>
          </Card>
        </TabsContent>

        <TabsContent value="content" className="space-y-6">
          <Card>
            <CardHeader>
              <CardTitle>Content Categories</CardTitle>
              <CardDescription>Distribution of generated content by category</CardDescription>
            </CardHeader>
            <CardContent>
              <div className="h-64 flex items-center justify-center bg-gray-50 dark:bg-gray-800 rounded">
                <p className="text-gray-500">Category distribution chart</p>
              </div>
            </CardContent>
          </Card>

          <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
            <Card>
              <CardHeader>
                <CardTitle>Popular Templates</CardTitle>
                <CardDescription>Most used templates this month</CardDescription>
              </CardHeader>
              <CardContent>
                <div className="space-y-3">
                  {[
                    { name: 'Concert Announcement', uses: 145 },
                    { name: 'Behind the Scenes', uses: 98 },
                    { name: 'Fan Engagement', uses: 87 },
                    { name: 'Tour Update', uses: 76 },
                    { name: 'New Release', uses: 65 },
                  ].map((template, index) => (
                    <div key={index} className="flex items-center justify-between">
                      <span className="text-sm">{template.name}</span>
                      <span className="text-sm font-semibold">{template.uses} uses</span>
                    </div>
                  ))}
                </div>
              </CardContent>
            </Card>

            <Card>
              <CardHeader>
                <CardTitle>Content Quality</CardTitle>
                <CardDescription>Average quality metrics</CardDescription>
              </CardHeader>
              <CardContent>
                <div className="space-y-3">
                  {[
                    { metric: 'Readability Score', value: '8.2/10' },
                    { metric: 'Engagement Potential', value: '85%' },
                    { metric: 'Brand Consistency', value: '92%' },
                    { metric: 'Grammar Accuracy', value: '99%' },
                    { metric: 'Tone Match', value: '88%' },
                  ].map((item, index) => (
                    <div key={index} className="flex items-center justify-between">
                      <span className="text-sm">{item.metric}</span>
                      <span className="text-sm font-semibold">{item.value}</span>
                    </div>
                  ))}
                </div>
              </CardContent>
            </Card>
          </div>
        </TabsContent>

        <TabsContent value="agents" className="space-y-6">
          <Card>
            <CardHeader>
              <CardTitle>Agent Performance Comparison</CardTitle>
              <CardDescription>Comparison of different AI agents</CardDescription>
            </CardHeader>
            <CardContent>
              <div className="h-64 flex items-center justify-center bg-gray-50 dark:bg-gray-800 rounded">
                <p className="text-gray-500">Agent comparison chart</p>
              </div>
            </CardContent>
          </Card>

          <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
            {[
              { name: 'Creative Writer', score: 92, tasks: 432 },
              { name: 'Professional Tone', score: 88, tasks: 298 },
              { name: 'Viral Creator', score: 95, tasks: 567 },
            ].map((agent, index) => (
              <Card key={index}>
                <CardHeader>
                  <CardTitle className="text-lg">{agent.name}</CardTitle>
                </CardHeader>
                <CardContent>
                  <div className="space-y-2">
                    <div className="flex justify-between">
                      <span className="text-sm text-muted-foreground">Performance</span>
                      <span className="text-sm font-semibold">{agent.score}%</span>
                    </div>
                    <div className="w-full bg-gray-200 dark:bg-gray-700 rounded-full h-2">
                      <div
                        className="bg-primary h-2 rounded-full"
                        style={{ width: `${agent.score}%` }}
                      />
                    </div>
                    <p className="text-xs text-gray-500 mt-2">{agent.tasks} tasks completed</p>
                  </div>
                </CardContent>
              </Card>
            ))}
          </div>
        </TabsContent>

        <TabsContent value="trends" className="space-y-6">
          <Card>
            <CardHeader>
              <CardTitle>Usage Trends</CardTitle>
              <CardDescription>Platform usage over the last 30 days</CardDescription>
            </CardHeader>
            <CardContent>
              <div className="h-64 flex items-center justify-center bg-gray-50 dark:bg-gray-800 rounded">
                <p className="text-gray-500">30-day trend chart</p>
              </div>
            </CardContent>
          </Card>

          <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
            <Card>
              <CardHeader>
                <CardTitle>Peak Usage Times</CardTitle>
                <CardDescription>When content is generated most</CardDescription>
              </CardHeader>
              <CardContent>
                <div className="space-y-2">
                  {[
                    { time: 'Monday 10-11 AM', percent: 95 },
                    { time: 'Friday 2-3 PM', percent: 88 },
                    { time: 'Wednesday 9-10 AM', percent: 82 },
                    { time: 'Thursday 3-4 PM', percent: 76 },
                  ].map((item, index) => (
                    <div key={index}>
                      <div className="flex justify-between mb-1">
                        <span className="text-sm">{item.time}</span>
                        <span className="text-sm">{item.percent}%</span>
                      </div>
                      <div className="w-full bg-gray-200 dark:bg-gray-700 rounded-full h-2">
                        <div
                          className="bg-purple-600 h-2 rounded-full"
                          style={{ width: `${item.percent}%` }}
                        />
                      </div>
                    </div>
                  ))}
                </div>
              </CardContent>
            </Card>

            <Card>
              <CardHeader>
                <CardTitle>Insights & Predictions</CardTitle>
                <CardDescription>AI-powered insights</CardDescription>
              </CardHeader>
              <CardContent>
                <div className="space-y-3">
                  <div className="p-3 bg-muted rounded">
                    <p className="text-sm font-medium text-foreground">
                      📈 Content generation up 23% this week
                    </p>
                  </div>
                  <div className="p-3 bg-green-50 dark:bg-green-900/20 rounded">
                    <p className="text-sm font-medium text-green-700 dark:text-green-400">
                      ✅ Optimal time for posts: Thursdays 2-4 PM
                    </p>
                  </div>
                  <div className="p-3 bg-purple-50 dark:bg-purple-900/20 rounded">
                    <p className="text-sm font-medium text-purple-700 dark:text-purple-400">
                      🎯 Concert announcements get 3x engagement
                    </p>
                  </div>
                </div>
              </CardContent>
            </Card>
          </div>
        </TabsContent>
      </Tabs>

      {/* Export Actions */}
      <div className="mt-8 flex justify-end gap-4">
        <Button variant="outline">
          <Calendar className="h-4 w-4 mr-2" />
          Schedule Report
        </Button>
        <Button>
          <BarChart3 className="h-4 w-4 mr-2" />
          Export Analytics
        </Button>
      </div>
    </div>
  )
}