<template>
  <!-- 모달의 헤더 부분 -->
  <ion-header>
    <ion-toolbar>
      <ion-title>알림</ion-title>
      <!-- 닫기 버튼 -->
      <ion-buttons slot="end">
        <ion-button @click="closeModal">닫기</ion-button>
      </ion-buttons>
    </ion-toolbar>
  </ion-header>

  <!-- 모달의 실제 내용 부분 -->
  <ion-content class="ion-padding">
    <div class="alarm-content">
      <!-- 이모지와 텍스트 -->
      <h2>⏰ 약 드세요!! 💊</h2>
      <p>지금은 '타이레놀'을 복용할 시간입니다.</p>

      <!-- 3개의 버튼 -->
      <div class="button-group">
        <ion-button @click="handleAction('taken')" >먹었음</ion-button>
        <ion-button @click="handleAction('later')" color="medium" >나중에</ion-button>
        <ion-button @click="handleAction('skip')" color="light" >싫음</ion-button>
      </div>
    </div>
  </ion-content>
</template>

<script setup>
import {
  IonHeader, IonToolbar, IonTitle, IonContent, IonButtons, IonButton
} from '@ionic/vue';

// 이 컴포넌트가 'close' 이벤트를 발생시킬 수 있다고 정의합니다.
const emit = defineEmits(['close']);

// '닫기' 버튼이나 다른 액션 버튼을 눌렀을 때 이 함수를 호출해서
// 부모 컴포넌트에게 "나 닫아줘!" 라고 신호를 보냅니다.
const closeModal = () => {
  emit('close');
};

// 3개 버튼의 동작을 처리하는 함수
const handleAction = (action) => {
  if (action === 'taken') {
    alert('복용 기록을 저장했습니다!');
  } else if (action === 'later') {
    alert('10분 뒤에 다시 알려드릴게요!');
  } else if (action === 'skip') {
    alert('이번 복용을 건너뜁니다.');
  }
  closeModal(); // 어떤 버튼을 누르든 모달을 닫습니다.
};
</script>

<style scoped>
.alarm-content {
  display: flex;
  flex-direction: column;
  justify-content: center;
  align-items: center;
  height: 100%;
  text-align: center;
}
h2 {
  font-size: 28px;
  font-weight: bold;
  margin-bottom: 8px;
}
p {
  font-size: 16px;
  color: #666;
  margin-bottom: 40px;
}
/* 바꾼 후 */
.button-group {
  display: flex; /* 자식 요소들을 가로로 배치 */
  width: 100%;
  gap: 10px; /* 버튼들 사이의 간격을 10px로 설정 */
}

ion-button {
  flex: 1; /* 모든 버튼이 1:1:1 비율로 공간을 공평하게 나눠가짐 */
  margin: 0; /* 불필요한 기본 마진을 제거 */
}
</style>