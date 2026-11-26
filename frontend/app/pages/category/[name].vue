<template>
  <div class="polinchi-shop">
    <!-- ШАПКА (вставь сюда свою шапку из index.vue) -->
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

    <div class="container text-center mt-5 mb-4">
      <h1 class="text-uppercase" style="font-family: 'Cormorant Garamond', serif; font-size: 3rem; letter-spacing: 4px;">
        {{ categoryName }}
      </h1>
    </div>

    <div class="container mb-5">
      <div v-if="pending" class="text-center my-5">Загрузка...</div>
      
            <div v-else class="row justify-content-center">
        <div v-for="post in posts" :key="post.id" class="col-lg-4 col-md-6 mb-4">
          <div class="card h-100 border-0 shadow-sm product-card">
            
            <!-- 👇 ВОТ ЗДЕСЬ МЫ ДОБАВИЛИ getImageUrl 👇 -->
            <img v-if="post.image" :src="getImageUrl(post.image)" class="card-img-top" style="height: 350px; object-fit: cover;">
            
            <!-- Заглушка, если картинки нет -->
            <div v-else class="bg-light d-flex align-items-center justify-content-center" style="height: 350px;">
              <span class="text-muted">Нет фото</span>
            </div>
            
            <div class="card-body text-center d-flex flex-column">
              <h4 style="font-family: 'Cormorant Garamond', serif; font-size: 1.8rem;">{{ post.title }}</h4>
              <p class="text-muted mb-4" style="flex-grow: 1;">{{ post.content }}</p>
              
              <!-- Кнопка "Подробнее" -->
              <a href="#" class="btn btn-outline-dark rounded-0 text-uppercase" style="letter-spacing: 2px; font-size: 0.8rem;">Подробнее</a>
            </div>
          </div>
        </div>
      </div>

      <!-- Если массив пустой, покажем сообщение -->
      <div v-if="!pending && posts.length === 0" class="text-center text-danger my-5">
        Ошибка: Посты не загрузились (массив пуст).
      </div>
    </div>
    
    <!-- ПОДВАЛ (вставь сюда свой подвал) -->
    <footer class="text-center py-5 border-top bg-white">
        <p class="text-muted small mb-0">&copy; 2024 POLINCHI. Все права защищены.</p>
    </footer>
  </div>
</template>

<script setup>
const route = useRoute()

// Расшифровываем название категории (на случай если там спецсимволы)
const categoryName = ref(decodeURIComponent(route.params.name))

// Делаем запрос
const { data, pending } = await useFetch('http://127.0.0.1:8000/api/posts/', {
  query: { tag: categoryName.value },
  lazy: true,
  server: false
})

// Безопасно извлекаем массив постов
const posts = computed(() => {
  if (!data.value) return []
  // Если пагинация вернула объект с results
  if (data.value.results) return data.value.results
  // Если вернулся просто массив
  if (Array.isArray(data.value)) return data.value
  return []
})
// Функция для правильного пути к картинке
const getImageUrl = (path) => {
  if (!path) return null
  // Если путь уже полный (начинается с http), возвращаем как есть
  if (path.startsWith('http')) return path
  // Если путь короткий (начинается с /media/...), добавляем адрес Django
  return `http://127.0.0.1:8000${path}`
}
</script>