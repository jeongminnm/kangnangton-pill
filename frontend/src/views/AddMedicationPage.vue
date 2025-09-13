<template>
  <ion-page>
    <ion-header>
      <ion-toolbar>
        <ion-buttons slot="start">
          <ion-back-button default-href="/home"></ion-back-button>
        </ion-buttons>
        <ion-title>새로운 약 등록</ion-title>
      </ion-toolbar>
    </ion-header>
    <ion-content :fullscreen="true" class="ion-padding">
      
      <!-- 1. 약 검색 기능 (HEAD에서 가져옴) -->
      <ion-searchbar
        v-model="searchQuery"
        placeholder="복용할 약을 검색하거나, 아래에 직접 입력하세요"
        @ionChange="handleSearch"
        :debounce="500"
      ></ion-searchbar>
      
      <ion-list v-if="searchResults.length > 0">
        <ion-item v-for="med in searchResults" :key="med.id" button @click="selectMedication(med)">
          <ion-label>
            <h2>{{ med.name }}</h2>
            <p>{{ med.company }}</p>
          </ion-label>
        </ion-item>
      </ion-list>

      <!-- 2. 약 이름 직접 입력 (dev에서 가져옴) -->
      <ion-list>
        <ion-item>
          <ion-input
            label="약 이름"
            label-placement="stacked"
            v-model="medicationName"
            placeholder="예: 타이레놀 500mg"
          ></ion-input>
        </ion-item>
      </ion-list>

      <!-- 3. '복용 횟수' 선택 UI (dev에서 가져옴) -->
      <ion-list class="dose-frequency-list">
        <ion-item>
          <ion-label>하루 복용 횟수</ion-label>
          <ion-segment v-model="doseFrequency" slot="end">
            <ion-segment-button value="1">
              <ion-label>1회</ion-label>
            </ion-segment-button>
            <ion-segment-button value="2">
              <ion-label>2회</ion-label>
            </ion-segment-button>
            <ion-segment-button value="3">
              <ion-label>3회</ion-label>
            </ion-segment-button>
          </ion-segment>
        </ion-item>
      </ion-list>

      <!-- 4. '복용 시간' UI (dev의 동적 방식을 채택) -->
      <div class="time-input-section">
        <ion-label class="section-label">복용 시간</ion-label>
        <ion-item v-for="(time, index) in medicationTimes" :key="index" class="time-item">
          <ion-input type="time" :value="time" @ionChange="updateTime(index, $event)"></ion-input>
        </ion-item>
      </div>

    </ion-content>

    <ion-footer class="ion-padding">
      <ion-toolbar>
        <ion-button @click="registerMedication" expand="block">등록하기</ion-button>
      </ion-toolbar>
    </ion-footer>
  </ion-page>
</template>

<script setup>
// 5. 모든 필요한 기능을 import
import { ref, watch } from 'vue';
import { useRouter } from 'vue-router';
import {
  IonPage, IonHeader, IonToolbar, IonTitle, IonContent, IonButtons,
  IonBackButton, IonItem, IonLabel, IonInput, IonFooter, IonButton,
  IonList, IonSegment, IonSegmentButton, IonSearchbar, alertController
} from '@ionic/vue';
import { useMedicationStore } from '@/stores/medicationStore';
import { searchMedicinesByName } from '@/services/api';
//import { LocalNotifications } from '@capacitor/local-notifications';

const router = useRouter();
const medicationStore = useMedicationStore();

// 6. 양쪽의 변수들을 모두 가져와서 정리
const searchQuery = ref('');
const searchResults = ref([]);
const medicationName = ref(''); // 약 이름 직접 입력
const doseFrequency = ref(1); // 복용 횟수
const medicationTimes = ref(['09:00']); // 복용 시간

// 7. 양쪽의 함수들을 모두 가져와서 정리
const handleSearch = async () => {
  if (!searchQuery.value) { searchResults.value = []; return; }
  const results = await searchMedicinesByName(searchQuery.value);
  searchResults.value = results;
};

const selectMedication = (med) => {
  medicationName.value = med.name; // 검색 결과를 직접 입력창에 넣어줌
  searchResults.value = [];
  searchQuery.value = '';
};

watch(doseFrequency, (newFrequency) => {
  const newCount = Number(newFrequency);
  const currentCount = medicationTimes.value.length;
  if (newCount > currentCount) {
    for (let i = 0; i < newCount - currentCount; i++) {
      medicationTimes.value.push('12:00');
    }
  } else if (newCount < currentCount) {
    medicationTimes.value.splice(newCount);
  }
});

const updateTime = (index, event) => {
  medicationTimes.value[index] = event.detail.value;
};

const registerMedication = async () => {
  if (!medicationName.value.trim()) {
    alert('약 이름을 입력해주세요.');
    return;
  }

  const newMedication = {
    name: medicationName.value.trim(),
    times: medicationTimes.value,
  };

  medicationStore.addMedication(newMedication);

  // 알림 예약 로직 (HEAD에서 가져옴)
  try {
    newMedication.times.forEach(async (time, index) => {
      const [hour, minute] = time.split(':').map(Number);
      await LocalNotifications.schedule({
        notifications: [{
          title: '💊 약 드실 시간이에요!',
          body: `지금은 '${newMedication.name}'을(를) 복용할 시간입니다.`,
          id: new Date().getTime() + index,
          schedule: { on: { hour, minute }, repeats: true },
          extra: { medName: newMedication.name }
        }],
      });
    });
    console.log('알림이 성공적으로 예약되었습니다.');
  } catch (e) {
    console.error('알림 예약 중 오류 발생:', e);
  }

  const successAlert = await alertController.create({
    header: '등록 완료',
    message: `'${newMedication.name}'이(가) 성공적으로 등록되었습니다.`,
    buttons: [{ text: '확인', handler: () => { router.push('/home'); } }],
  });
  await successAlert.present();
};
</script>

<style scoped>
/* 8. 양쪽의 스타일을 모두 합침 */
.dose-frequency-list {
  margin-top: 16px;
}
.time-input-section {
  margin-top: 24px;
  margin-bottom: 16px;
  border: 1px solid var(--ion-color-step-200, #e0e0e0);
  border-radius: 8px;
  padding: 16px;
}
.section-label {
  font-weight: bold;
  font-size: 16px;
  color: var(--ion-color-step-700, #4d4d4d);
  display: block;
  margin-bottom: 12px;
}
.time-item {
  --padding-start: 0;
  --inner-padding-end: 0;
  margin-bottom: 8px;
}
ion-footer {
  background: var(--ion-background-color, #fff);
}
ion-segment {
  max-width: 200px;
}
</style>