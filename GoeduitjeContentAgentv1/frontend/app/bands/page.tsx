'use client'

import { useState } from 'react'
import { Plus, Edit2, Trash2, Music, Palette } from 'lucide-react'
import { Button } from '@/components/ui/button'
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card'
import { Dialog, DialogContent, DialogDescription, DialogFooter, DialogHeader, DialogTitle } from '@/components/ui/dialog'
import { Input } from '@/components/ui/input'
import { Label } from '@/components/ui/label'
import { Textarea } from '@/components/ui/textarea'
import { useBands, useCreateBand, useUpdateBand, useDeleteBand } from '@/hooks/use-api'
import { AlertDialog, AlertDialogAction, AlertDialogCancel, AlertDialogContent, AlertDialogDescription, AlertDialogFooter, AlertDialogHeader, AlertDialogTitle } from '@/components/ui/alert-dialog'

export default function CompanyProfilesPage() {
  const { data: companyProfiles, isLoading } = useBands()
  const createCompanyProfile = useCreateBand()
  const updateCompanyProfile = useUpdateBand()
  const deleteCompanyProfile = useDeleteBand()

  const [isCreateOpen, setIsCreateOpen] = useState(false)
  const [editingCompanyProfile, setEditingCompanyProfile] = useState<any>(null)
  const [deletingCompanyProfile, setDeletingCompanyProfile] = useState<any>(null)

  const [formData, setFormData] = useState({
    name: '',
    description: '',
    bio: '',
    usp: '',
    vision: '',
    tone_of_voice: { style: '', language: '', personality: '' },
    brand_guidelines: { colors: [], fonts: [], logos: [] },
  })

  const handleCreate = () => {
    createCompanyProfile.mutate(formData, {
      onSuccess: () => {
        setIsCreateOpen(false)
        setFormData({
          name: '',
          description: '',
          bio: '',
          usp: '',
          vision: '',
          tone_of_voice: { style: '', language: '', personality: '' },
          brand_guidelines: { colors: [], fonts: [], logos: [] },
        })
      },
    })
  }

  const handleUpdate = () => {
    if (!editingCompanyProfile) return
    updateCompanyProfile.mutate(
      { id: editingCompanyProfile.id, data: formData },
      {
        onSuccess: () => {
          setEditingCompanyProfile(null)
          setFormData({
            name: '',
            description: '',
            bio: '',
            usp: '',
            vision: '',
            tone_of_voice: { style: '', language: '', personality: '' },
            brand_guidelines: { colors: [], fonts: [], logos: [] },
          })
        },
      }
    )
  }

  const handleDelete = () => {
    if (!deletingCompanyProfile) return
    deleteCompanyProfile.mutate(deletingCompanyProfile.id, {
      onSuccess: () => {
        setDeletingCompanyProfile(null)
      },
    })
  }

  const openEditDialog = (companyProfile: any) => {
    setEditingCompanyProfile(companyProfile)
    setFormData({
      name: companyProfile.name,
      description: companyProfile.description || companyProfile.tribute_to || '',
      bio: companyProfile.bio || '',
      usp: companyProfile.usp || '',
      vision: companyProfile.vision || '',
      tone_of_voice: companyProfile.tone_of_voice || { style: '', language: '', personality: '' },
      brand_guidelines: companyProfile.brand_guidelines || { colors: [], fonts: [], logos: [] },
    })
  }

  return (
    <div className="container mx-auto px-4 py-8">
      <div className="flex justify-between items-center mb-8">
        <div>
          <h1 className="text-3xl font-bold text-foreground">Goeduitje Profile</h1>
          <p className="text-muted-foreground mt-2">
            Manage company profile with branding, documents, and tone settings
          </p>
        </div>
        <Button onClick={() => setIsCreateOpen(true)} size="lg">
          <Plus className="h-5 w-5 mr-2" />
          Add Company Profile
        </Button>
      </div>

      {isLoading ? (
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
          {[1, 2, 3].map((i) => (
            <Card key={i} className="animate-pulse">
              <CardHeader>
                <div className="h-8 w-8 bg-gray-200 rounded mb-2" />
                <div className="h-6 bg-gray-200 rounded w-3/4" />
                <div className="h-4 bg-gray-200 rounded w-full mt-2" />
              </CardHeader>
            </Card>
          ))}
        </div>
      ) : companyProfiles?.length === 0 ? (
        <Card className="text-center py-12">
          <CardContent>
            <Music className="h-12 w-12 text-gray-400 mx-auto mb-4" />
            <h3 className="text-lg font-semibold mb-2">No company profiles configured</h3>
            <p className="text-muted-foreground mb-4">
              Get started by adding your first company profile
            </p>
            <Button onClick={() => setIsCreateOpen(true)}>
              <Plus className="h-4 w-4 mr-2" />
              Add Your First Company Profile
            </Button>
          </CardContent>
        </Card>
      ) : (
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
          {companyProfiles?.map((companyProfile: any) => (
            <Card key={companyProfile.id} className="hover:shadow-lg transition-shadow">
              <CardHeader>
                <div className="flex justify-between items-start">
                  <Palette className="h-8 w-8 text-indigo-600 dark:text-indigo-400" />
                  <div className="flex gap-2">
                    <Button
                      variant="ghost"
                      size="icon"
                      onClick={() => openEditDialog(companyProfile)}
                    >
                      <Edit2 className="h-4 w-4" />
                    </Button>
                    <Button
                      variant="ghost"
                      size="icon"
                      onClick={() => setDeletingCompanyProfile(companyProfile)}
                    >
                      <Trash2 className="h-4 w-4" />
                    </Button>
                  </div>
                </div>
                <CardTitle className="mt-2">{companyProfile.name}</CardTitle>
                <CardDescription>
                  {companyProfile.description && <span className="text-sm">Description: {companyProfile.description}</span>}
                </CardDescription>
              </CardHeader>
              <CardContent>
                <p className="text-sm text-muted-foreground line-clamp-3">
                  {companyProfile.bio || 'No company description provided'}
                </p>
                {companyProfile.usp && (
                  <div className="mt-2 text-xs text-indigo-600 dark:text-indigo-400 font-medium">
                    USP: {companyProfile.usp}
                  </div>
                )}
                {companyProfile.tone_of_voice && companyProfile.tone_of_voice.style && (
                  <div className="mt-4 p-2 bg-gray-50 dark:bg-gray-800 rounded">
                    <p className="text-xs font-semibold text-gray-700 dark:text-gray-300 mb-1">
                      Tone of Voice:
                    </p>
                    <p className="text-xs text-gray-600 dark:text-gray-400">
                      {companyProfile.tone_of_voice.style}
                    </p>
                  </div>
                )}
              </CardContent>
            </Card>
          ))}
        </div>
      )}

      {/* Create Dialog */}
      <Dialog open={isCreateOpen} onOpenChange={setIsCreateOpen}>
        <DialogContent>
          <DialogHeader>
            <DialogTitle>Add New Company Profile</DialogTitle>
            <DialogDescription>
              Create a new company profile with custom branding and tone settings
            </DialogDescription>
          </DialogHeader>
          <div className="space-y-4">
            <div className="space-y-2">
              <Label htmlFor="name">Company Name</Label>
              <Input
                id="name"
                value={formData.name}
                onChange={(e) => setFormData({ ...formData, name: e.target.value })}
                placeholder="e.g., Goeduitje Creative Agency"
              />
            </div>
            <div className="space-y-2">
              <Label htmlFor="description">Description</Label>
              <Input
                id="description"
                value={formData.description}
                onChange={(e) => setFormData({ ...formData, description: e.target.value })}
                placeholder="e.g., Creative marketing and content agency"
              />
            </div>
            <div className="space-y-2">
              <Label htmlFor="bio">Company Bio</Label>
              <Textarea
                id="bio"
                value={formData.bio}
                onChange={(e) => setFormData({ ...formData, bio: e.target.value })}
                placeholder="Company history and background..."
                rows={3}
              />
            </div>
            <div className="space-y-2">
              <Label htmlFor="usp">Unique Selling Proposition</Label>
              <Input
                id="usp"
                value={formData.usp}
                onChange={(e) => setFormData({ ...formData, usp: e.target.value })}
                placeholder="What makes this company special..."
              />
            </div>
            <div className="space-y-2">
              <Label htmlFor="vision">Vision</Label>
              <Textarea
                id="vision"
                value={formData.vision}
                onChange={(e) => setFormData({ ...formData, vision: e.target.value })}
                placeholder="Company's vision and goals..."
                rows={2}
              />
            </div>
            <div className="space-y-2">
              <Label>Tone of Voice</Label>
              <Input
                placeholder="Style (e.g., Energetic, Professional)"
                value={formData.tone_of_voice.style}
                onChange={(e) => setFormData({
                  ...formData,
                  tone_of_voice: { ...formData.tone_of_voice, style: e.target.value }
                })}
                className="mb-2"
              />
              <Input
                placeholder="Language (e.g., English, Dutch)"
                value={formData.tone_of_voice.language}
                onChange={(e) => setFormData({
                  ...formData,
                  tone_of_voice: { ...formData.tone_of_voice, language: e.target.value }
                })}
                className="mb-2"
              />
              <Input
                placeholder="Personality (e.g., Charismatic, Bold)"
                value={formData.tone_of_voice.personality}
                onChange={(e) => setFormData({
                  ...formData,
                  tone_of_voice: { ...formData.tone_of_voice, personality: e.target.value }
                })}
              />
            </div>
          </div>
          <DialogFooter>
            <Button variant="outline" onClick={() => setIsCreateOpen(false)}>
              Cancel
            </Button>
            <Button onClick={handleCreate} disabled={createCompanyProfile.isPending}>
              {createCompanyProfile.isPending ? 'Creating...' : 'Create Company Profile'}
            </Button>
          </DialogFooter>
        </DialogContent>
      </Dialog>

      {/* Edit Dialog */}
      <Dialog open={!!editingCompanyProfile} onOpenChange={() => setEditingCompanyProfile(null)}>
        <DialogContent>
          <DialogHeader>
            <DialogTitle>Edit Company Profile</DialogTitle>
            <DialogDescription>Update company profile information</DialogDescription>
          </DialogHeader>
          <div className="space-y-4">
            <div className="space-y-2">
              <Label htmlFor="edit-name">Company Name</Label>
              <Input
                id="edit-name"
                value={formData.name}
                onChange={(e) => setFormData({ ...formData, name: e.target.value })}
              />
            </div>
            <div className="space-y-2">
              <Label htmlFor="edit-description">Description</Label>
              <Input
                id="edit-description"
                value={formData.description}
                onChange={(e) => setFormData({ ...formData, description: e.target.value })}
              />
            </div>
            <div className="space-y-2">
              <Label htmlFor="edit-bio">Company Bio</Label>
              <Textarea
                id="edit-bio"
                value={formData.bio}
                onChange={(e) => setFormData({ ...formData, bio: e.target.value })}
                rows={3}
              />
            </div>
            <div className="space-y-2">
              <Label htmlFor="edit-usp">Unique Selling Proposition</Label>
              <Input
                id="edit-usp"
                value={formData.usp}
                onChange={(e) => setFormData({ ...formData, usp: e.target.value })}
              />
            </div>
            <div className="space-y-2">
              <Label htmlFor="edit-vision">Vision</Label>
              <Textarea
                id="edit-vision"
                value={formData.vision}
                onChange={(e) => setFormData({ ...formData, vision: e.target.value })}
                rows={2}
              />
            </div>
            <div className="space-y-2">
              <Label>Tone of Voice</Label>
              <Input
                placeholder="Style"
                value={formData.tone_of_voice.style}
                onChange={(e) => setFormData({
                  ...formData,
                  tone_of_voice: { ...formData.tone_of_voice, style: e.target.value }
                })}
                className="mb-2"
              />
              <Input
                placeholder="Language"
                value={formData.tone_of_voice.language}
                onChange={(e) => setFormData({
                  ...formData,
                  tone_of_voice: { ...formData.tone_of_voice, language: e.target.value }
                })}
                className="mb-2"
              />
              <Input
                placeholder="Personality"
                value={formData.tone_of_voice.personality}
                onChange={(e) => setFormData({
                  ...formData,
                  tone_of_voice: { ...formData.tone_of_voice, personality: e.target.value }
                })}
              />
            </div>
          </div>
          <DialogFooter>
            <Button variant="outline" onClick={() => setEditingCompanyProfile(null)}>
              Cancel
            </Button>
            <Button onClick={handleUpdate} disabled={updateCompanyProfile.isPending}>
              {updateCompanyProfile.isPending ? 'Updating...' : 'Update Company Profile'}
            </Button>
          </DialogFooter>
        </DialogContent>
      </Dialog>

      {/* Delete Confirmation */}
      <AlertDialog open={!!deletingCompanyProfile} onOpenChange={() => setDeletingCompanyProfile(null)}>
        <AlertDialogContent>
          <AlertDialogHeader>
            <AlertDialogTitle>Are you sure?</AlertDialogTitle>
            <AlertDialogDescription>
              This will permanently delete the company profile "{deletingCompanyProfile?.name}" and all associated
              content. This action cannot be undone.
            </AlertDialogDescription>
          </AlertDialogHeader>
          <AlertDialogFooter>
            <AlertDialogCancel>Cancel</AlertDialogCancel>
            <AlertDialogAction
              onClick={handleDelete}
              className="bg-red-600 hover:bg-red-700"
            >
              Delete Company Profile
            </AlertDialogAction>
          </AlertDialogFooter>
        </AlertDialogContent>
      </AlertDialog>
    </div>
  )
}