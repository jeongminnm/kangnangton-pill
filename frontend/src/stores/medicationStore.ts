import { defineStore } from 'pinia';
import { ref } from 'vue';

// 복용 상태 타입
export type MedicationStatus = 'taken' | 'not_taken' | 'pending';

// 시간별 기록 타입: '07:20' 같은 시간 문자열 → 상태
export type TimeBasedRecord = Record<string, MedicationStatus>;

// 날짜별 기록 타입: 약ID → 시간별 기록
export type DailyRecord = Record<number, TimeBasedRecord>;

// 전체 기록 타입: 날짜 문자열 → 날짜별 기록
export type MedicationRecords = Record<string, DailyRecord>;

export const useMedicationStore = defineStore('medications', () => {
  const medications = ref([
    { id: 1, name: '타이레놀', times: ['07:20', '19:20'] },
    { id: 2, name: '비타민C', times: ['09:00'] },
    { id: 3, name: '오메가3', times: ['13:00'] },
    { id: 4, name: '마그네슘', times: ['19:00'] },
  ]);

  const records = ref<MedicationRecords>({
    '2025-07-31': {
      1: { '07:20': 'taken', '19:20': 'pending' },
      2: { '09:00': 'taken' },
      3: { '13:00': 'not_taken' },
      4: { '19:00': 'taken' },
    },
    '2025-08-01': {
      1: { '07:20': 'taken' },
      2: { '09:00': 'taken' },
    },
  });

  function addMedication(med: { name: string; times: string[] }) {
    const newMed = { id: new Date().getTime(), ...med };
    medications.value.unshift(newMed);
  }

  // 날짜, 약ID, 시간별 상태 토글 함수
  function toggleRecord(date: string, medId: number, time: string) {
    if (!records.value[date]) {
      records.value[date] = {};
    }
    if (!records.value[date][medId]) {
      records.value[date][medId] = {};
    }

    const currentStatus = records.value[date][medId][time] ?? 'pending';

    if (currentStatus === 'taken') {
      records.value[date][medId][time] = 'not_taken';
    } else if (currentStatus === 'not_taken') {
      records.value[date][medId][time] = 'pending';
    } else {
      records.value[date][medId][time] = 'taken';
    }
  }

  return {
    medications,
    records,
    addMedication,
    toggleRecord,
  };
});
