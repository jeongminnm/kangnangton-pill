/// <reference types="vite/client" />

interface ViteTypeOptions {
    strictImportEnv: unknown
}

interface ImportMetaEnv {
    readonly FIREBASE_CLOUD_MESSAGE_AUTH_CONFIG: string
    readonly FIREBASE_CLOUD_MESSAGE_PUBLIC_KEY: string
    readonly VITE_BASE_URL: string
}

interface ImportMeta {
    readonly env: ImportMetaEnv
}