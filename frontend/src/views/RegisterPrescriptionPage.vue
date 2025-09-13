<!-- 파일 위치: src/views/RegisterPrescriptionPage.vue (디자인 수정 최종본) -->
<template>
  <ion-page>
    <ion-header class="ion-no-border">
      <ion-toolbar>
        <ion-buttons slot="start">
          <ion-back-button default-href="/result"></ion-back-button>
        </ion-buttons>
        <ion-title>복용 시간 설정</ion-title>
      </ion-toolbar>
    </ion-header>

    <ion-content :fullscreen="true" class="ion-padding">
      <div v-for="(group, frequency) in groupedMeds" :key="frequency" class="med-group-card">
        <ion-list-header>
          <h2>{{ frequency }}회 복용 약</h2>
        </ion-list-header>

        <ion-list class="med-name-list">
          <ion-item v-for="med in group" :key="med.name" lines="none">
            <ion-icon :icon="ellipse" slot="start" color="primary"></ion-icon>
            <ion-label>{{ med.name }}</ion-label>
          </ion-item>
        </ion-list>

        <div class="time-input-section">
          <ion-item v-for="(time, index) in medicationTimes[frequency]" :key="index" class="time-item">
            <!-- Ionic의 기본 시간 input을 사용하되, 스타일을 깔끔하게 변경합니다. -->
            <ion-input type="time" :value="time" @ionChange="updateTime(frequency, index, $event)"></ion-input>
            <ion-button slot="end" color="medium" fill="clear" @click="removeTime(frequency, index)">
              <ion-icon slot="icon-only" :icon="trashOutline"></ion-icon>
            </ion-button>
          </ion-item>
          <ion-button class="add-time-button" expand="block" fill="clear" @click="addTime(frequency)">
            <ion-icon slot="start" :icon="addCircleOutline"></ion-icon>
            시간 추가
          </ion-button>
        </div>
      </div>
    </ion-content>

    <ion-footer>
      <ion-toolbar class="ion-padding">
        <ion-button @click="registerAll" expand="block" shape="round" class="save-button">모두 등록하기</ion-button>
      </ion-toolbar>
    </ion-footer>
  </ion-page>
</template>

<script setup>
// <script> 부분은 기존 기능 유지를 위해 전혀 수정하지 않았습니다.
import { ref, onMounted, computed } from 'vue';
import { useRouter } from 'vue-router';
import {
  IonPage, IonHeader, IonToolbar, IonTitle, IonContent, IonButtons, IonBackButton,
  IonList, IonListHeader, IonItem, IonLabel, IonInput, IonFooter, IonButton, IonIcon,
  onIonViewWillLeave
} from '@ionic/vue';
import { trashOutline, addCircleOutline, ellipse } from 'ionicons/icons'; // 필요한 아이콘 추가
import { useMedicationStore } from '@/stores/medicationStore';
import { usePrescriptionStore } from '@/stores/prescriptionStore';

const router = useRouter();
const medicationStore = useMedicationStore();
const prescriptionStore = usePrescriptionStore();
const analysisResult = computed(() => prescriptionStore.analysisResult);
const groupedMeds = ref({});
const medicationTimes = ref({});
onMounted(() => { if (analysisResult.value && analysisResult.value.drugs) { const meds = analysisResult.value.drugs; const groups = meds.reduce((acc, med) => { const key = med.dose_per_day; if (!acc[key]) acc[key] = []; acc[key].push(med); return acc; }, {}); groupedMeds.value = groups; const initialTimes = {}; for (const frequency in groups) { const freqNum = Number(frequency); if (freqNum === 3) initialTimes[frequency] = ['09:00', '13:00', '19:00']; else if (freqNum === 2) initialTimes[frequency] = ['09:00', '19:00']; else if (freqNum === 1) initialTimes[frequency] = ['09:00']; else initialTimes[frequency] = ['09:00']; } medicationTimes.value = initialTimes; } else { console.error('[RegisterPrescriptionPage] 스토어에 분석 데이터가 없습니다. 업로드 페이지로 이동합니다.'); router.replace('/upload'); } });
const addTime = (frequency) => { medicationTimes.value[frequency].push('12:00'); };
const removeTime = (frequency, index) => { medicationTimes.value[frequency].splice(index, 1); };
const updateTime = (frequency, index, event) => { medicationTimes.value[frequency][index] = event.detail.value; };
const registerAll = () => { console.log('%c1단계: registerAll 함수 시작!', 'color: blue; font-weight: bold;'); let allMedsToRegister = []; for (const frequency in groupedMeds.value) { console.log(`2단계: '${frequency}회 복용' 그룹 처리 시작...`); const medsInGroup = groupedMeds.value[frequency]; const timesForGroup = medicationTimes.value[frequency]; if (!timesForGroup || timesForGroup.length === 0) { console.error(`'${frequency}회 복용' 그룹의 시간이 설정되지 않아 중단합니다.`); alert(`${frequency}회 복용 약의 시간을 최소 하나 이상 설정해주세요.`); return; } const newMeds = medsInGroup.map(med => ({ name: med.name, times: timesForGroup })); allMedsToRegister = [...allMedsToRegister, ...newMeds]; } console.log('%c3단계: 최종 등록할 약 목록:', 'color: green;', allMedsToRegister); if (allMedsToRegister.length > 0) { medicationStore.addMultipleMedications(allMedsToRegister); alert('처방전의 모든 약이 성공적으로 등록되었습니다!'); prescriptionStore.clearResult(); console.log('%c4단계: 홈 페이지로 이동합니다!', 'color: green; font-weight: bold;'); router.replace('/home'); } else { console.error('최종 등록할 약 목록이 비어있습니다. for 루프를 확인해주세요.'); alert('등록할 약이 없습니다. 문제가 지속되면 관리자에게 문의하세요.'); } };
onIonViewWillLeave(() => { if (document.activeElement instanceof HTMLElement) { document.activeElement.blur(); } });
</script>

<style scoped>
/* ▼▼▼ 기존 스타일을 모두 지우고, 아래 스타일로 교체합니다. ▼▼▼ */
ion-header ion-toolbar {
  --background: transparent;
}
ion-content {
  --background: #f8f9fa; /* 연한 회색 배경 */
}

.med-group-card {
  background: #ffffff;
  border-radius: 12px;
  margin-bottom: 24px;
  padding: 16px;
  box-shadow: 0 4px 12px rgba(0,0,0,0.06);
}

ion-list-header h2 {
  font-size: 18px;
  font-weight: bold;
  color: #333;
}

.med-name-list {
  --ion-item-background: transparent;
  padding: 0;
  margin-bottom: 16px;
}
.med-name-list ion-item {
  --padding-start: 0;
  --inner-padding-end: 0;
}
.med-name-list ion-icon {
  margin-right: 8px;
  font-size: 10px;
}

.time-input-section {
  padding-top: 16px;
  border-top: 1px solid #f0f0f0; /* 구분선 */
}

.time-item {
  --padding-start: 0;
  --inner-padding-end: 0;
  --background: #f8f9fa; /* 입력창 배경 */
  border-radius: 8px;
  margin-bottom: 8px;
}
.time-item ion-input {
  font-weight: 500;
}

.add-time-button {
  --color: var(--ion-color-primary);
  margin-top: 8px;
  font-weight: 600;
}

ion-footer {
  background: transparent;
}
ion-footer ion-toolbar {
  --background: transparent;
}
.save-button {
  height: 52px;
  font-size: 16px;
  font-weight: bold;
  --background: #3874ff; /* 시안의 파란색 */
}
</style>