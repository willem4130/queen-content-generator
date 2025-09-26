import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query'
import { apiClient, createApiKey } from '@/lib/api'
import { useToast } from './use-toast'

// Authentication hooks
export function useAuth() {
  return useQuery({
    queryKey: createApiKey('/auth/me'),
    queryFn: () => apiClient.getMe(),
    retry: false,
    staleTime: 5 * 60 * 1000, // 5 minutes
  })
}

export function useLogin() {
  const queryClient = useQueryClient()
  const { toast } = useToast()

  return useMutation({
    mutationFn: (data: { username: string; password: string }) =>
      apiClient.login(data),
    onSuccess: (data) => {
      localStorage.setItem('access_token', data.access_token)
      queryClient.invalidateQueries({ queryKey: createApiKey('/auth/me') })
      toast({
        title: 'Success',
        description: 'Logged in successfully',
      })
    },
    onError: (error) => {
      toast({
        title: 'Error',
        description: error.message,
        variant: 'destructive',
      })
    },
  })
}

export function useRegister() {
  const { toast } = useToast()

  return useMutation({
    mutationFn: (data: { email: string; password: string; full_name?: string }) =>
      apiClient.register(data),
    onSuccess: () => {
      toast({
        title: 'Success',
        description: 'Account created successfully',
      })
    },
    onError: (error) => {
      toast({
        title: 'Error',
        description: error.message,
        variant: 'destructive',
      })
    },
  })
}

// Company Profile hooks
export function useBands() {
  return useQuery({
    queryKey: createApiKey('/bands'),
    queryFn: () => apiClient.getBands(),
    staleTime: 2 * 60 * 1000, // 2 minutes
  })
}

export function useBand(id: number) {
  return useQuery({
    queryKey: createApiKey('/bands', { id }),
    queryFn: () => apiClient.getBand(id),
    enabled: !!id,
    staleTime: 2 * 60 * 1000,
  })
}

export function useCreateBand() {
  const queryClient = useQueryClient()
  const { toast } = useToast()

  return useMutation({
    mutationFn: (data: any) => apiClient.createBand(data),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: createApiKey('/bands') })
      toast({
        title: 'Success',
        description: 'Company Profile created successfully',
      })
    },
    onError: (error) => {
      toast({
        title: 'Error',
        description: error.message,
        variant: 'destructive',
      })
    },
  })
}

export function useUpdateBand() {
  const queryClient = useQueryClient()
  const { toast } = useToast()

  return useMutation({
    mutationFn: ({ id, data }: { id: number; data: any }) =>
      apiClient.updateBand(id, data),
    onSuccess: (_, { id }) => {
      queryClient.invalidateQueries({ queryKey: createApiKey('/bands') })
      queryClient.invalidateQueries({ queryKey: createApiKey('/bands', { id }) })
      toast({
        title: 'Success',
        description: 'Company Profile updated successfully',
      })
    },
    onError: (error) => {
      toast({
        title: 'Error',
        description: error.message,
        variant: 'destructive',
      })
    },
  })
}

export function useDeleteBand() {
  const queryClient = useQueryClient()
  const { toast } = useToast()

  return useMutation({
    mutationFn: (id: number) => apiClient.deleteBand(id),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: createApiKey('/bands') })
      toast({
        title: 'Success',
        description: 'Company Profile deleted successfully',
      })
    },
    onError: (error) => {
      toast({
        title: 'Error',
        description: error.message,
        variant: 'destructive',
      })
    },
  })
}

// Template hooks
export function useCategories() {
  return useQuery({
    queryKey: createApiKey('/templates/categories'),
    queryFn: () => apiClient.getCategories(),
    staleTime: 5 * 60 * 1000, // 5 minutes
  })
}

export function useCategory(id: number) {
  return useQuery({
    queryKey: createApiKey('/templates/categories', { id }),
    queryFn: () => apiClient.getCategory(id),
    enabled: !!id,
    staleTime: 5 * 60 * 1000,
  })
}

export function useCreateCategory() {
  const queryClient = useQueryClient()
  const { toast } = useToast()

  return useMutation({
    mutationFn: (data: any) => apiClient.createCategory(data),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: createApiKey('/templates/categories') })
      toast({
        title: 'Success',
        description: 'Category created successfully',
      })
    },
    onError: (error) => {
      toast({
        title: 'Error',
        description: error.message,
        variant: 'destructive',
      })
    },
  })
}

export function useUpdateCategory() {
  const queryClient = useQueryClient()
  const { toast } = useToast()

  return useMutation({
    mutationFn: ({ id, data }: { id: number; data: any }) =>
      apiClient.updateCategory(id, data),
    onSuccess: (_, { id }) => {
      queryClient.invalidateQueries({ queryKey: createApiKey('/templates/categories') })
      queryClient.invalidateQueries({ queryKey: createApiKey('/templates/categories', { id }) })
      toast({
        title: 'Success',
        description: 'Category updated successfully',
      })
    },
    onError: (error) => {
      toast({
        title: 'Error',
        description: error.message,
        variant: 'destructive',
      })
    },
  })
}

export function useDeleteCategory() {
  const queryClient = useQueryClient()
  const { toast } = useToast()

  return useMutation({
    mutationFn: (id: number) => apiClient.deleteCategory(id),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: createApiKey('/templates/categories') })
      toast({
        title: 'Success',
        description: 'Category deleted successfully',
      })
    },
    onError: (error) => {
      toast({
        title: 'Error',
        description: error.message,
        variant: 'destructive',
      })
    },
  })
}

// Template hooks
export function useTemplates(categoryId?: number) {
  return useQuery({
    queryKey: createApiKey('/templates', { categoryId }),
    queryFn: () => apiClient.getTemplates(categoryId),
    staleTime: 5 * 60 * 1000,
  })
}

export function useTemplate(id: number) {
  return useQuery({
    queryKey: createApiKey('/templates', { id }),
    queryFn: () => apiClient.getTemplate(id),
    enabled: !!id,
    staleTime: 5 * 60 * 1000,
  })
}

export function useCreateTemplate() {
  const queryClient = useQueryClient()
  const { toast } = useToast()

  return useMutation({
    mutationFn: (data: any) => apiClient.createTemplate(data),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: createApiKey('/templates') })
      toast({
        title: 'Success',
        description: 'Template created successfully',
      })
    },
    onError: (error) => {
      toast({
        title: 'Error',
        description: error.message,
        variant: 'destructive',
      })
    },
  })
}

export function useUpdateTemplate() {
  const queryClient = useQueryClient()
  const { toast } = useToast()

  return useMutation({
    mutationFn: ({ id, data }: { id: number; data: any }) =>
      apiClient.updateTemplate(id, data),
    onSuccess: (_, { id }) => {
      queryClient.invalidateQueries({ queryKey: createApiKey('/templates') })
      queryClient.invalidateQueries({ queryKey: createApiKey('/templates', { id }) })
      toast({
        title: 'Success',
        description: 'Template updated successfully',
      })
    },
    onError: (error) => {
      toast({
        title: 'Error',
        description: error.message,
        variant: 'destructive',
      })
    },
  })
}

export function useDeleteTemplate() {
  const queryClient = useQueryClient()
  const { toast } = useToast()

  return useMutation({
    mutationFn: (id: number) => apiClient.deleteTemplate(id),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: createApiKey('/templates') })
      toast({
        title: 'Success',
        description: 'Template deleted successfully',
      })
    },
    onError: (error) => {
      toast({
        title: 'Error',
        description: error.message,
        variant: 'destructive',
      })
    },
  })
}

// Content hooks
export function useGenerateContent() {
  const { toast } = useToast()

  return useMutation({
    mutationFn: (data: any) => apiClient.generateContent(data),
    onSuccess: () => {
      toast({
        title: 'Success',
        description: 'Content generated successfully',
      })
    },
    onError: (error) => {
      toast({
        title: 'Error',
        description: error.message,
        variant: 'destructive',
      })
    },
  })
}

export function useBandContent(bandId: number, skip = 0, limit = 100) {
  return useQuery({
    queryKey: createApiKey('/content/band', { bandId, skip, limit }),
    queryFn: () => apiClient.getBandContent(bandId, skip, limit),
    enabled: !!bandId,
    staleTime: 1 * 60 * 1000, // 1 minute
  })
}

export function useContent(id: number) {
  return useQuery({
    queryKey: createApiKey('/content', { id }),
    queryFn: () => apiClient.getContent(id),
    enabled: !!id,
    staleTime: 2 * 60 * 1000,
  })
}

// System hooks
export function useHealth() {
  return useQuery({
    queryKey: createApiKey('/health'),
    queryFn: () => apiClient.getHealth(),
    refetchInterval: 30 * 1000, // 30 seconds
    staleTime: 15 * 1000, // 15 seconds
  })
}