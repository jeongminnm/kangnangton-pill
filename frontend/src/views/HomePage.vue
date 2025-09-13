<template>
  <ion-page>
    <ion-header>
      <ion-toolbar>
        <ion-title>복용 계획</ion-title>
      </ion-toolbar>
    </ion-header>
    <ion-content :fullscreen="true" class="ion-padding">
      <h1>반가워요 {{ userName }}님!</h1>
      <p>{{ formattedDate }}</p>

      <ion-list>
        <ion-item 
          v-for="med in medications" 
          :key="med.id"
          :router-link="`/medication/${med.id}`"
          button
          detail="true"
        >
          <ion-label>{{ med.name }}</ion-label>
          <span slot="end">{{ med.times.join(', ') }}</span>
        </ion-item>
      </ion-list>

      <!-- 기존 버튼들은 그대로 유지 -->
      <ion-button expand="block" router-link="/add"color="primary">약 등록</ion-button>
      <ion-button expand="block" color="primary" router-link="/upload">처방전 등록</ion-button>
      <ion-button expand="block" router-link="/record" color="primary">나의 복용 기록</ion-button>
      <ion-button @click="enableNotifications" expand="block" color="primary">오늘 하루도 건강하세요</ion-button>
      
    </ion-content>

    <ion-modal :is-open="isAlarmModalOpen" @willDismiss="closeAlarm">
      <AlarmModal @close="closeAlarm" />
    </ion-modal>
  </ion-page>
</template>

<script setup>
import {
  IonPage, IonHeader, IonToolbar, IonTitle, IonContent, IonList,
  IonItem, IonLabel, IonButton, IonModal
} from '@ionic/vue';
import { ref, computed } from 'vue';
import AlarmModal from '@/components/AlarmModal.vue';
import { useMedicationStore } from '@/stores/medicationStore';
import { storeToRefs } from 'pinia';
import WebPushClient from '@/services/webpush/client';

const medicationStore = useMedicationStore();
const { medications } = storeToRefs(medicationStore);

const userName = ref('사용자');

const formattedDate = computed(() => {
  const today = new Date();
  const year = today.getFullYear();
  const month = today.getMonth() + 1;
  const date = today.getDate();
  const dayNames = ['일', '월', '화', '수', '목', '금', '토'];
  const day = dayNames[today.getDay()];
  return `${year}년 ${month}월 ${date}일 (${day})`;
});

const isAlarmModalOpen = ref(false);

const openAlarm = () => {
  isAlarmModalOpen.value = true;
};

const closeAlarm = () => {
  isAlarmModalOpen.value = false;
};

const enableNotifications = async () => {
  try {
    const webPushClient = new WebPushClient();
    const token = await webPushClient.getToken();
    alert(`알림이 성공적으로 구독되었습니다! 토큰: ${token}`);
    //todo: 임시 로직임, 서버에 토큰을 저장하는 로직 추가 필요
  } catch (error) {
    console.error('알림 구독 실패:', error);
    alert('알림 구독에 실패했습니다. 콘솔을 확인해주세요.');
  }
};
</script>

<style scoped>
h1 {
  font-size: 24px;
  margin-bottom: 5px;
}
p {
  font-size: 16px;
  color: #555;
  margin-bottom: 20px;
}

ion-button {
  margin-top: 10px;
  height: 52px; /* 버튼 높이 통일 */
  --background: var(--ion-color-primary); /* 버튼 배경색을 primary로 통일 */
  --color: #ffffff; /* 버튼 글자색을 흰색으로 통일 */
}
</style>