<template>
  <div class="page">
    <div class="card">
      <HeaderBar />
      <slot />
    </div>
  </div>
</template>

<style scoped>
.page {
  min-height: 100vh;
  display: flex;
  justify-content: center;
  align-items: center;
  background: radial-gradient(circle at top, #111, #000);
}

.card {
  width: 100%;
  max-width: 760px;
  padding: 32px;
  border-radius: 16px;
  background: #0b0b0b;
  box-shadow: 0 0 40px rgba(0, 0, 0, 0.75);
}
</style>
