export const useApi = () => {
  const config = useRuntimeConfig()
  const API_BASE =
    config.public.apiBase ||
    import.meta.env.NUXT_PUBLIC_API_BASE_URL


  const extractText = async (formData: FormData) => {
    const res = await fetch(`${API_BASE}/extract`, {
      method: 'POST',
      body: formData
    })
  
    if (!res.ok) {
        throw new Error('Failed to extract text')
      }

      return await res.json()
    }

  return { extractText }
}
