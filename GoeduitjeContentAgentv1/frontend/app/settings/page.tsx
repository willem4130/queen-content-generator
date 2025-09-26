'use client'

import { useState } from 'react'
import { Settings, Key, Database, Bell, Shield } from 'lucide-react'
import { Button } from '@/components/ui/button'
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card'
import { Input } from '@/components/ui/input'
import { Label } from '@/components/ui/label'
import { Tabs, TabsContent, TabsList, TabsTrigger } from '@/components/ui/tabs'
import { useToast } from '@/hooks/use-toast'

export default function SettingsPage() {
  const { toast } = useToast()

  const [apiKeys, setApiKeys] = useState({
    openrouter: '',
  })

  const [systemConfig, setSystemConfig] = useState({
    autoSave: true,
    rateLimit: 60,
    cacheMinutes: 30,
    contentModeration: true,
    sessionTimeout: 60,
  })

  const saveSettings = () => {
    toast({
      title: 'Settings Saved',
      description: 'Your configuration has been updated successfully',
    })
  }

  return (
    <div className="container mx-auto px-4 py-8">
      <div className="max-w-4xl mx-auto">
        <div className="mb-8">
          <h1 className="text-3xl font-bold text-foreground">System Configuration</h1>
          <p className="text-muted-foreground mt-2">
            Configure AI models, API keys, and system parameters
          </p>
        </div>

        <Tabs defaultValue="api" className="space-y-6">
          <TabsList className="grid w-full grid-cols-3">
            <TabsTrigger value="api">API Configuration</TabsTrigger>
            <TabsTrigger value="system">System</TabsTrigger>
            <TabsTrigger value="security">Security</TabsTrigger>
          </TabsList>

          <TabsContent value="api" className="space-y-6">
            <Card>
              <CardHeader>
                <CardTitle className="flex items-center gap-2">
                  <Key className="h-5 w-5" />
                  API Configuration
                </CardTitle>
                <CardDescription>
                  Manage your API keys for various AI providers
                </CardDescription>
              </CardHeader>
              <CardContent className="space-y-4">
                <div className="space-y-2">
                  <Label htmlFor="openrouter-key">OpenRouter API Key</Label>
                  <Input
                    id="openrouter-key"
                    type="password"
                    value={apiKeys.openrouter}
                    onChange={(e) => setApiKeys({ ...apiKeys, openrouter: e.target.value })}
                    placeholder="sk-or-..."
                  />
                  <p className="text-sm text-muted-foreground mt-1">
                    OpenRouter provides access to multiple AI models including GPT-4, Claude, Llama, and more.
                  </p>
                </div>
                <div className="bg-card p-4 rounded-lg border">
                  <h4 className="font-semibold text-sm mb-2">Available Models via OpenRouter:</h4>
                  <ul className="text-sm space-y-1">
                    <li>• GPT-4o, GPT-4o-mini (OpenAI)</li>
                    <li>• Claude 3.5 Sonnet, Claude 3 Opus (Anthropic)</li>
                    <li>• Llama 3.1 70B, Llama 3.1 8B (Meta)</li>
                    <li>• Gemini Pro 1.5 (Google)</li>
                    <li>• And many more...</li>
                  </ul>
                </div>
              </CardContent>
            </Card>
          </TabsContent>

          <TabsContent value="system" className="space-y-6">
            <Card>
              <CardHeader>
                <CardTitle className="flex items-center gap-2">
                  <Database className="h-5 w-5" />
                  System Settings
                </CardTitle>
                <CardDescription>
                  Configure system-wide parameters and preferences
                </CardDescription>
              </CardHeader>
              <CardContent className="space-y-4">
                <div className="space-y-2">
                  <Label>Content Auto-Save</Label>
                  <div className="flex items-center space-x-2">
                    <input
                      type="checkbox"
                      id="auto-save"
                      className="rounded"
                      checked={systemConfig.autoSave}
                      onChange={(e) => setSystemConfig({ ...systemConfig, autoSave: e.target.checked })}
                    />
                    <label htmlFor="auto-save" className="text-sm">
                      Automatically save generated content
                    </label>
                  </div>
                </div>
                <div className="space-y-2">
                  <Label>Rate Limiting</Label>
                  <Input
                    type="number"
                    placeholder="Requests per minute"
                    value={systemConfig.rateLimit}
                    onChange={(e) => setSystemConfig({ ...systemConfig, rateLimit: parseInt(e.target.value) })}
                  />
                </div>
                <div className="space-y-2">
                  <Label>Cache Duration</Label>
                  <Input
                    type="number"
                    placeholder="Minutes"
                    value={systemConfig.cacheMinutes}
                    onChange={(e) => setSystemConfig({ ...systemConfig, cacheMinutes: parseInt(e.target.value) })}
                  />
                </div>
              </CardContent>
            </Card>

            <Card>
              <CardHeader>
                <CardTitle className="flex items-center gap-2">
                  <Bell className="h-5 w-5" />
                  Notifications
                </CardTitle>
              </CardHeader>
              <CardContent className="space-y-4">
                <div className="flex items-center space-x-2">
                  <input type="checkbox" id="email-notif" className="rounded" />
                  <label htmlFor="email-notif" className="text-sm">
                    Email notifications for generated content
                  </label>
                </div>
                <div className="flex items-center space-x-2">
                  <input type="checkbox" id="error-notif" className="rounded" />
                  <label htmlFor="error-notif" className="text-sm">
                    Alert on generation errors
                  </label>
                </div>
              </CardContent>
            </Card>
          </TabsContent>

          <TabsContent value="security" className="space-y-6">
            <Card>
              <CardHeader>
                <CardTitle className="flex items-center gap-2">
                  <Shield className="h-5 w-5" />
                  Security Settings
                </CardTitle>
                <CardDescription>
                  Manage security and access control settings
                </CardDescription>
              </CardHeader>
              <CardContent className="space-y-4">
                <div className="space-y-2">
                  <Label>Content Moderation</Label>
                  <div className="flex items-center space-x-2">
                    <input type="checkbox" id="moderation" className="rounded" defaultChecked />
                    <label htmlFor="moderation" className="text-sm">
                      Enable content moderation filters
                    </label>
                  </div>
                </div>
                <div className="space-y-2">
                  <Label>API Key Rotation</Label>
                  <div className="flex items-center space-x-2">
                    <input type="checkbox" id="rotation" className="rounded" />
                    <label htmlFor="rotation" className="text-sm">
                      Enable automatic API key rotation
                    </label>
                  </div>
                </div>
                <div className="space-y-2">
                  <Label>Session Timeout</Label>
                  <Input type="number" placeholder="Minutes" defaultValue="60" />
                </div>
              </CardContent>
            </Card>
          </TabsContent>
        </Tabs>

        <div className="mt-6 flex justify-end">
          <Button onClick={saveSettings} size="lg">
            Save All Settings
          </Button>
        </div>
      </div>
    </div>
  )
}