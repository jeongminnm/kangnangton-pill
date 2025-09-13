<!-- 파일 위치: src/views/ResultPage.vue -->
<template>
  <ion-page>
    <ion-header>
      <ion-toolbar>
        <ion-buttons slot="start">
          <ion-back-button default-href="/upload"></ion-back-button>
        </ion-buttons>
        <ion-title>처방전 분석 결과</ion-title>
      </ion-toolbar>
    </ion-header>
    <ion-content class="ion-padding">
      <!-- 1. 전달받은 데이터(prescription)가 있을 때만 내용을 보여줍니다. -->
      <div v-if="prescription">
        
        <!-- 
          2. 처방일 정보는 데이터에 없으므로, 해당 카드를 잠시 삭제하거나 주석 처리합니다.
             나중에 백엔드에서 처방일 데이터를 보내주면 다시 추가할 수 있습니다.
        -->
        <!-- 
        <ion-card>
          <ion-card-header>
            <ion-card-title>처방전 정보</ion-card-title>
          </ion-card-header>
          <ion-card-content>
            <p><strong>처방일:</strong> {{ new Date(prescription.issue_date_iso).toLocaleDateString() }}</p>
          </ion-card-content>
        </ion-card> 
        -->

        <ion-list-header>
          <h2>분석된 약 목록</h2>
        </ion-list-header>

        <!-- 3. 약 목록 표시 부분 (가장 중요!) -->
        <!--    v-for 루프가 prescription.medicine이 아닌, prescription.drugs를 순회하도록 수정합니다! -->
        <ion-list>
          <ion-card v-for="(med, index) in prescription.drugs" :key="index">
            <ion-card-header>
              <ion-card-title>{{ med.name }}</ion-card-title>
            </ion-card-header>
            <ion-card-content>
              <ion-item lines="none">
                <ion-label>
                  <p><strong>하루 복용 횟수:</strong> {{ med.dose_per_day }}회</p>
                  <p><strong>1회 복용량:</strong> {{ med.amount_per_dose }}정</p>
                  <p><strong>총 투약일수:</strong> {{ med.total_day }}일</p>
                  <p><strong>복용 시간:</strong> {{ med.how_to_take_time }}</p>
                  <p><strong>복용 방법:</strong> {{ med.how_to_take }}</p>
                </ion-label>
              </ion-item>
            </ion-card-content>
          </ion-card>
        </ion-list>

        <ion-button expand="block" @click="goToNextStep" class="next-step-button">
          이 내용으로 시간 설정하기
        </ion-button>

      </div>
      <div v-else>
        <p>분석된 데이터가 없습니다. 처방전 업로드 페이지로 돌아가 다시 시도해주세요.</p>
        <ion-button expand="block" router-link="/upload">업로드 페이지로 가기</ion-button>
      </div>
    </ion-content>
  </ion-page>
</template>

// 파일 위치: src/views/ResultPage.vue

<!-- 파일 위치: src/views/ResultPage.vue -->
<script setup>
import { computed } from 'vue'; // ref, onMounted 대신 computed를 사용합니다.
import { useRouter } from 'vue-router';
import {
  IonPage, IonHeader, IonToolbar, IonTitle, IonContent, IonButtons, IonBackButton,
  IonCard, IonCardHeader, IonCardTitle, IonCardContent, IonList, IonListHeader,
  IonItem, IonLabel, IonButton, onIonViewWillLeave
} from '@ionic/vue';

// --- 1. 스토어를 가져옵니다. ---
import { usePrescriptionStore } from '@/stores/prescriptionStore';

const router = useRouter();
// --- 2. 새로운 스토어 사용할 준비를 합니다. ---
const prescriptionStore = usePrescriptionStore();

// ---  3. 가장 중요한 변경점! ---
//    이제 `window.history.state`가 아닌, 냉장고(스토어)에서 직접 데이터를 가져옵니다.
//    computed를 사용하면 스토어의 값이 바뀔 때 화면도 자동으로 업데이트됩니다.
const prescription = computed(() => prescriptionStore.analysisResult);


/**
 * aria-hidden 경고를 해결하기 위한 코드
 */
onIonViewWillLeave(() => {
  if (document.activeElement instanceof HTMLElement) {
    document.activeElement.blur();
  }
});

/**
 * 분석된 약 정보를 가지고 다음 페이지로 이동하는 함수
 */
const goToNextStep = () => {
  if (!prescription.value) {
    alert('분석된 데이터가 없습니다. 다시 시도해주세요.');
    return;
  }

  // 다음 페이지로 가는 로직은 state를 그대로 사용해도 괜찮습니다.
  // 바로 다음 페이지만 가면 되니까요.
   router.push({ name: 'RegisterPrescription' });
};
</script>

<style scoped>
ion-card { margin-bottom: 16px; }
ion-list-header { padding-left: 0; }
ion-item p { margin: 4px 0; }
.next-step-button { margin-top: 24px; }
</style>