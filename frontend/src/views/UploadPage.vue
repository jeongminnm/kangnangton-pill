<template>
  <ion-page>
    <ion-header>
      <ion-toolbar>
        <ion-buttons slot="start">
          <ion-back-button default-href="/home"></ion-back-button>
        </ion-buttons>
        <ion-title>처방전 업로드</ion-title>
      </ion-toolbar>
    </ion-header>
    <ion-content class="ion-padding">
      <h2>처방전 사진을 업로드 해주세요</h2>

      <!-- 1. 파일 선택을 위한 숨겨진 input -->
      <input type="file" @change="onFileSelected" ref="fileInput" style="display: none;" accept="image/*" />

      <!-- 2. 파일 선택을 유도하는 버튼 -->
      <ion-button expand="block" @click="triggerFileInput">
        <ion-icon slot="start" :icon="camera"></ion-icon>
        사진 선택하기
      </ion-button>

      <!-- 3. 선택된 이미지 미리보기 (선택사항) -->
      <div v-if="selectedImageURL" class="preview-container">
        <p>선택된 이미지:</p>
        <img :src="selectedImageURL" alt="처방전 미리보기" />
      </div>

      <!-- 4. 업로드 버튼 -->
      <ion-button expand="block" @click="handleUpload" :disabled="!selectedFile || isLoading">
        <ion-spinner v-if="isLoading"></ion-spinner>
        {{ isLoading ? '분석 중...' : 'AI로 분석하기' }}
      </ion-button>

    </ion-content>
  </ion-page>
</template>

<script setup>
import { ref } from 'vue';
import { useRouter } from 'vue-router';
import { 
  IonPage, IonHeader, IonToolbar, IonTitle, IonContent, IonButton, 
  IonIcon, IonButtons, IonBackButton, IonSpinner 
} from '@ionic/vue';
import { camera } from 'ionicons/icons';
import { uploadPrescription } from '@/services/api';

// ---  1. 새로운 스토어를 가져옵니다. ---
import { usePrescriptionStore } from '@/stores/prescriptionStore';

const router = useRouter();
// --- 2. 새로운 스토어를 사용할 준비를 합니다. ---
const prescriptionStore = usePrescriptionStore();

const fileInput = ref(null);
const selectedFile = ref(null);
const selectedImageURL = ref('');
const isLoading = ref(false);

const triggerFileInput = () => {
  fileInput.value.click();
};

const onFileSelected = (event) => {
  const file = event.target.files[0];
  if (file) {
    selectedFile.value = file;
    selectedImageURL.value = URL.createObjectURL(file);
  }
};

/**
 * 'AI로 분석하기' 버튼 클릭 시, 처방전 업로드 및 분석을 처리하는 함수
 */
const handleUpload = async () => {
  if (!selectedFile.value) {
    alert('먼저 사진을 선택해주세요.');
    return;
  }

  isLoading.value = true;

  try {
    // 1. 백엔드로부터 분석 결과를 받습니다.
    const analysisResult = await uploadPrescription(selectedFile.value);
    
    // ---  3. 가장 중요한 변경점! ---
    //    이제 state로 보내는 대신, 스토어에 있는 setResult 함수를 호출해서
    //    분석 결과를 안전하게 보관합니다.
    prescriptionStore.setResult(analysisResult);
    
    // 4. 데이터 전달 없이, 그냥 ResultPage로 페이지만 이동시킵니다.
    router.push({ name: 'Result' });

  } catch (error) {
    let errorMessage = '알 수 없는 오류가 발생했습니다.';
    if (error && error.message) {
      errorMessage = error.message;
    }
    alert(`분석에 실패했습니다.\n오류: ${errorMessage}`);
    console.error('분석 실패 상세 정보:', error);
  } finally {
    isLoading.value = false;
  }
};
</script>

<style scoped>
.preview-container {
  margin-top: 20px;
  text-align: center;
}
.preview-container img {
  max-width: 100%;
  max-height: 300px;
  border: 1px solid #ddd;
  border-radius: 4px;
}
ion-button {
  margin-top: 15px;
}
</style>