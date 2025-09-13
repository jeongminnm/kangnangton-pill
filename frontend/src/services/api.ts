import * as apiProto from "./apiProto";
// 백엔드 서버의 기본 주소입니다.

const BASE_URL = import.meta.env.VITE_BASE_URL;

/**
 * 처방전 이미지를 서버에 업로드하고, 분석된 약 목록을 받아오는 함수
 * @param {File} imageFile - 사용자가 선택한 이미지 파일
 * @returns {Promise<object>} - 서버로부터 받은 분석 결과 데이터 (OCRPrescriptionSchema 형태)
 */
export async function uploadPrescription(imageFile: File): Promise<apiProto.OCRPrescriptionSchema> {
    const formData = new FormData();
    formData.append('file', imageFile);


    const response = await fetch(`${BASE_URL}/prescriptionToDrugs`, {
        method: 'POST',
        body: formData,
    });

    if (!response.ok)
        throw new Error();

    return response.json();

}

/**
 * OCR로 분석된 처방전 데이터를 서버에 저장 요청하는 함수 (현재는 가짜 API)
 * @param {object} prescriptionData - ResultPage에서 받은, 약 정보가 담긴 객체
 * @returns {Promise<object>} - 저장이 성공했다는 가짜 응답 객체
 */
export async function savePrescriptionDrugs(prescriptionData: object): Promise<object> {
    // TODO: 이 부분은 백엔드 기능이 완성되면 실제 API 호출 코드로 변경될 예정입니다.
    console.log('서버로 전송할 약 정보:', prescriptionData);

    // 현재는 실제 서버 요청 대신, 1초 후에 성공한 것처럼 응답을 반환합니다.
    // 이를 통해 프론트엔드에서 '저장 중 -> 저장 완료' UI 흐름을 미리 개발하고 테스트할 수 있습니다.
    return new Promise(resolve => {
        setTimeout(() => {
            resolve({ success: true, message: '데이터가 성공적으로 저장되었습니다.' });
        }, 1000);
    });
}


/**
 * 약 이름 키워드로 약 목록을 검색합니다.
 * @param {string} keyword - 사용자가 입력한 검색어
 * @returns {Promise<FastAPI.components.schemas.DrugSearch[]>} - 검색된 약 목록
 */
export async function searchMedicinesByName(keyword: string): Promise<apiProto.DrugSearch[]> {
    if (!keyword) {
        return [];
    }

    const response = await fetch(`${BASE_URL}/searchDrugs?name=${keyword}`);

    if (!response.ok) {
        if (response.status === 404) {
            //API returns 404 when no drugs found
            return [];
        }

        const errorData = await response.json();
        throw new Error(errorData.detail || '서버에서 오류가 발생했습니다.');
    }

    return response.json();
}

export async function registerWebpushToken(uid: string, token: string): Promise<void> {
    const baseUser = await (await fetch(`${BASE_URL}/users/${uid}`)).json() as apiProto.User;
    baseUser.alert_token = token;
    return fetch(`${BASE_URL}/users/${uid}`, {
        method: 'PUT',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify(baseUser),
    }).then()
}
/**
 * 사용자 정보를 가져오는 함수
 * @param {string} uid - 사용자 ID
 * @returns {Promise<apiProto.User>} - 사용자 정보 객체
 */
export async function getUserInfo(uid: string): Promise<apiProto.User | undefined> {
    const response = await fetch(`${BASE_URL}/users/${uid}`);
    if (!response.ok)
        return
    return response.json();
}