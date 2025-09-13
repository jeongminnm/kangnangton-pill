import { defineStore } from 'pinia';
import { ref } from 'vue';

export const usePrescriptionStore = defineStore('prescription', () => {
  // AI 분석 결과를 저장할 변수
  const analysisResult = ref(null);

  // 분석 결과를 스토어에 저장하는 함수
  function setResult(result) {
    analysisResult.value = result;
  }

  // 스토어를 깨끗하게 비우는 함수 (나중에 필요)
  function clearResult() {
    analysisResult.value = null;
  }

  return { analysisResult, setResult, clearResult };
});