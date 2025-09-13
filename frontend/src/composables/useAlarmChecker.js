import { ref } from 'vue'; // ref를 vue에서 직접 import 합니다.
import { useMedicationStore } from '@/stores/medicationStore';
import { useTimerStore } from '@/stores/timerStore';

export function useAlarmChecker() {
  const medicationStore = useMedicationStore();
  const timerStore = useTimerStore();

  // --- ✨ 1. "방금 울린 알람"을 기억할 메모장을 만듭니다. ---
  const triggeredAlarmsThisMinute = ref([]);
  let lastCheckedMinute = null;

  const startChecking = (onAlarmTrigger) => {
    if (timerStore.intervalId !== 0) return;

    const id = setInterval(() => {
      const now = new Date();
      const currentHour = now.getHours();
      const currentMinute = now.getMinutes();
      const currentTime = `${currentHour.toString().padStart(2, '0')}:${currentMinute.toString().padStart(2, '0')}`;

      // --- ✨ 2. 분(minute)이 바뀌면, 메모장을 초기화합니다. ---
      if (lastCheckedMinute !== currentMinute) {
        triggeredAlarmsThisMinute.value = [];
        lastCheckedMinute = currentMinute;
        console.log(`새로운 시간(${currentTime})입니다. 알람 기록을 초기화합니다.`);
      }

      for (const med of medicationStore.medications) {
        for (const alarmTime of med.times) {
          // 현재 시간과 알람 시간이 일치하는지 확인
          if (currentTime === alarmTime) {
            
            // --- ✨ 3. 알람을 울리기 전에, 메모장을 먼저 확인합니다. ---
            const alarmId = `${med.id}-${alarmTime}`; // 각 알람의 고유 ID 생성
            if (!triggeredAlarmsThisMinute.value.includes(alarmId)) {
              
              // 메모장에 없으면, 알람을 울리고 메모장에 기록합니다.
              console.log(`알람 발생! 약: ${med.name}, 시간: ${alarmTime}`);
              onAlarmTrigger(med.name);
              triggeredAlarmsThisMinute.value.push(alarmId);
            }
          }
        }
      }
    }, 1000); // 1초마다 확인

    timerStore.setIntervalId(id);
    console.log('알람 감시를 시작합니다. ID:', id);
  };

  const stopChecking = () => {
    timerStore.clearIntervalId();
    console.log('알람 감시를 중지합니다.');
  };

  return { startChecking, stopChecking };
}