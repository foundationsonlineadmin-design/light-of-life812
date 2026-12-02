const root = document.querySelector('#home-page');
const requestedLanguage = new URLSearchParams(location.search).get('lang');
const lang = requestedLanguage === 'hi' || requestedLanguage === 'ne' || requestedLanguage === 'en' ? requestedLanguage : progressStore.getLanguage();
const data = catalog[lang];
progressStore.setLanguage(lang);
const copy = lang === 'hi' ? {
  title: 'जीवन की ज्योति',
  lessons: 'पाठ शुरू करें',
  installTitle: 'ऐप इंस्टॉल करें',
  installDescription: 'अपने डिवाइस के लिए निर्देश देखने हेतु नीचे चुनें।',
  installButton: 'ऐप इंस्टॉल करें',
  android: 'Android फ़ोन या टैबलेट',
  androidSteps: 'Chrome में ऊपर <b>ऐप इंस्टॉल करें</b> पर टैप करें। अगर यह बटन उपलब्ध न हो, तो Chrome मेनू खोलें और <b>ऐप इंस्टॉल करें</b> या <b>होम स्क्रीन पर जोड़ें</b> चुनें। अन्य ब्राउज़र में मेनू से <b>होम स्क्रीन पर जोड़ें</b> चुनें।',
  windows: 'Windows PC',
  windowsSteps: 'Microsoft Edge में पता बार का <b>ऐप उपलब्ध है</b> आइकन चुनें, या मेनू में <b>Apps → Install this site as an app</b> खोलें। Chrome में पता बार का इंस्टॉल आइकन चुनें या मेनू में <b>Install page as app</b> चुनें।',
  mac: 'Mac',
  macSteps: 'Safari (macOS Sonoma 14 या नया) में मेनू बार से <b>File → Add to Dock</b> चुनें। Chrome या Edge में पता बार का इंस्टॉल आइकन चुनें या ब्राउज़र मेनू से इंस्टॉल करें।',
  apple: 'iPhone या iPad',
  appleSteps: 'Safari में <b>शेयर</b> बटन टैप करें, <b>होम स्क्रीन पर जोड़ें</b> चुनें, फिर <b>जोड़ें</b> टैप करें। अगर <b>वेब ऐप के रूप में खोलें</b> दिखे, तो उसे चालू करें।',
  other: 'अन्य डिवाइस या ब्राउज़र',
  otherSteps: 'अपने ब्राउज़र का मेनू खोलें और <b>ऐप इंस्टॉल करें</b> या <b>होम स्क्रीन पर जोड़ें</b> चुनें।',
  logoAlt: 'जीवन की ज्योति का लोगो',
  brand: 'जीवन की ज्योति',
  documentTitle: 'जीवन की ज्योति — बाइबल खोज श्रृंखला'
} : lang === 'ne' ? {
  title:'जीवनको ज्योति',lessons:'पाठ सुरु गर्नुहोस्',installTitle:'जीवनको ज्योति एप राख्नुहोस्',installDescription:'एप राख्ने तरिका हेर्न आफ्नो उपकरण छान्नुहोस्।',installButton:'एप राख्नुहोस्',
  android:'Android फोन वा ट्याब्लेट',androidSteps:'Chrome मा माथिको <b>एप राख्नुहोस्</b> बटन थिच्नुहोस्। बटन नदेखिए Chrome को मेनु खोलेर <b>Install app</b> वा <b>Add to Home screen</b> छान्नुहोस्।',
  windows:'Windows कम्प्युटर',windowsSteps:'Microsoft Edge वा Chrome को मेनुमा रहेको एप राख्ने विकल्प छान्नुहोस्।',
  mac:'Mac',macSteps:'Safari मा <b>File → Add to Dock</b> छान्नुहोस्। Chrome वा Edge मा ठेगाना पट्टीको install आइकन छान्नुहोस्।',
  apple:'iPhone वा iPad',appleSteps:'Safari मा <b>Share</b> बटन थिच्नुहोस्, <b>Add to Home Screen</b> छान्नुहोस्, अनि <b>Add</b> थिच्नुहोस्।',
  other:'अन्य उपकरण वा ब्राउजर',otherSteps:'ब्राउजरको मेनु खोलेर <b>Install app</b> वा <b>Add to Home screen</b> छान्नुहोस्।',
  logoAlt:'जीवनको ज्योति लोगो',brand:'जीवनको ज्योति',documentTitle:'जीवनको ज्योति — बाइबल अध्ययन शृङ्खला'
} : {
  title: 'Light of Life',
  lessons: 'Start lessons',
  installTitle: 'Install Light of Life',
  installDescription: 'Choose your device below for installation steps.',
  installButton: 'Install app',
  android: 'Android phone or tablet',
  androidSteps: 'In Chrome, tap <b>Install app</b> above. If the button is unavailable, open Chrome’s menu and choose <b>Install app</b> or <b>Add to Home screen</b>. In other browsers, use the menu’s <b>Add to Home screen</b> option.',
  windows: 'Windows PC',
  windowsSteps: 'In Microsoft Edge, select the <b>App available</b> icon in the address bar, or choose <b>Apps → Install this site as an app</b> from the menu. In Chrome, select the install icon in the address bar or choose <b>Install page as app</b> from the menu.',
  mac: 'Mac',
  macSteps: 'In Safari (macOS Sonoma 14 or later), choose <b>File → Add to Dock</b>. In Chrome or Edge, select the install icon in the address bar or choose the install option in the browser menu.',
  apple: 'iPhone or iPad',
  appleSteps: 'In Safari, tap <b>Share</b>, choose <b>Add to Home Screen</b>, then tap <b>Add</b>. If shown, turn on <b>Open as Web App</b>.',
  other: 'Other device or browser',
  otherSteps: 'Open your browser menu and choose <b>Install app</b> or <b>Add to Home screen</b>.',
  logoAlt: 'Light of Life logo',
  brand: 'LIGHT OF LIFE',
  documentTitle: 'Light of Life — Discovery Bible Series'
};
document.documentElement.lang = lang;
document.title = copy.documentTitle;
document.querySelector('.topbar .brand').href = `home.html?lang=${lang}`;
document.querySelector('.topbar .brand').setAttribute('aria-label', copy.brand);
document.querySelector('.language-shortcut').setAttribute('aria-label', lang === 'hi' ? 'भाषा चुनें' : lang==='ne'?'भाषा छान्नुहोस्':'Choose language');
document.querySelector('.tracking-shortcut')?.setAttribute('aria-label', lang === 'hi' ? 'समूह की प्रगति' : lang==='ne'?'समूहको प्रगति':'Group progress');
document.querySelector('#share-btn')?.setAttribute('aria-label', lang === 'hi' ? 'पेज साझा करें' : lang==='ne'?'पृष्ठ साझा गर्नुहोस्':'Share this page');
root.innerHTML = `<section class="language-home-hero ${lang === 'hi' ? 'hindi' : lang==='ne'?'nepali':''}">
  <div class="language-home-copy"><h1>${copy.title}</h1>
  ${copy.intro ? `<p>${copy.intro}</p>` : ''}
  <a class="primary-btn lessons-entry" href="language.html?lang=${lang}">${copy.lessons}<span aria-hidden="true">→</span></a></div>
  <span class="language-home-logo-frame ${lang === 'hi' ? 'hindi-logo' : lang === 'ne' ? 'nepali-logo' : 'english-logo'}"><img class="language-home-logo" src="${data.logo}" alt="${copy.logoAlt}"></span>
</section>
<section class="install-guide ${lang === 'hi' ? 'hindi' : lang==='ne'?'nepali':''}" id="install-instructions">
  <div><h2>${copy.installTitle}</h2><p>${copy.installDescription}</p><button class="primary-btn" id="install-guide-btn">${copy.installButton} <span aria-hidden="true">↓</span></button></div>
  <div class="install-steps"><details data-install-platform="android"><summary>${copy.android}</summary><p>${copy.androidSteps}</p></details><details data-install-platform="windows"><summary>${copy.windows}</summary><p>${copy.windowsSteps}</p></details><details data-install-platform="mac"><summary>${copy.mac}</summary><p>${copy.macSteps}</p></details><details data-install-platform="ios"><summary>${copy.apple}</summary><p>${copy.appleSteps}</p></details><details data-install-platform="other"><summary>${copy.other}</summary><p>${copy.otherSteps}</p></details></div>
</section>`;
if (lang === 'hi' || lang==='ne') {
  const ne=lang==='ne';
  const sizeToggle = document.querySelector('#text-size-toggle');
  sizeToggle.setAttribute('aria-label', ne?'पाठको आकार':'पाठ का आकार');
  document.querySelector('#text-size-panel').setAttribute('aria-label', ne?'पाठको आकार नियन्त्रण':'पाठ का आकार नियंत्रित करें');
  document.querySelector('.text-size-panel-title').textContent = ne?'पाठको आकार':'पाठ का आकार';
  document.querySelector('#text-size-decrease').setAttribute('aria-label', ne?'पाठ सानो बनाउनुहोस्':'पाठ छोटा करें');
  document.querySelector('#text-size-increase').setAttribute('aria-label', ne?'पाठ ठूलो बनाउनुहोस्':'पाठ बड़ा करें');
  document.querySelector('#text-size-reset').textContent = ne?'फेरि मिलाउनुहोस्':'रीसेट';
}
document.querySelector('#install-guide-btn').addEventListener('click', () => window.startInstallFlow?.());
if (location.hash === '#install-instructions') window.openInstallGuidance?.();
