<template>
  <ion-page>
    <ion-header>
      <ion-toolbar>
        <ion-buttons slot="start">
          <ion-back-button default-href="/home" />
        </ion-buttons>
        <ion-title>약 복용 여부</ion-title>
      </ion-toolbar>
    </ion-header>

    <ion-content class="ion-padding">
      <VCalendar
        :attributes="calendarAttributes"
        @dayclick="onDayClick"
        expanded
        borderless
        title-position="left"
      />

      <div class="record-list">
        <h3>약별 복용 기록</h3>
        <ion-list v-if="selectedDate">
          <ion-item v-for="med in medications" :key="med.id.toString()">
            <ion-icon :icon="medicalOutline" slot="start" color="medium" />
            <ion-label>
              <h2>{{ med.name }}</h2>
            </ion-label>

            <div class="time-buttons" slot="end">
              <div v-for="time in med.times" :key="time" class="time-button-container">
                <ion-text class="time-label">{{ time }}</ion-text>
                <ion-button
                  @click="handleRecordToggle(selectedDate, med.id, time)"
                  :fill="getRecordStatus(selectedDate, med.id, time) !== 'pending' ? 'solid' : 'outline'"
                  :color="getRecordStatus(selectedDate, med.id, time) === 'not_taken' ? 'warning' : 'primary'"
                  size="small"
                >
                  <ion-icon
                    slot="icon-only"
                    :icon="getRecordStatus(selectedDate, med.id, time) === 'taken' ? checkmarkCircle : closeCircle"
                    v-if="getRecordStatus(selectedDate, med.id, time) !== 'pending'"
                  />
                  <span v-else>기록</span>
                </ion-button>
              </div>
            </div>
          </ion-item>
        </ion-list>
        <p v-else class="placeholder">달력에서 날짜를 선택해주세요.</p>
      </div>

      <div class="action-buttons">
        <ion-button expand="block" :disabled="!hasChanges" @click="handleSave">저장</ion-button>
        <ion-button expand="block" color="light" @click="resetChanges">취소</ion-button>
      </div>
    </ion-content>
  </ion-page>
</template>

<script setup lang="ts">
import { ref, computed, nextTick } from 'vue';
import { storeToRefs } from 'pinia';
import { useMedicationStore } from '@/stores/medicationStore';
import {
  IonPage, IonHeader, IonToolbar, IonTitle, IonContent,
  IonButtons, IonBackButton, IonList, IonItem,
  IonLabel, IonButton, IonIcon, IonText, alertController
} from '@ionic/vue';
import { Calendar as VCalendar } from 'v-calendar';
import 'v-calendar/style.css';
import {
  medicalOutline,
  checkmarkCircle,
  closeCircle
} from 'ionicons/icons';
import { onBeforeRouteLeave, useRouter } from 'vue-router';

// deepClone 유틸리티 함수를 파일 내부에 직접 정의합니다.
const deepClone = <T>(obj: T): T => JSON.parse(JSON.stringify(obj));

const router = useRouter();

const store = useMedicationStore();
const { medications, records } = storeToRefs(store);
const { toggleRecord } = store;

// 로컬 상태 (저장 전의 임시 변경사항을 담는 공간)
const hasChanges = ref(false);
const localRecords = ref(deepClone(records.value));

const selectedDate = ref(new Date().toISOString().split('T')[0]);

// 달력 날짜 클릭 시 실행될 함수
const onDayClick = (day: any) => {
  const date = new Date(day.id);
  selectedDate.value = date.toISOString().split('T')[0];
};

// 복용 상태를 가져오는 함수 (로컬 상태 참조)
const getRecordStatus = (date: string, medId: number, time: string) => {
  return localRecords.value?.[date]?.[medId]?.[time] ?? 'pending';
};

// 복용 상태 토글 함수 (로컬 상태만 변경하고, 변경 플래그를 true로 설정)
const handleRecordToggle = (date: string, medId: number, time: string) => {
  if (!localRecords.value[date]) {
    localRecords.value[date] = {};
  }
  if (!localRecords.value[date][medId]) {
    localRecords.value[date][medId] = {};
  }

  const currentStatus = localRecords.value[date][medId][time] ?? 'pending';

  if (currentStatus === 'taken') {
    localRecords.value[date][medId][time] = 'not_taken';
  } else if (currentStatus === 'not_taken') {
    localRecords.value[date][medId][time] = 'pending';
  } else {
    localRecords.value[date][medId][time] = 'taken';
  }

  hasChanges.value = true;
};

// 변경 사항을 저장하는 함수
const handleSave = async () => {
  const alert = await alertController.create({
    header: '저장 확인',
    message: '변경 내용을 저장하시겠습니까?',
    buttons: [
      {
        text: '아니요',
        role: 'cancel'
      },
      {
        text: '예',
        handler: () => {
          // 로컬 변경사항을 Pinia 스토어에 적용
          // 이 코드는 현재 상태와 목표 상태를 비교하여 toggleRecord를 호출하는 방식입니다.
          // toggleRecord 함수는 'taken -> not_taken -> pending -> taken' 순환하므로,
          // 로컬 상태와 스토어의 상태가 일치할 때까지 반복적으로 호출하여 동기화합니다.
          for (const date in localRecords.value) {
            for (const medId in localRecords.value[date]) {
              for (const time in localRecords.value[date][medId]) {
                const newStatus = localRecords.value[date][medId][time];
                while (records.value?.[date]?.[parseInt(medId)]?.[time] !== newStatus) {
                  toggleRecord(date, parseInt(medId), time);
                }
              }
            }
          }
          hasChanges.value = false;
        },
      },
    ],
  });
  await alert.present();
};

// 변경 사항을 취소하고 원래 상태로 되돌리는 함수
const resetChanges = () => {
  localRecords.value = deepClone(records.value);
  hasChanges.value = false;
};

// 캘린더 속성 계산 (로컬 상태 참조)
const calendarAttributes = computed(() => {
  if (!localRecords.value) return [];

  return Object.entries(localRecords.value).map(([dateStr, dailyRec]) => {
    const allTaken = medications.value.every(med => {
      if (!dailyRec[med.id]) return false;
      return med.times.every(time => dailyRec[med.id]?.[time] === 'taken');
    });

    return {
      key: dateStr,
      dot: allTaken ? 'blue' : 'orange',
      dates: [new Date(dateStr)],
      popover: {
        label: allTaken
          ? '모든 약을 복용했습니다.'
          : '일부 약을 복용하지 않았습니다.',
      },
    };
  });
});

// 뒤로가기 시 변경사항이 있는지 확인하는 내비게이션 가드
onBeforeRouteLeave(async (to, from) => {
  if (!hasChanges.value) {
    return true; // 변경사항이 없으면 바로 이동
  }

  const alert = await alertController.create({
    header: '변경사항이 있습니다',
    message: '변경사항이 저장되지 않았습니다. 그냥 페이지를 나가시겠습니까?',
    cssClass: 'warning-alert', // 이 부분을 추가합니다.
    buttons: [
      {
        text: '취소',
        role: 'cancel',
      },
      {
        text: '나가기',
        role: 'confirm',
      },
    ],
  });

  await alert.present();

  const { role } = await alert.onDidDismiss();

  if (role === 'confirm') {
    // 나가기 버튼을 누른 경우
    if (to.path !== '/home') {
      await router.replace('/home'); // 홈으로 이동
      return false; // 원래 경로 이동은 막음
    }
    return true; // 홈으로 가는 경우는 그대로 진행
  } else {
    // 취소한 경우
    return false;
  }
});
</script>

<style scoped>
.record-list { margin-top: 24px; }
.record-list h3 { font-weight: bold; font-size: 18px; margin-bottom: 8px; }
.placeholder { text-align: center; color: #888; margin-top: 20px; }
ion-item h2 { font-weight: bold; }
.action-buttons { margin-top: 20px; }
.action-buttons ion-button { margin-top: 10px; }
:global(.vc-title) { font-size: 20px !important; font-weight: bold !important; }

/* 추가된 스타일 */
.time-buttons {
  display: flex;
  flex-direction: row;
  gap: 8px;
  align-items: center;
  justify-content: flex-end;
  flex-wrap: wrap;
}
.time-button-container {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 4px;
}
.time-label {
  font-size: 12px;
  color: #888;
}
</style>