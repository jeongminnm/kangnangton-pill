import { createRouter, createWebHistory } from '@ionic/vue-router';
import { RouteRecordRaw } from 'vue-router';

import Welcome from '../views/Welcome.vue';
import HomePage from '../views/HomePage.vue';
import AddMedicationPage from '../views/AddMedicationPage.vue';
import PrescriptionPage from '../views/PrescriptionPage.vue';
import UploadPage from '../views/UploadPage.vue';
import ResultPage from '../views/ResultPage.vue';
import RegisterPrescriptionPage from '../views/RegisterPrescriptionPage.vue';
import MedicationRecordPage from '../views/MedicationRecordPage.vue';
import MedicationDetailPage from '../views/MedicationDetailPage.vue';

const routes: Array<RouteRecordRaw> = [
  {
    path: '/',
    name: 'Welcome',
    component: Welcome,
  },
  {
    path: '/home',
    name: 'Home',
    component: HomePage,
  },
  {
    path: '/add',
    name: 'AddMedication',
    component: AddMedicationPage,
  },
  {
    path: '/prescription',
    name: 'Prescription',
    component: PrescriptionPage,
  },
  {
    path: '/upload',
    name: 'Upload',
    component: UploadPage,
  },
  {
    path: '/result',
    name: 'Result',
    component: ResultPage,
  },
  {
    path: '/register-prescription',
    name: 'RegisterPrescription',
    component: RegisterPrescriptionPage,
  },
  {
    path: '/record',
    name: 'Record',
    component: MedicationRecordPage,
  },
  // ▼▼▼ 2. 바로 이 동적 경로 설정이 빠져있었습니다! ▼▼▼
  {
    path: '/medication/:id', // 콜론(:)은 이 부분이 '변수'라는 뜻입니다.
    name: 'MedicationDetail',
    component: MedicationDetailPage,
  },
   {
    path: '/medication/:id', // 동적 경로 설정
    name: 'MedicationDetail',
    component: MedicationDetailPage,
  },
];

const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes,
});

export default router;