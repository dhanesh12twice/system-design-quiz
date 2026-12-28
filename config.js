// Settings for the web version on GitHub Pages
const SOURCE='questions.json';
document.head.insertAdjacentHTML('beforeend','<link rel="manifest" href="manifest.webmanifest"><link rel="apple-touch-icon" href="icons/icon-192.png"><link rel="icon" href="icons/icon-192.png"><meta name="theme-color" content="#4fb3e8" media="(prefers-color-scheme: light)"><meta name="theme-color" content="#17496b" media="(prefers-color-scheme: dark)">');
if('serviceWorker' in navigator)navigator.serviceWorker.register('sw.js');
