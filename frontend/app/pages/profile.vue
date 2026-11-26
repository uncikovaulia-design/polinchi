<template>
  <div class="polinchi-shop">
    <!-- ТУТ ВСТАВЬ СВОЮ ШАПКУ -->
    <header class="border-bottom bg-white">
      <!-- ... твой код шапки ... -->
    </header>

    <div class="container my-5 py-5">
      <div class="row justify-content-center">
        <div class="col-md-8 col-lg-6">
          
          <h1 class="text-center mb-5" style="font-family: 'Cormorant Garamond', serif; font-size: 3rem; letter-spacing: 3px;">
            ЛИЧНЫЙ КАБИНЕТ
          </h1>

          <!-- Если пользователь не вошел (защита) -->
          <div v-if="!token" class="text-center py-5">
            <h3 class="text-muted mb-4">Вы не авторизованы</h3>
            <NuxtLink to="/login" class="btn btn-dark rounded-0 px-5 py-3 text-uppercase">Войти в аккаунт</NuxtLink>
          </div>

          <!-- Если вошел -->
          <div v-else class="card border-0 shadow-sm rounded-0">
            <div class="card-body p-5 text-center">
              <div class="mb-4">
                <i class="bi bi-person-circle text-secondary" style="font-size: 5rem;"></i>
              </div>
              <h2 class="mb-3" style="font-family: 'Cormorant Garamond', serif;">Здравствуйте, {{ username }}!</h2>
              <p class="text-muted mb-5">Добро пожаловать в ваш личный кабинет POLINCHI.</p>
              
              <!-- Заглушки для будущих разделов -->
              <div class="row text-center mb-5">
                <div class="col-6 border-end">
                  <h5 class="text-muted" style="font-size: 0.9rem; text-transform: uppercase;">Мои заказы</h5>
                  <p class="text-muted small">У вас пока нет заказов</p>
                </div>
                <div class="col-6">
                  <h5 class="text-muted" style="font-size: 0.9rem; text-transform: uppercase;">Избранное</h5>
                  <p class="text-muted small">Список пуст</p>
                </div>
              </div>

              <button @click="logout" class="btn btn-outline-dark rounded-0 w-100 py-3 text-uppercase" style="letter-spacing: 2px;">
                Выйти из аккаунта
              </button>
            </div>
          </div>

        </div>
      </div>
    </div>

    <!-- ТУТ ВСТАВЬ СВОЙ ПОДВАЛ -->
    <footer class="text-center py-5 border-top bg-white">
        <p class="text-muted small mb-0">&copy; 2024 POLINCHI. Все права защищены.</p>
    </footer>
  </div>
</template>

<script setup>
import { useAuth } from '~/composables/useAuth'

const { token, username, logout } = useAuth()
</script>

<style scoped>
.polinchi-shop {
    font-family: 'Helvetica Neue', Arial, sans-serif;
    background-color: #faf9f6;
    min-height: 100vh;
}
</style>