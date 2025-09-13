<!-- 파일 위치: src/views/AddMedicationPage.vue (디자인 최종 수정본) -->
<template>
  <ion-page>
    <ion-header class="ion-no-border">
      <ion-toolbar>
        <ion-buttons slot="start">
          <ion-back-button default-href="/home"></ion-back-button>
        </ion-buttons>
        <ion-title>약 등록하기</ion-title>
        <ion-buttons slot="end">
          <ion-button>
            <ion-icon slot="icon-only" :icon="searchOutline"></ion-icon>
          </ion-button>
        </ion-buttons>
      </ion-toolbar>
    </ion-header>

    <ion-content :fullscreen="true" class="ion-padding">
      <!-- 약 이름 입력 -->
      <div class="input-container">
        <ion-input
          label="약 이름을 입력해주세요."
          label-placement="stacked"
          v-model="medicationName"
          class="med-name-input"
        ></ion-input>
      </div>

      <!-- 복용 시간 선택 -->
      <div class="section-container">
        <h3 class="section-title">복용 시간을 선택해주세요.</h3>
        <ion-button @click="openTimePicker" expand="block" fill="clear" class="time-display-button">
          {{ formattedTime }}
        </ion-button>
      </div>

      <!-- 복용 요일 선택 -->
      <div class="section-container">
        <h3 class="section-title">복용 요일을 선택해주세요.</h3>
        <p class="selected-days-text">{{ formattedSelectedDays }}</p>
        <div class="day-selector">
          <ion-button
            v-for="day in daysOfWeek"
            :key="day.value"
            @click="toggleDay(day.value)"
            :fill="selectedDays.includes(day.value) ? 'solid' : 'outline'"
            shape="round"
            class="day-button"
          >
            {{ day.label }}
          </ion-button>
        </div>
      </div>

      <!-- 알림 설정 -->
      <div class="section-container">
        <ion-item lines="none">
          <ion-icon slot="start" :icon="volumeMediumOutline"></ion-icon>
          <ion-range v-model="alarmVolume"></ion-range>
        </ion-item>
        <ion-item lines="none">
          <ion-icon slot="start" :icon="pulseOutline"></ion-icon>
          <ion-label>진동</ion-label>
          <ion-toggle slot="end" v-model="vibrationEnabled"></ion-toggle>
        </ion-item>
      </div>
    </ion-content>

    <!-- 저장하기 버튼 -->
    <ion-footer>
      <ion-toolbar class="ion-padding">
        <ion-button @click="handleSave" expand="block" shape="round" class="save-button">
          저장하기
        </ion-button>
      </ion-toolbar>
    </ion-footer>
  </ion-page>
</template>

<script setup lang="ts">
import {
  IonPage, IonHeader, IonToolbar, IonTitle, IonContent, IonButtons,
  IonBackButton, IonInput, IonButton, IonIcon, IonItem, IonLabel,
  IonRange, IonToggle, IonFooter, pickerController
} from '@ionic/vue';
import {
  searchOutline, volumeMediumOutline, pulseOutline
} from 'ionicons/icons';
import { ref, computed } from 'vue';
import { useRouter } from 'vue-router';
import { useMedicationStore } from '@/stores/medicationStore';

const router = useRouter();
const store = useMedicationStore();

// 상태 변수 정의
const medicationName = ref('');
const selectedTime = ref({ ampm: '오전', hour: 7, minute: 20 });
const selectedDays = ref(['월', '화', '수', '목', '금']); // 기본 선택값
const alarmVolume = ref(80);
const vibrationEnabled = ref(true);

const daysOfWeek = [
  { label: '일', value: '일' }, { label: '월', value: '월' },
  { label: '화', value: '화' }, { label: '수', value: '수' },
  { label: '목', value: '목' }, { label: '금', value: '금' },
  { label: '토', value: '토' },
];

// 선택된 시간을 "오전 07:20" 형식으로 보여주기 위한 계산된 속성
const formattedTime = computed(() => {
  const hour = String(selectedTime.value.hour).padStart(2, '0');
  const minute = String(selectedTime.value.minute).padStart(2, '0');
  return `${selectedTime.value.ampm} ${hour}:${minute}`;
});

// 선택된 요일을 텍스트로 보여주기 위한 계산된 속성
const formattedSelectedDays = computed(() => {
  if (selectedDays.value.length === 7) return '매일';
  if (selectedDays.value.length === 0) return '요일을 선택해주세요.';
  return selectedDays.value.join(', ');
});

// 요일 버튼 토글 함수
const toggleDay = (dayValue: string) => {
  const index = selectedDays.value.indexOf(dayValue);
  if (index > -1) {
    selectedDays.value.splice(index, 1);
  } else {
    selectedDays.value.push(dayValue);
  }
};

// Ionic Picker를 이용한 시간 선택
const openTimePicker = async () => {
  const picker = await pickerController.create({
    columns: [
      {
        name: 'ampm',
        options: [{ text: '오전', value: '오전' }, { text: '오후', value: '오후' }],
        selectedIndex: selectedTime.value.ampm === '오전' ? 0 : 1,
      },
      {
        name: 'hour',
        options: Array.from({ length: 12 }, (_, i) => ({ text: String(i + 1), value: i + 1 })),
        selectedIndex: selectedTime.value.hour - 1,
      },
      {
        name: 'minute',
        options: Array.from({ length: 60 }, (_, i) => ({
          text: String(i).padStart(2, '0'),
          value: i,
        })),
        selectedIndex: selectedTime.value.minute,
      },
    ],
    buttons: [
      { text: '취소', role: 'cancel' },
      {
        text: '확인',
        handler: (value) => {
          selectedTime.value = {
            ampm: value.ampm.value,
            hour: value.hour.value,
            minute: value.minute.value,
          };
        },
      },
    ],
  });
  await picker.present();
};

// 저장하기 버튼 클릭 핸들러
const handleSave = () => {
  if (!medicationName.value) {
    alert('약 이름을 입력해주세요.');
    return;
  }
  
  // 나중에 스토어에 저장할 약 정보 객체 생성
  const newMed = {
    name: medicationName.value,
    time: formattedTime.value, // "오전 07:20" 형식
    days: selectedDays.value,
    volume: alarmVolume.value,
    vibration: vibrationEnabled.value,
  };

  // ⭐️ 여기서 store.addMedication(newMed) 와 같은 함수를 호출하여
  // Pinia 스토어에 약 정보를 저장하는 로직을 추가해야 합니다.
  console.log('저장될 약 정보:', newMed);
  
  alert(`${medicationName.value}이(가) 등록되었습니다.`);
  router.push('/home');
};
</script>

<style scoped>
ion-header ion-toolbar {
  --background: transparent;
}

ion-content {
  --background: #f8f9fa;
}

.section-container {
  margin-top: 32px;
}

.section-title {
  font-size: 16px;
  font-weight: 600;
  color: #888;
  margin-bottom: 8px;
}

/* 약 이름 입력창 */
.input-container {
  background: #a3bde6;
  border-radius: 12px;
  padding: 4px;
  margin-top: 16px;
}
.med-name-input {
  --background: transparent;
  font-size: 18px;
}
ion-input[label-placement=stacked] {
  --padding-start: 12px;
}

/* 시간 선택 */
.time-display-button {
  --background: #ffffff;
  --color: #222;
  font-size: 36px;
  font-weight: bold;
  height: 100px;
  border-radius: 12px;
  box-shadow: 0 4px 12px rgba(0,0,0,0.06);
}

/* 요일 선택 */
.selected-days-text {
  font-size: 14px;
  color: #98bdca;
  margin-bottom: 16px;
}
.day-selector {
  display: flex;
  justify-content: space-between;
  gap: 6px;
}
.day-button {
  --border-radius: 50%;
  width: 40px;
  height: 40px;
  font-size: 14px;
  --padding-start: 0;
  --padding-end: 0;
}

/* 알림 설정 */
.section-container ion-item {
  --background: transparent;
  --padding-start: 0;
}

/* 저장 버튼 */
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
}
</style>