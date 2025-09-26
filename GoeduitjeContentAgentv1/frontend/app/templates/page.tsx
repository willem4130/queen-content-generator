'use client'

import { useState } from 'react'
import { Plus, Edit2, Trash2, FileText, Folder } from 'lucide-react'
import { Button } from '@/components/ui/button'
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card'
import { Dialog, DialogContent, DialogDescription, DialogFooter, DialogHeader, DialogTitle } from '@/components/ui/dialog'
import { Input } from '@/components/ui/input'
import { Label } from '@/components/ui/label'
import { Textarea } from '@/components/ui/textarea'
import { useCategories, useCreateCategory, useTemplates, useCreateTemplate, useDeleteTemplate } from '@/hooks/use-api'
import { Tabs, TabsContent, TabsList, TabsTrigger } from '@/components/ui/tabs'

export default function TemplatesPage() {
  const { data: categories, isLoading: categoriesLoading } = useCategories()
  const { data: templates, isLoading: templatesLoading } = useTemplates()
  const createCategory = useCreateCategory()
  const createTemplate = useCreateTemplate()
  const deleteTemplate = useDeleteTemplate()

  const [selectedCategory, setSelectedCategory] = useState<number | null>(null)
  const [isCreateCategoryOpen, setIsCreateCategoryOpen] = useState(false)
  const [isCreateTemplateOpen, setIsCreateTemplateOpen] = useState(false)

  const [categoryForm, setCategoryForm] = useState({
    name: '',
    description: '',
  })

  const [templateForm, setTemplateForm] = useState({
    name: '',
    category_id: 0,
    structure: '',
    variables: [],
    example_output: '',
  })

  const handleCreateCategory = () => {
    createCategory.mutate(categoryForm, {
      onSuccess: () => {
        setIsCreateCategoryOpen(false)
        setCategoryForm({ name: '', description: '' })
      },
    })
  }

  const handleCreateTemplate = () => {
    createTemplate.mutate(
      { ...templateForm, category_id: selectedCategory || templateForm.category_id },
      {
        onSuccess: () => {
          setIsCreateTemplateOpen(false)
          setTemplateForm({
            name: '',
            category_id: 0,
            structure: '',
            variables: [],
            example_output: '',
          })
        },
      }
    )
  }

  const filteredTemplates = selectedCategory
    ? templates?.filter((t: any) => t.category_id === selectedCategory)
    : templates

  return (
    <div className="container mx-auto px-4 py-8">
      <div className="flex justify-between items-center mb-8">
        <div>
          <h1 className="text-3xl font-bold text-foreground">Template Studio</h1>
          <p className="text-muted-foreground mt-2">
            Design post categories and content templates with CRUD operations
          </p>
        </div>
        <div className="flex gap-2">
          <Button variant="outline" onClick={() => setIsCreateCategoryOpen(true)}>
            <Folder className="h-4 w-4 mr-2" />
            Add Category
          </Button>
          <Button onClick={() => setIsCreateTemplateOpen(true)}>
            <Plus className="h-4 w-4 mr-2" />
            Add Template
          </Button>
        </div>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-4 gap-6">
        {/* Categories Sidebar */}
        <div className="lg:col-span-1">
          <Card>
            <CardHeader>
              <CardTitle>Categories</CardTitle>
            </CardHeader>
            <CardContent className="p-0">
              <div className="space-y-1">
                <Button
                  variant={selectedCategory === null ? 'secondary' : 'ghost'}
                  className="w-full justify-start"
                  onClick={() => setSelectedCategory(null)}
                >
                  All Templates
                </Button>
                {categories?.map((category: any) => (
                  <Button
                    key={category.id}
                    variant={selectedCategory === category.id ? 'secondary' : 'ghost'}
                    className="w-full justify-start"
                    onClick={() => setSelectedCategory(category.id)}
                  >
                    {category.name}
                  </Button>
                ))}
              </div>
            </CardContent>
          </Card>
        </div>

        {/* Templates Grid */}
        <div className="lg:col-span-3">
          {templatesLoading ? (
            <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
              {[1, 2, 3, 4].map((i) => (
                <Card key={i} className="animate-pulse">
                  <CardHeader>
                    <div className="h-6 bg-gray-200 rounded w-3/4" />
                    <div className="h-4 bg-gray-200 rounded w-full mt-2" />
                  </CardHeader>
                </Card>
              ))}
            </div>
          ) : filteredTemplates?.length === 0 ? (
            <Card className="text-center py-12">
              <CardContent>
                <FileText className="h-12 w-12 text-gray-400 mx-auto mb-4" />
                <h3 className="text-lg font-semibold mb-2">No templates found</h3>
                <p className="text-muted-foreground mb-4">
                  {selectedCategory
                    ? 'No templates in this category yet'
                    : 'Get started by creating your first template'}
                </p>
                <Button onClick={() => setIsCreateTemplateOpen(true)}>
                  <Plus className="h-4 w-4 mr-2" />
                  Create Template
                </Button>
              </CardContent>
            </Card>
          ) : (
            <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
              {filteredTemplates?.map((template: any) => (
                <Card key={template.id} className="hover:shadow-lg transition-shadow">
                  <CardHeader>
                    <div className="flex justify-between items-start">
                      <FileText className="h-6 w-6 text-green-600 dark:text-green-400" />
                      <Button
                        variant="ghost"
                        size="icon"
                        onClick={() => deleteTemplate.mutate(template.id)}
                      >
                        <Trash2 className="h-4 w-4" />
                      </Button>
                    </div>
                    <CardTitle className="mt-2">{template.name}</CardTitle>
                    <CardDescription>
                      Category: {categories?.find((c: any) => c.id === template.category_id)?.name || 'Unknown'}
                    </CardDescription>
                  </CardHeader>
                  <CardContent>
                    <div className="space-y-2">
                      <div className="text-sm">
                        <span className="font-semibold">Variables:</span>{' '}
                        {template.variables?.join(', ') || 'None'}
                      </div>
                      {template.example_output && (
                        <div className="p-2 bg-gray-50 dark:bg-gray-800 rounded text-xs">
                          {template.example_output.substring(0, 100)}...
                        </div>
                      )}
                    </div>
                  </CardContent>
                </Card>
              ))}
            </div>
          )}
        </div>
      </div>

      {/* Create Category Dialog */}
      <Dialog open={isCreateCategoryOpen} onOpenChange={setIsCreateCategoryOpen}>
        <DialogContent>
          <DialogHeader>
            <DialogTitle>Create New Category</DialogTitle>
            <DialogDescription>Add a new template category for organizing your content</DialogDescription>
          </DialogHeader>
          <div className="space-y-4">
            <div className="space-y-2">
              <Label htmlFor="category-name">Category Name</Label>
              <Input
                id="category-name"
                value={categoryForm.name}
                onChange={(e) => setCategoryForm({ ...categoryForm, name: e.target.value })}
                placeholder="e.g., Concert Announcements"
              />
            </div>
            <div className="space-y-2">
              <Label htmlFor="category-description">Description</Label>
              <Textarea
                id="category-description"
                value={categoryForm.description}
                onChange={(e) => setCategoryForm({ ...categoryForm, description: e.target.value })}
                placeholder="Brief description of this category..."
                rows={3}
              />
            </div>
          </div>
          <DialogFooter>
            <Button variant="outline" onClick={() => setIsCreateCategoryOpen(false)}>
              Cancel
            </Button>
            <Button onClick={handleCreateCategory} disabled={createCategory.isPending}>
              {createCategory.isPending ? 'Creating...' : 'Create Category'}
            </Button>
          </DialogFooter>
        </DialogContent>
      </Dialog>

      {/* Create Template Dialog */}
      <Dialog open={isCreateTemplateOpen} onOpenChange={setIsCreateTemplateOpen}>
        <DialogContent className="max-w-2xl">
          <DialogHeader>
            <DialogTitle>Create New Template</DialogTitle>
            <DialogDescription>Design a new content template with variables</DialogDescription>
          </DialogHeader>
          <div className="space-y-4">
            <div className="space-y-2">
              <Label htmlFor="template-name">Template Name</Label>
              <Input
                id="template-name"
                value={templateForm.name}
                onChange={(e) => setTemplateForm({ ...templateForm, name: e.target.value })}
                placeholder="e.g., Weekend Show Announcement"
              />
            </div>
            <div className="space-y-2">
              <Label htmlFor="template-category">Category</Label>
              <select
                id="template-category"
                className="w-full p-2 border rounded"
                value={templateForm.category_id}
                onChange={(e) => setTemplateForm({ ...templateForm, category_id: Number(e.target.value) })}
              >
                <option value={0}>Select a category</option>
                {categories?.map((category: any) => (
                  <option key={category.id} value={category.id}>
                    {category.name}
                  </option>
                ))}
              </select>
            </div>
            <div className="space-y-2">
              <Label htmlFor="template-structure">Template Structure</Label>
              <Textarea
                id="template-structure"
                value={templateForm.structure}
                onChange={(e) => setTemplateForm({ ...templateForm, structure: e.target.value })}
                placeholder="Use {variable} for dynamic content..."
                rows={5}
              />
            </div>
            <div className="space-y-2">
              <Label htmlFor="template-example">Example Output</Label>
              <Textarea
                id="template-example"
                value={templateForm.example_output}
                onChange={(e) => setTemplateForm({ ...templateForm, example_output: e.target.value })}
                placeholder="Show an example of the generated content..."
                rows={3}
              />
            </div>
          </div>
          <DialogFooter>
            <Button variant="outline" onClick={() => setIsCreateTemplateOpen(false)}>
              Cancel
            </Button>
            <Button onClick={handleCreateTemplate} disabled={createTemplate.isPending}>
              {createTemplate.isPending ? 'Creating...' : 'Create Template'}
            </Button>
          </DialogFooter>
        </DialogContent>
      </Dialog>
    </div>
  )
}