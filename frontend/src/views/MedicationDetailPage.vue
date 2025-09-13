<template>
  <ion-page>
    <ion-header>
      <ion-toolbar>
        <ion-buttons slot="start">
          <ion-back-button default-href="/home"></ion-back-button>
        </ion-buttons>
        <ion-title>{{ medication?.name }}</ion-title>
      </ion-toolbar>
    </ion-header>

    <ion-content :fullscreen="true" class="ion-padding">
      <div v-if="medication" class="medication-detail">
        

        <h2 class="medication-name">{{ medication.name }}</h2>
        
        <ion-card>
          <ion-card-header>
            <ion-card-title>복용법</ion-card-title>
          </ion-card-header>
          <ion-card-content>
            {{ medication.dosage || '정보 없음' }}
          </ion-card-content>
        </ion-card>

        <ion-card>
          <ion-card-header>
            <ion-card-title>주의사항</ion-card-title>
          </ion-card-header>
          <ion-card-content>
            {{ medication.precautions || '정보 없음' }}
          </ion-card-content>
        </ion-card>
        
      </div>
      <div v-else class="not-found">
        <p>약 정보를 찾을 수 없습니다.</p>
      </div>
    </ion-content>
  </ion-page>
</template>

<script setup>
import {
  IonPage, IonHeader, IonToolbar, IonTitle, IonContent,
  IonBackButton, IonButtons, IonCard, IonCardHeader, IonCardTitle,
  IonCardContent
} from '@ionic/vue';
import { ref, onMounted } from 'vue';
import { useRoute } from 'vue-router';
import { useMedicationStore } from '@/stores/medicationStore';
import { storeToRefs } from 'pinia';

const route = useRoute();
const medicationStore = useMedicationStore();
const { medications } = storeToRefs(medicationStore);

const medication = ref(null);

onMounted(() => {
  const medicationId = parseInt(route.params.id);
  medication.value = medications.value.find(med => med.id === medicationId);
});
</script>

<style scoped>
ion-toolbar {
  --background: var(--ion-color-primary);
  --color: #ffffff;
}

.medication-detail {
  padding-top: 20px;
}

.image-container {
  display: flex;
  justify-content: center;
  align-items: center;
  margin-bottom: 20px;
}

.image-container img {
  width: 100%;
  max-width: 300px;
  border-radius: 12px;
  box-shadow: 0 4px 12px rgba(0,0,0,0.1);
}

.medication-name {
  text-align: center;
  font-size: 24px;
  font-weight: bold;
  margin-bottom: 20px;
}

ion-card {
  margin-bottom: 15px;
}

.not-found {
  text-align: center;
  margin-top: 50px;
  color: #999;
}
</style>