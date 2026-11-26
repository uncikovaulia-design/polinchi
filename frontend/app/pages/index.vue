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

    <!-- ГЛАВНЫЙ БАННЕР -->
    <section class="hero-section">
      <div class="container h-100 d-flex align-items-center">
        <div class="row w-100">
          <div class="col-md-7">
            <h2 class="hero-title">
              POLINCHI - ВНИМАНИЕ<br>
              К СЕБЕ И БЛИЗКИМ
            </h2>
          </div>
        </div>
      </div>
    </section>

    <!-- НОВАЯ СЕКЦИЯ КАТАЛОГА -->
    <section class="catalog-section">
      
      <!-- Верхний баннер -->
      <div class="text-center pt-5 pb-4">
        <h4 style="font-family: 'Cormorant Garamond', serif; font-size: 2rem; font-weight: 400;">New collection by YULIYA YUNCHIKOVA</h4>
      </div>

      <!-- Полоска с фото (Карусель) -->
      <div class="image-strip d-flex w-100">
        <img src="/img/1.jpg" class="strip-img" alt="1">
        <img src="/img/2.jpg" class="strip-img" alt="2">
        <img src="/img/3.jpg" class="strip-img" alt="3">
        <img src="/img/4.jpg" class="strip-img" alt="4">
        <img src="/img/5.jpg" class="strip-img" alt="5">
        <img src="/img/6.jpg" class="strip-img" alt="6">
      </div>

      <!-- Кнопка VIEW и первая стрелка -->
      <div class="container position-relative my-5">
        <div class="text-center">
          <button class="btn btn-outline-dark rounded-0 px-5 py-2" style="font-family: 'Cormorant Garamond', serif; letter-spacing: 3px; font-size: 1.2rem; border-color: #b89c79; color: #b89c79;">VIEW</button>
        </div>
        
        <!-- Первая стрелка скролла (на уровне кнопки VIEW) -->
        <div class="scroll-arrow-view d-none d-lg-block" style="position: absolute; right: -20px; top: 50%; transform: translateY(-50%);">
          <a href="#" class="text-dark text-decoration-none opacity-75 hover-zoom"><i class="bi bi-arrow-up-circle fs-3" style="font-weight: 300;"></i></a>
        </div>
      </div>

     <!-- Сетка КАТАЛОГ -->
      <div class="container text-center pb-5 position-relative">
        <h2 class="mb-5" style="font-family: 'Cormorant Garamond', serif; letter-spacing: 4px; font-size: 2.5rem;">КАТАЛОГ</h2>
        
               <div class="row justify-content-center align-items-start">
          
          <!-- ЛЕВАЯ КОЛОНКА: серьги + кольца -->
          <div class="col-6 col-md-4">
            <!-- Обернули в NuxtLink и передали тег в ссылку -->
            <NuxtLink to="/category/серьги" class="text-decoration-none text-dark d-block mb-5">
              <img src="/img/7.jpg" class="img-fluid mb-3 catalog-img-zoom" style="height: 200px; object-fit: contain;" alt="Серьги">
              <p style="font-family: 'Cormorant Garamond', serif; font-size: 1.4rem;">серьги</p>
            </NuxtLink>
            
            <NuxtLink to="/category/кольца" class="text-decoration-none text-dark d-block mb-5">
              <img src="/img/10.jpg" class="img-fluid mb-3 catalog-img-zoom" style="height: 200px; object-fit: contain;" alt="Кольца">
              <p style="font-family: 'Cormorant Garamond', serif; font-size: 1.4rem;">кольца</p>
            </NuxtLink>
          </div>
          
          <!-- ЦЕНТРАЛЬНАЯ КОЛОНКА: цепочки -->
          <div class="col-6 col-md-4">
            <NuxtLink to="/category/цепочки" class="text-decoration-none text-dark d-block">
              <img src="/img/8.jpg" class="img-fluid mb-3 catalog-img-zoom" style="height: 550px; object-fit: contain;" alt="Цепочки">
              <p style="font-family: 'Cormorant Garamond', serif; font-size: 1.4rem;">цепочки</p>
            </NuxtLink>
          </div>
          
          <!-- ПРАВАЯ КОЛОНКА: аксессуары + браслеты -->
          <div class="col-6 col-md-4">
            <NuxtLink to="/category/аксессуары" class="text-decoration-none text-dark d-block mb-5">
              <img src="/img/9.jpg" class="img-fluid mb-3 catalog-img-zoom" style="height: 200px; object-fit: contain;" alt="Аксессуары">
              <p style="font-family: 'Cormorant Garamond', serif; font-size: 1.4rem;">аксессуары</p>
            </NuxtLink>
            
            <NuxtLink to="/category/браслеты" class="text-decoration-none text-dark d-block mb-5">
              <img src="/img/11.jpg" class="img-fluid mb-3 catalog-img-zoom" style="height: 200px; object-fit: contain;" alt="Браслеты">
              <p style="font-family: 'Cormorant Garamond', serif; font-size: 1.4rem;">браслеты</p>
            </NuxtLink>
          </div>
          
        </div>

        <!-- Сетка ЗОЛОТО -->
        <div class="container position-relative">
          <div class="position-relative">
            <h2 class="mb-5 mt-4" style="font-family: 'Cormorant Garamond', serif; letter-spacing: 4px; font-size: 2.5rem;">ЗОЛОТО</h2>
            
            <!-- Вторая стрелка скролла (на уровне слова ЗОЛОТО) -->
            <div class="scroll-arrow-gold d-none d-lg-block" style="position: absolute; right: -20px; top: 0;">
              <a href="#" class="text-dark text-decoration-none opacity-75 hover-zoom"><i class="bi bi-arrow-up-circle fs-3" style="font-weight: 300;"></i></a>
            </div>
          </div>
        </div>

      </div>
    </section>
    
    <footer class="text-center py-5 border-top bg-white">
        <p class="text-muted small mb-0">&copy; 2024 POLINCHI. Все права защищены.</p>
    </footer>
  </div>
</template>

<script setup>
import { useAuth } from '~/composables/useAuth'
const { token, username, logout } = useAuth()
const { data: postsData, pending } = await useFetch('https://polinchi-backend.onrender.com/api/posts/', {
  lazy: true,
  server: false
})
</script>

<style scoped>
.polinchi-shop {
    font-family: 'Helvetica Neue', Arial, sans-serif;
    background-color: #ffffff;
    min-height: 100vh;
}

.hero-section {
    height: 500px; 
    @media (max-width: 768px) {
        height: 300px;
    }
    background-image: url('/img/hero.jpg');
    background-size: cover; 
    background-position: top center; 
    background-repeat: no-repeat;
    background-color: #8c857d; 
}

.hero-title {
    font-family: 'Cormorant Garamond', serif;
    color: white;
    font-size: clamp(1.8rem, 3vw, 3rem); 
    line-height: 1.3;
    letter-spacing: 1.5px;
    text-shadow: 1px 1px 10px rgba(0,0,0,0.4); 
}

.image-strip {
    overflow: hidden;
    height: 250px;
}

.strip-img {
    width: 16.666%;
    object-fit: cover;
    height: 100%;
    transition: transform 0.3s ease;
}

.strip-img:hover {
    transform: scale(1.05);
}

.btn {
    border-radius: 0 !important;
}

/* --- НОВЫЕ СТИЛИ ДЛЯ УВЕЛИЧЕНИЯ ПРИ НАВЕДЕНИИ --- */

/* Универсальный класс для плавного увеличения */
.hover-zoom {
    transition: transform 0.3s ease;
}
.hover-zoom:hover {
    transform: scale(1.05);
}

/* Увеличенный размер иконок сумки и человека */
.header-icon {
    font-size: 1.5rem !important; 
}

/* Увеличение картинок каталога при наведении */
.catalog-img-zoom {
    transition: transform 0.3s ease;
    cursor: pointer;
}
.catalog-img-zoom:hover {
    transform: scale(1.05);
}

/* Стили для стрелок скролла */
.scroll-arrow-view a,
.scroll-arrow-gold a {
  transition: opacity 0.3s ease, transform 0.3s ease;
}

.scroll-arrow-view a:hover,
.scroll-arrow-gold a:hover {
  opacity: 1 !important;
  transform: scale(1.1);
}
</style>