<template>
  <div class="polinchi-shop">
     <header class="border-bottom bg-white">
       <div class="container py-3 d-flex justify-content-between align-items-center">
        <!-- Локация -->
        <div class="location text-uppercase d-flex align-items-center hover-zoom" style="font-family: 'Cormorant Garamond', serif; font-size: 1.3rem; font-weight: 600; letter-spacing: 1px; width: 180px; white-space: nowrap; cursor: default;">
          <i class="bi bi-geo-alt-fill me-2"></i> Россия
        </div>
        
       <!-- Логотип -->
        <div class="logo d-flex justify-content-center align-items-center gap-3">
            <h1 class="mb-0" style="font-family: 'Cormorant Garamond', serif; letter-spacing: 4px; font-weight: normal; font-size: 4rem;">POLINCHI</h1>
            <img src="/img/logo.png" alt="logo" style="height: 80px;">
        </div>
        
                     <!-- Правая часть: Поиск, Кнопка и Иконки -->
        <div class="d-flex align-items-center justify-content-end gap-3" style="width: 280px;">
          
          <!-- Иконка поиска (ведет на страницу /search) -->
          <NuxtLink to="/search" class="text-dark text-decoration-none hover-zoom" style="font-size: 1.2rem;">
            <i class="bi bi-search"></i>
          </NuxtLink>

          <!-- Кнопка "Написать нам" -->
          <NuxtLink to="/contact" class="text-dark text-decoration-none text-uppercase hover-zoom ms-2" style="font-family: 'Cormorant Garamond', serif; font-size: 1.2rem; letter-spacing: 1.5px; white-space: nowrap;">
            Написать нам
          </NuxtLink>

                    <!-- Иконки профиля и сумки -->
          <div class="icons d-flex gap-3 align-items-center ms-2">
            <a href="#" class="text-dark text-decoration-none header-icon hover-zoom">
              <i class="bi bi-bag"></i>
            </a>
            
            <!-- ЕСЛИ АВТОРИЗОВАН: Показываем имя и выход -->
            <div v-if="token" class="d-flex align-items-center gap-2">
              <span class="text-dark" style="font-family: 'Cormorant Garamond', serif; font-size: 1.1rem;">{{ username }}</span>
              <button @click="logout" class="btn btn-sm btn-outline-dark rounded-0" style="font-size: 0.7rem;">Выход</button>
            </div>
            
            <!-- ЕСЛИ НЕ АВТОРИЗОВАН: Показываем иконку человечка -->
            <NuxtLink v-else to="/login" class="text-dark text-decoration-none header-icon hover-zoom">
              <i class="bi bi-person"></i>
            </NuxtLink>
          </div>
          
        </div>
      </div>

      <!-- Нижняя строка: Меню -->
      <nav class="container-fluid pb-3 d-flex justify-content-center" style="gap: 9rem; font-size: 1.1rem; letter-spacing: 1.5px; font-family: 'Cormorant Garamond', sans-serif;">
          <a href="#" class="text-dark text-decoration-none text-uppercase hover-zoom">новинки</a>
          <a href="#" class="text-dark text-decoration-none text-uppercase hover-zoom">каталог</a>
          <a href="#" class="text-dark text-decoration-none text-uppercase hover-zoom">золото</a>
          <a href="#" class="text-dark text-decoration-none text-uppercase hover-zoom">серебро</a>
          <a href="#" class="text-dark text-decoration-none text-uppercase hover-zoom">для мужчин</a>
          <a href="#" class="text-dark text-decoration-none text-uppercase hover-zoom">скидки</a>
      </nav>
    </header>
    
    <div class="container my-5 py-5">
      <div class="row justify-content-center">
        <div class="col-md-5">
          <h1 class="text-center mb-4" style="font-family: 'Cormorant Garamond', serif; font-size: 3rem;">РЕГИСТРАЦИЯ</h1>
          
          <form @submit.prevent="handleRegister">
            <div class="mb-3">
              <label class="form-label">Имя пользователя</label>
              <input v-model="form.username" type="text" class="form-control rounded-0" required>
            </div>
            <div class="mb-4">
              <label class="form-label">Пароль</label>
              <input v-model="form.password" type="password" class="form-control rounded-0" required>
            </div>
            
            <button type="submit" class="btn btn-dark rounded-0 w-100 py-3 text-uppercase" :disabled="loading">
              {{ loading ? 'Создание...' : 'Создать аккаунт' }}
            </button>
            
            <div v-if="error" class="alert alert-danger mt-3 rounded-0 text-center">{{ error }}</div>
            <div v-if="success" class="alert alert-success mt-3 rounded-0 text-center">{{ success }}</div>
          </form>
        </div>
      </div>
    </div>
    
    <footer class="text-center py-5 border-top bg-white">
        <p class="text-muted small mb-0">&copy; 2024 POLINCHI. Все права защищены.</p>
    </footer>
  </div>
</template>

<script setup>
const form = ref({ username: '', password: '' })
const loading = ref(false)
const error = ref('')
const success = ref('')

const handleRegister = async () => {
  loading.value = true
  error.value = ''
  success.value = ''
  
  try {
    await $fetch('https://polinchi-backend.onrender.com/api/register/', {
      method: 'POST',
      body: form.value
    })
    success.value = 'Аккаунт создан! Перенаправляем на вход...'
    setTimeout(() => {
      navigateTo('/login')
    }, 2000)
  } catch (e) {
    error.value = 'Ошибка. Возможно, такое имя уже занято.'
  } finally {
    loading.value = false
  }
}
</script>

<style scoped>
.polinchi-shop { background-color: #faf9f6; min-height: 100vh; font-family: 'Helvetica Neue', sans-serif; }
</style>