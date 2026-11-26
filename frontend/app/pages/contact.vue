<template>
  <div class="polinchi-shop">
    <!-- ШАПКА САЙТА -->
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

            <!-- ЕСЛИ АВТОРИЗОВАН: Иконка ведет в кабинет -->
            <NuxtLink v-if="token" to="/profile" class="text-dark text-decoration-none header-icon hover-zoom" title="Личный кабинет">
              <i class="bi bi-person-check"></i> <!-- Галочка вместо просто человечка -->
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
        <div class="col-md-6 col-lg-5">
          
          <h1 class="text-center mb-4" style="font-family: 'Cormorant Garamond', serif; font-size: 3rem; letter-spacing: 2px;">
            СВЯЗАТЬСЯ С НАМИ
          </h1>
          <p class="text-center text-muted mb-5" style="font-size: 0.9rem;">
            Оставьте сообщение, и мы свяжемся с вами в ближайшее время.
          </p>

          <!-- Форма -->
          <form @submit.prevent="sendMessage">
            
            <div class="mb-3">
              <label class="form-label text-uppercase" style="font-size: 0.75rem; letter-spacing: 1px;">Ваше имя</label>
              <input v-model="form.name" type="text" class="form-control rounded-0" required placeholder="Анна">
            </div>

            <div class="mb-3">
              <label class="form-label text-uppercase" style="font-size: 0.75rem; letter-spacing: 1px;">Email</label>
              <input v-model="form.email" type="email" class="form-control rounded-0" required placeholder="anna@example.com">
            </div>

            <div class="mb-4">
              <label class="form-label text-uppercase" style="font-size: 0.75rem; letter-spacing: 1px;">Сообщение</label>
              <textarea v-model="form.message" class="form-control rounded-0" rows="5" required placeholder="Хочу заказать индивидуальное кольцо..."></textarea>
            </div>

            <!-- Кнопка и сообщения об успехе/ошибке -->
            <button type="submit" class="btn btn-dark rounded-0 w-100 py-3 text-uppercase" style="letter-spacing: 2px;" :disabled="isLoading">
              {{ isLoading ? 'Отправка...' : 'Отправить' }}
            </button>

            <div v-if="successMessage" class="alert alert-success mt-4 rounded-0 text-center">
              {{ successMessage }}
            </div>
            <div v-if="errorMessage" class="alert alert-danger mt-4 rounded-0 text-center">
              {{ errorMessage }}
            </div>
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
const form = ref({
  name: '',
  email: '',
  message: ''
})

const isLoading = ref(false)
const successMessage = ref('')
const errorMessage = ref('')

const sendMessage = async () => {
  isLoading.value = true
  successMessage.value = ''
  errorMessage.value = ''

  try {
    // Отправляем POST-запрос на наш Django API
    await $fetch('https://polinchi-backend.onrender.com/api/contact/', {
      method: 'POST',
      body: form.value
    })
    
    // Если успешно:
    successMessage.value = 'Спасибо! Ваше сообщение отправлено. Мы скоро свяжемся с вами.'
    form.value = { name: '', email: '', message: '' } // Очищаем форму
  } catch (error) {
    errorMessage.value = 'Произошла ошибка при отправке. Пожалуйста, попробуйте позже.'
  } finally {
    isLoading.value = false
  }
}
</script>

<style scoped>
.polinchi-shop {
    font-family: 'Helvetica Neue', Arial, sans-serif;
    background-color: #faf9f6;
    min-height: 100vh;
}
.form-control:focus {
    border-color: #b89c79; /* Твой фирменный цвет */
    box-shadow: none;
}
</style>