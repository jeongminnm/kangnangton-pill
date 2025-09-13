/* eslint-env serviceworker */
// public/sw.js

// Make sure to use the same version as your 'firebase' package
importScripts('https://www.gstatic.com/firebasejs/12.0.0/firebase-app-compat.js');
importScripts('https://www.gstatic.com/firebasejs/12.0.0/firebase-messaging-compat.js');

try {
    const params = new URL(location).searchParams;
    const fcmAuthConfigParam = params.get('fcmAuthConfig');

    if (fcmAuthConfigParam) {
        const fcmAuthConfig = JSON.parse(decodeURIComponent(fcmAuthConfigParam));

        // Initialize Firebase
        if (firebase.apps.length === 0) {
            firebase.initializeApp(fcmAuthConfig);
        }

        const messaging = firebase.messaging();

        messaging.onBackgroundMessage((payload) => {
            console.log(
                '[sw.js] Received background message ',
                payload
            );

            // The server can send a payload with 'title' and 'body' in the 'data' field.
            const notificationTitle = payload.data.title || 'New Message';
            const notificationOptions = {
                body: payload.data.body || 'You have a new message.',
                icon: '/favicon.png',
                badge: '/favicon.png',
                vibrate: [500, 110, 500, 110, 450, 110, 200, 110, 170, 40, 450, 110, 200, 110, 170, 40, 500], // A more "alarming" vibration
                requireInteraction: true, // Requires user interaction to dismiss
                tag: 'medication-alarm'
            };

            self.registration.showNotification(notificationTitle, notificationOptions);
        });
    } else {
        console.error("Firebase config not found in service worker, cannot initialize messaging.");
    }
} catch (e) {
    console.error("Error in service worker", e);
}


self.addEventListener('notificationclick', (event) => {
    console.log('[sw.js] Notification click Received.');

    event.notification.close();

    // This opens the app to the root page.
    // You can customize this to open a specific page.
    event.waitUntil(
        clients.openWindow('/')
    );
});
