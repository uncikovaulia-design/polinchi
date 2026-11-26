export const useAuth = () => {
  // Берем токен из localStorage (чтобы не слетал при обновлении страницы)
  const token = useState('token', () => process.client ? localStorage.getItem('access_token') : null)
  const username = useState('username', () => process.client ? localStorage.getItem('username') : null)

  const login = async (user, pass) => {
    const response = await $fetch('https://polinchi-backend.onrender.com/api/token/', {
      method: 'POST',
      body: { username: user, password: pass }
    })
    
    token.value = response.access
    username.value = user
    
    if (process.client) {
      localStorage.setItem('access_token', response.access)
      localStorage.setItem('refresh_token', response.refresh)
      localStorage.setItem('username', user)
    }
  }

  const logout = () => {
    token.value = null
    username.value = null
    if (process.client) {
      localStorage.removeItem('access_token')
      localStorage.removeItem('refresh_token')
      localStorage.removeItem('username')
    }
    navigateTo('/') // Перекидываем на главную после выхода
  }

  return { token, username, login, logout }
}