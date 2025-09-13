// 파일 위치: src/stores/medicationStore.js
import { defineStore } from 'pinia';
import { ref } from 'vue';

export const useMedicationStore = defineStore('medications', () => {
  const medications = ref([
    { 
      id: 1, 
      name: '타이레놀', 
      times: ['07:20', '19:20'],
      imageUrl: 'https://images.unsplash.com/photo-1582296291680-e794951475c7?w=800&auto=format&fit=crop&q=60&ixlib=rb-4.0.3&ixid=M3wxMjA3fDB8MHxzZWFyY2h8Mnx8dGF5bGVub2x8ZW58MHx8MHx8fDA%3D',
      dosage: '성인 기준 1회 1~2정씩 1일 3~4회 복용',
      precautions: '음주 시 복용하지 마십시오.',
    },
    { 
      id: 2, 
      name: '비타민C', 
      times: ['09:00'],
      imageUrl: 'https://images.unsplash.com/photo-1622288001716-e4d6d1b2413e?q=80&w=2940&auto=format&fit=crop&ixlib=rb-4.0.3&ixid=M3wxMjA3fDB8MHxwaG90by1wYWdlfHx8fGVufDB8fHx8fA%3D%3D',
      dosage: '성인 기준 1일 1회 1정 복용',
      precautions: '특이체질 또는 알레르기 체질인 경우 성분을 확인 후 섭취하십시오.',
    },
  ]);

  const records = ref({});
  let nextId = 10;

  function addMedication(med) {
    const newMed = { id: nextId++, ...med };
    medications.value.unshift(newMed);
  }

  function addMultipleMedications(medsArray) {
    const newMeds = medsArray.map(med => ({
      id: nextId++,
      ...med
    }));
    medications.value.unshift(...newMeds);
  }

  function toggleRecord(date, medId, time) {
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
      delete records.value[date][medId][time];
    } else {
      records.value[date][medId][time] = 'taken';
    }
  }

  function deleteMedication(medId) {
    const index = medications.value.findIndex(med => med.id === medId);
    if (index !== -1) {
      medications.value.splice(index, 1);
    }
  }

  return { 
    medications, 
    records,
    addMedication, 
    addMultipleMedications,
    toggleRecord,
    deleteMedication
  };
});