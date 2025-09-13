// Declaration file for FastAPI components schemas, from OpenAPI spec


export interface OCRPrescriptionSchema {
    drugs: DrugInferenced[];
}
export interface DrugInferenced {
    id: number;
    name: string;
    dose_per_day: number;
    amount_per_dose: number;
    total_days: number;
}
export interface User {
    uid: string;
    name: string;
    drugs: Drug[];
    alert: string[];
    alert_token?: string;
}

export interface DrugSearch {
    id: number;
    name: string;
    image?: string;
}
export interface Drug {
    drug_id: string;
    alert_at?: string;
};
export interface DrugDetail extends Drug {
    description_usage: string
    description_effect: string
    description_notice: string
}