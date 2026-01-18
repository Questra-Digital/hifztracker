export default defineNuxtRouteMiddleware(async () => {
  const { authState, checkAuth } = useAuth()
  
  if (!authState.value.isAuthenticated) {
    await checkAuth()
  }
  
  if (!authState.value.isAuthenticated || !authState.value.isAdmin) {
    return navigateTo('/login')
  }
})
