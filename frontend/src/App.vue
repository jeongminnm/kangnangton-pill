<template>
  <ion-app>
    <ion-router-outlet />

    <!-- 알람 모달: 앱 전체에서 사용되도록 여기에 위치 -->
    <ion-modal :is-open="isAlarmModalOpen" @didDismiss="closeAlarmModal">
      <AlarmModal :medication-name="alarmMedicationName" @close="closeAlarmModal" />
    </ion-modal>

  </ion-app>
</template>

<script setup>
import { IonApp, IonRouterOutlet, IonModal } from '@ionic/vue';
import { onMounted, ref } from 'vue';
// import { LocalNotifications } from '@capacitor/local-notifications'; // 웹 환경에서는 주석 처리
import AlarmModal from '@/components/AlarmModal.vue';
import { useAlarmChecker } from '@/composables/useAlarmChecker';
import { Howl } from 'howler';

const isAlarmModalOpen = ref(false);
const alarmMedicationName = ref('');
const alarmChecker = useAlarmChecker();

// 알람 사운드 파일 준비 (파일은 public/assets/alarm.mp3 에 있어야 함)
const alarmSound = new Howl({
  src: ['/assets/alarm.mp3']
});

const openAlarmModal = (name) => {
  // 이미 모달이 열려있으면 중복 실행 방지
  if (isAlarmModalOpen.value) return;
  
  alarmMedicationName.value = name;
  isAlarmModalOpen.value = true;
  alarmSound.play();
};

const closeAlarmModal = () => {
  isAlarmModalOpen.value = false;
  alarmSound.stop();
};

onMounted(async () => {
  try {
    // --- Capacitor 로컬 알림 관련 코드는 웹 환경을 위해 주석 처리 ---
    /*
    const permission = await LocalNotifications.requestPermissions();
    if (permission.display === 'granted') {
      console.log('Capacitor 알림 권한이 허용되었습니다.');
    }

    await LocalNotifications.addListener('localNotificationActionPerformed', (notificationAction) => {
      console.log('Capacitor 알림이 클릭되었습니다:', notificationAction);
      const medName = notificationAction.notification.extra?.medName || '알 수 없는 약';
      openAlarmModal(medName);
    });
    */
    // ---------------------------------------------------------

    // 웹 환경에서 작동하는 우리만의 "알람 감시자"를 실행합니다.
    alarmChecker.startChecking(openAlarmModal);

  } catch (e) {
    // Capacitor 플러그인은 웹에서 오류를 발생시킬 수 있으므로, catch 블록으로 감싸줍니다.
    console.error('알림 설정 중 오류 발생 (웹 환경에서는 정상일 수 있음):', e);
    // 웹 환경에서는 Capacitor가 없어서 오류가 나도, 알람 감시자는 계속 실행되도록 합니다.
    alarmChecker.startChecking(openAlarmModal);
  }
});
</script>