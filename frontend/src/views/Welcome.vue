<template>
  <ion-page class="splash-page">
    <ion-content class="no-padding">
      <img :src="splashImage" alt="Welcome Image" class="full-image" />
    </ion-content>
  </ion-page>
</template>

<script setup lang="ts">
import { onMounted } from 'vue';
import { useRouter } from 'vue-router';

// Vite 방식으로 이미지 경로 지정
const splashImage = new URL('@/assets/splash-image.png', import.meta.url).href;

const router = useRouter();
onMounted(() => {
  setTimeout(() => {
    router.push('/home');
  }, 3000);
});
</script>

<style scoped>
.no-padding {
  --padding-top: 0;
  --padding-bottom: 0;
  --padding-start: 0;
  --padding-end: 0;
}

.full-image {
  width: 100vw;
  height: 100vh;
  object-fit: cover;
  display: block;
}
</style>
