import { FirebaseApp, initializeApp } from 'firebase/app';
import { getMessaging, getToken, onMessage, Messaging } from "firebase/messaging";

/**
 * WebPushClient class to handle Firebase Cloud Messaging.
 * It initializes the Firebase app with the provided configuration.
 */
export default class WebPushClient {
    // Vite exposes env variables with a VITE_ prefix.
    // Make sure your .env file has VITE_FIREBASE_CLOUD_MESSAGE_AUTH_CONFIG
    fcmAuth: object = JSON.parse(import.meta.env.FIREBASE_CLOUD_MESSAGE_AUTH_CONFIG);
    publicKey: string = import.meta.env.FIREBASE_CLOUD_MESSAGE_PUBLIC_KEY;
    app: FirebaseApp
    messageApp: Messaging

    constructor() {
        this.app = initializeApp(this.fcmAuth)
        this.messageApp = getMessaging(this.app);
        this.listenForForegroundMessages();
    }

    private async registerServiceWorker(): Promise<ServiceWorkerRegistration | undefined> {
        if ('serviceWorker' in navigator) {
            try {
                const fcmAuthConfig = encodeURIComponent(JSON.stringify(this.fcmAuth));
                // The service worker must be in the scope of the app.
                // Placing it in /public ensures it's at the root.
                const registration = await navigator.serviceWorker.register(`/firebase-messaging-sw.js?fcmAuthConfig=${fcmAuthConfig}`);
                console.log('Service Worker registered with scope:', registration.scope);
                return registration;
            } catch (error) {
                console.error('Service Worker registration failed:', error);
            }
        }
        return undefined;
    }

    private listenForForegroundMessages() {
        onMessage(this.messageApp, (payload) => {
            console.log('Message received in foreground. ', payload);
            // Here you could show an in-app notification or update the UI
            // For an "alarm", you might want to play a sound or show a modal.
            // For now, we'll just log it.
            alert(`Foreground message received: ${payload.data?.title || 'No title'}`);
        });
    }

    async getToken() {
        try {
            const registration = await this.registerServiceWorker();
            const token = await getToken(this.messageApp, { vapidKey: this.publicKey, serviceWorkerRegistration: registration });
            if (token) {
                return token;
            } else {
                console.log('No registration token available. Request permission to generate one.');
                // You might want to ask for permission here.
                throw new Error("No registration token available. Request permission to generate one.");
            }
        } catch (err) {
            console.error('An error occurred while retrieving token. ', err);
            throw err;
        }
    }
}
