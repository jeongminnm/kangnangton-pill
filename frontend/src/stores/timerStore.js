import { defineStore } from 'pinia';
import { ref } from 'vue';

export const useTimerStore = defineStore('timer', () => {
  // setInterval의 ID를 저장할 상태
  const intervalId = ref(0);

  // ID를 설정하는 액션
  function setIntervalId(id) {
    intervalId.value = id;
  }

  // ID를 초기화(clear)하는 액션
  function clearIntervalId() {
    if (intervalId.value !== 0) {
      clearInterval(intervalId.value);
      intervalId.value = 0;
    }
  }

  return { intervalId, setIntervalId, clearIntervalId };
});