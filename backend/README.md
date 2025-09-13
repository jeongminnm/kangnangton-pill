이거 최종 아니고 브레인스토밍용 파일이니까 이거 보지 말고 Swagger 문서 참고할 것

# API

GET user(uid: str) -> User
POST userDrug(uid: str, drug: Drug[]) -> User

POST fromPrescription(prescription: File) -> DrugInference[]

GET detailedDrugInfo(id: str) -> DrugDetail

// name과 id 중 하나만 입력 가능
// 그렇다고 둘 다 없으면 안됨
GET searchDrugInfo(name:str?, id:str?, amount:int=5)->DrugSearch[]
# DrugInference
처방전에서 약들을 추론함, Gemini API 기반

DrugInference {
    name:str
    image:str?
    dose: DrugInferenceDose   
}

DrugInferenceDose{
    dose_per_day: int
    amount_per_dose: float
    total_days: int
}

# DrugSearch
약품 검색 결과, EasyDrug API 기반(폴백으로 식약처 등록을 검색)
DrugSearch {
    id: str
    name: str
    image: str?
}

# User
사용자 정보, 약품 목록을 포함함
User {
    id: str // 앱에서는 androidId, 웹에서는 랜덤 생성해서 LocalStorage에 저장하고 꺼내쓰기
    name: str
    drug: Drug[] // 사용자가 복용하는 약품 목록
}

# Drug
Drug {
    id: str
    name: str
    image: str?
    alarm: Time[]
}
Time = "HH:MM", 24시간제

# DrugDetail
자세히 링크: `https://nedrug.mfds.go.kr/pbp/CCBBB01/getItemDetail?itemSeq=${id}`
DrugDetail {
    id: str
    name: str
    image: str?
    description: str // 약품 설명, 크기가 크니 필요시만 사용
    alarm: Time[]
}
