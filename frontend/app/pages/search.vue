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
            <a href="#" class="text-dark text-decoration-none header-icon hover-zoom">
              <i class="bi bi-person"></i>
            </a>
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

    <!-- БЛОК ПОИСКА -->
    <div class="container my-5 py-4">
      <h1 class="text-center mb-5" style="font-family: 'Cormorant Garamond', serif; font-size: 3rem; letter-spacing: 3px;">
        ПОИСК
      </h1>

      <!-- Строка поиска -->
      <div class="row justify-content-center mb-5">
        <div class="col-md-8 col-lg-6">
          <form @submit.prevent="performSearch" class="d-flex border-bottom border-dark pb-2">
            <input 
              v-model="searchQuery" 
              type="text" 
              class="form-control border-0 bg-transparent shadow-none" 
              placeholder="Введите название украшения..." 
              style="font-size: 1.2rem; font-family: 'Cormorant Garamond', serif;"
            >
            <button type="submit" class="btn btn-link text-dark text-decoration-none p-0 ms-3">
              <i class="bi bi-search fs-3"></i>
            </button>
          </form>
        </div>
      </div>

      <!-- Результаты поиска -->
      <div v-if="loading" class="text-center text-muted my-5">
        Ищем сокровища...
      </div>

      <div v-else-if="hasSearched">
        
        <!-- Если ничего не найдено -->
        <div v-if="results.length === 0" class="text-center my-5">
          <h4 style="font-family: 'Cormorant Garamond', serif;">По запросу «{{ searchQuery }}» ничего не найдено.</h4>
          <p class="text-muted mt-2">Попробуйте изменить запрос.</p>
        </div>

        <!-- Если есть результаты -->
        <div v-else class="row justify-content-center">
          <div class="col-12 mb-4 text-center text-muted">
            Найдено украшений: {{ results.length }}
          </div>
          
          <div v-for="post in results" :key="post.id" class="col-lg-3 col-md-4 col-sm-6 mb-4">
            <div class="card h-100 border-0 shadow-sm product-card">
              <img v-if="post.image" :src="getImageUrl(post.image)" class="card-img-top" style="height: 250px; object-fit: cover;">
              <div v-else class="bg-light d-flex align-items-center justify-content-center" style="height: 250px;">
                <span class="text-muted">Нет фото</span>
              </div>
              <div class="card-body text-center d-flex flex-column">
                <h5 style="font-family: 'Cormorant Garamond', serif; font-size: 1.4rem;">{{ post.title }}</h5>
                <p class="text-muted mb-3" style="font-size: 0.85rem; flex-grow: 1;">{{ post.content.substring(0, 50) }}...</p>
                <NuxtLink :to="`/post/${post.id}`" class="btn btn-outline-dark rounded-0 w-100 text-uppercase" style="font-size: 0.75rem; letter-spacing: 1px;">Подробнее</NuxtLink>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>

   <footer class="text-center py-5 border-top bg-white">
        <p class="text-muted small mb-0">&copy; 2024 POLINCHI. Все права защищены.</p>
    </footer>
  </div>
</template>

<script setup>
const searchQuery = ref('')
const results = ref([])
const loading = ref(false)
const hasSearched = ref(false) // Флаг, чтобы не показывать "Ничего не найдено" до первого поиска

// Функция поиска
const performSearch = async () => {
  if (!searchQuery.value.trim()) return

  loading.value = true
  hasSearched.value = true

  try {
    // Отправляем запрос к Django. Параметр search фильтрует посты по названию и тексту
    const data = await $fetch(`https://polinchi-backend.onrender.com/api/posts/?search=${searchQuery.value}`)
    results.value = data.results || data // Обрабатываем пагинацию
  } catch (error) {
    console.error('Ошибка поиска:', error)
    results.value = []
  } finally {
    loading.value = false
  }
}

// Функция для картинок
const getImageUrl = (path) => {
  if (!path) return null
  if (path.startsWith('http')) return path
  return `https://polinchi-backend.onrender.com${path}`
}
</script>

<style scoped>
.polinchi-shop {
    font-family: 'Helvetica Neue', Arial, sans-serif;
    background-color: #faf9f6;
    min-height: 100vh;
}
.form-control::placeholder {
    color: #999;
    font-style: italic;
}
.product-card {
    transition: transform 0.3s ease, box-shadow 0.3s ease;
    background-color: #fff;
}
.product-card:hover {
    transform: translateY(-5px);
    box-shadow: 0 10px 20px rgba(0,0,0,0.08) !important;
}
</style>