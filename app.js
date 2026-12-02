const app = document.querySelector('#app');
const initialLanguage = new URLSearchParams(location.search).get('lang');
if (initialLanguage === 'hi' || initialLanguage === 'ne' || initialLanguage === 'en') progressStore.setLanguage(initialLanguage);

function esc(s = '') {
  return String(s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
}
function langClass(lang) { return lang === 'hi' ? 'hindi' : lang === 'ne' ? 'nepali' : ''; }
function languageDestination(code) {
  const homeDestination = () => `home.html?lang=${code}&language-choice=1`;
  const returnTo = new URLSearchParams(location.search).get('return');
  if (!returnTo) return homeDestination();
  try {
    const target = new URL(returnTo, location.href);
    const page = target.pathname.split('/').pop();
    if (target.origin !== location.origin) return homeDestination();
    if (page === 'index.html') {
      if (target.hash !== '#progress') return homeDestination();
    } else if (!['home.html', 'language.html', 'lesson.html', 'bible.html'].includes(page)) {
      return homeDestination();
    }
    target.searchParams.delete('return');
    target.searchParams.set('lang', code);
    if (page === 'home.html') target.searchParams.set('language-choice', '1');
    // Use the app-relative filename: saved return paths may contain an old
    // local filesystem prefix such as /Users/.../outputs/.
    return `${page}${target.search}${target.hash}`;
  } catch {
    return homeDestination();
  }
}
function languageCard(language, code) {
  return `<a class="language-card" data-language="${code}" href="${esc(languageDestination(code))}"><img src="${language.logo}" alt="${esc(language.name)} logo"><span><h3 class="${langClass(code)}">${esc(language.native)}</h3>${language.tagline ? `<p>${esc(language.tagline)}</p>` : ''}</span><span class="card-arrow">›</span></a>`;
}
function languagePicker() {
  app.innerHTML = `<div class="page-head"><div><h1>Choose a language</h1></div><span class="pill">3 languages available</span></div><div class="language-grid">${['hi', 'ne', 'en'].map(code => languageCard(catalog[code], code)).join('')}</div>`;
}
function progressPage() {
  const lang = progressStore.getLanguage();
  const data = catalog[lang];
  const state = progressStore.getData();
  const group = progressStore.activeGroup(state);
  const completed = Object.entries(group.completed).filter(([key, value]) => value && key.startsWith(`${lang}:`));
  const trackableLessons = data.lessons.filter(item => !['jesus-film', 'jesus-story'].includes(item.id));
  const nextLesson = trackableLessons.find(item => !group.completed[`${lang}:${item.id}`]);
  const hi = lang === 'hi', ne=lang==='ne';
  const labels = ne ? {
    journey:'तपाईंको यात्रा',title:'प्रगति',description:'तपाईंले पूरा गरेका पाठहरू यस उपकरणमा सुरक्षित छन्।',select:'समूह छान्नुहोस्',create:'समूह बनाउनुहोस्',delete:'यो समूह हटाउनुहोस्',deleteButton:'समूह हटाउनुहोस्',deleteDefault:'पूर्वनिर्धारित समूह हटाउन मिल्दैन।',confirmDelete:'समूह “{name}” र यसको प्रगति हटाउने? यो फिर्ता गर्न सकिँदैन।',name:'समूहको नाम',createButton:'समूह बनाउनुहोस्',keep:'अर्को पाठ',tracking:'समूह',allDone:'यस समूहले सबै पाठ पूरा गरिसकेको छ।',complete:'पूरा भयो',empty:'तपाईंको पहिलो खोज पर्खिरहेको छ।',chooseLanguage:'सुरु गर्न भाषा छान्नुहोस्'
  } : {
    journey: hi ? 'आपकी यात्रा' : 'Your journey',
    title: hi ? 'प्रगति' : 'Progress',
    description: hi ? 'आपकी पूरी की गई पाठ-यात्रा इस डिवाइस पर सेव है।' : 'Your completed lessons are saved on this device.',
    select: hi ? 'समूह चुनें' : 'Choose group',
    create: hi ? 'नया समूह बनाएँ' : 'Create a group',
    delete: hi ? 'यह समूह हटाएँ' : 'Delete this group',
    deleteButton: hi ? 'समूह हटाएँ' : 'Delete group',
    deleteDefault: hi ? 'डिफ़ॉल्ट समूह हटाया नहीं जा सकता।' : 'The default group cannot be deleted.',
    confirmDelete: hi ? 'क्या आप समूह “{name}” और उसकी प्रगति हटाना चाहते हैं? यह बदलाव वापस नहीं किया जा सकता।' : 'Delete the group “{name}” and its progress? This cannot be undone.',
    name: hi ? 'समूह का नाम' : 'Group name',
    createButton: hi ? 'समूह बनाएँ' : 'Create group',
    keep: hi ? 'अगला पाठ' : 'Next lesson',
    tracking: hi ? 'समूह' : 'Group',
    allDone: hi ? 'इस समूह ने सभी पाठ पूरे कर लिए हैं।' : 'This group has completed every lesson.',
    complete: hi ? 'पूरा हुआ' : 'Completed',
    empty: hi ? 'आपकी पहली खोज प्रतीक्षा कर रही है।' : 'Your first discovery is waiting.',
    chooseLanguage: hi ? 'भाषा चुनें' : 'Choose a language to begin'
  };
  app.innerHTML = `<div class="page-head"><div><span class="eyebrow">${labels.journey}</span><h1 class="${langClass(lang)}">${labels.title}</h1><p class="${langClass(lang)}">${labels.description}</p></div></div>
    <section class="group-manager ${langClass(lang)}"><label for="progress-group-select">${labels.select}</label><select id="progress-group-select" aria-label="${labels.select}">${state.groups.map(item => `<option value="${esc(item.id)}" ${item.id === group.id ? 'selected' : ''}>${esc(item.name)}</option>`).join('')}</select>
      <details class="group-create"><summary>${labels.create}</summary><form id="create-group-form"><label for="new-group-name">${labels.name}</label><input id="new-group-name" name="name" maxlength="60" required autocomplete="off"><button class="primary-btn" type="submit">${labels.createButton}</button></form></details>
      <details class="group-delete"><summary>${labels.delete}</summary><div class="group-delete-content"><p>${group.id === 'group-default' ? labels.deleteDefault : esc(group.name)}</p><button id="delete-group-btn" class="danger-btn" type="button" ${group.id === 'group-default' || state.groups.length <= 1 ? 'disabled' : ''}>${labels.deleteButton}</button></div></details></section>
    <section class="progress-summary ${langClass(lang)}"><div><h2>${labels.keep}</h2><p>${labels.tracking}: ${esc(group.name)}</p>${nextLesson ? `<a class="next-lesson-link" href="lesson.html?lang=${lang}&id=${encodeURIComponent(nextLesson.id)}">${esc(nextLesson.title)} →</a>` : `<p class="next-lesson-complete">${labels.allDone}</p>`}</div><div class="progress-count">${completed.length}<span style="font-size:19px;color:#f5e6d1"> / ${data.lessons.length}</span></div></section>
    ${completed.length ? `<div class="lesson-list">${completed.map(([key]) => { const id = key.split(':')[1], lesson = data.lessons.find(item => item.id === id); return lesson ? `<a class="lesson-row is-done" href="lesson.html?lang=${lang}&id=${encodeURIComponent(id)}"><span class="lesson-number">${lesson.number === 'Intro' ? '✦' : String(lesson.number).padStart(2, '0')}</span><span><h3 class="${langClass(lang)}">${esc(lesson.title)}</h3><p>${esc(lesson.ref)}</p></span><span class="lesson-completion" role="img" aria-label="${labels.complete}" title="${labels.complete}">✓</span></a>` : ''; }).join('')}</div>` : `<div class="empty-note ${langClass(lang)}">${labels.empty}<br><a class="text-link" href="index.html#language">${labels.chooseLanguage} →</a></div>`}`;

  document.querySelector('#progress-group-select').addEventListener('change', event => {
    progressStore.setActiveGroup(event.target.value);
    progressPage();
  });
  document.querySelector('#create-group-form').addEventListener('submit', event => {
    event.preventDefault();
    if (progressStore.createGroup(document.querySelector('#new-group-name').value)) progressPage();
  });
  document.querySelector('#delete-group-btn').addEventListener('click', () => {
    const selected = progressStore.activeGroup();
    const prompt = labels.confirmDelete.replace('{name}', selected.name);
    if (selected.id !== 'group-default' && window.confirm(prompt) && progressStore.deleteGroup(selected.id)) progressPage();
  });
}
function setInterfaceLanguage(lang, progressView) {
  const hi = progressView && lang === 'hi', ne=progressView&&lang==='ne';
  document.documentElement.lang = progressView ? lang : 'en';
  document.title = progressView ? (hi ? 'प्रगति — जीवन की ज्योति' : ne ? 'प्रगति — जीवनको ज्योति' : 'Progress — Light of Life') : 'Choose a language — Light of Life';
  const nav = document.querySelector('.bottom-nav');
  nav?.setAttribute('aria-label', hi ? 'मुख्य नेविगेशन' : ne ? 'मुख्य नेभिगेसन' : 'Main navigation');
  const homeLink = document.querySelector('[data-nav="home"]');
  const progressLink = document.querySelector('[data-nav="progress"]');
  if (homeLink) homeLink.innerHTML = `<span>⌂</span>${hi ? 'होम' : ne ? 'गृहपृष्ठ' : 'Home'}`;
  if (progressLink) progressLink.innerHTML = `<span>◷</span>${hi ? 'प्रगति' : ne ? 'प्रगति' : 'Progress'}`;
  const installFloat = document.querySelector('#install-float-btn');
  const footerHindi = progressStore.getLanguage() === 'hi', footerNepali=progressStore.getLanguage()==='ne';
  if (installFloat) {
    installFloat.hidden = progressView;
    const label = installFloat.querySelector('span');
    if (label) label.textContent = footerHindi ? 'ऐप डाउनलोड करें' : footerNepali ? 'एप डाउनलोड गर्नुहोस्' : 'Download App';
  }
  document.querySelector('.language-shortcut')?.setAttribute('aria-label', hi ? 'भाषा चुनें' : ne ? 'भाषा छान्नुहोस्' : 'Choose language');
  document.querySelector('.tracking-shortcut')?.setAttribute('aria-label', hi ? 'समूह की प्रगति' : ne ? 'समूहको प्रगति' : 'Group progress');
  document.querySelector('#share-btn')?.setAttribute('aria-label', hi ? 'पेज साझा करें' : ne ? 'पृष्ठ साझा गर्नुहोस्' : 'Share this page');
  document.querySelector('.avatar')?.setAttribute('aria-label', hi ? 'आपकी प्रगति' : ne ? 'तपाईंको प्रगति' : 'Your progress');
  if (hi || ne) {
    const nepaliText={toggle:'पाठको आकार',panel:'पाठको आकार नियन्त्रण',decrease:'पाठ सानो बनाउनुहोस्',increase:'पाठ ठूलो बनाउनुहोस्',reset:'फेरि मिलाउनुहोस्'};
    document.querySelector('#text-size-toggle')?.setAttribute('aria-label', 'पाठ का आकार');
    document.querySelector('#text-size-panel')?.setAttribute('aria-label', ne?nepaliText.panel:'पाठ का आकार नियंत्रित करें');
    const title = document.querySelector('.text-size-panel-title'); if (title) title.textContent = ne?nepaliText.toggle:'पाठ का आकार';
    document.querySelector('#text-size-toggle')?.setAttribute('aria-label', ne?nepaliText.toggle:'पाठ का आकार');
    document.querySelector('#text-size-decrease')?.setAttribute('aria-label', ne?nepaliText.decrease:'पाठ छोटा करें');
    document.querySelector('#text-size-increase')?.setAttribute('aria-label', ne?nepaliText.increase:'पाठ बड़ा करें');
    const reset = document.querySelector('#text-size-reset'); if (reset) reset.textContent = ne?nepaliText.reset:'रीसेट';
  } else {
    document.querySelector('#text-size-toggle')?.setAttribute('aria-label', 'Text size');
    document.querySelector('#text-size-panel')?.setAttribute('aria-label', 'Text size controls');
    const title = document.querySelector('.text-size-panel-title'); if (title) title.textContent = 'Text size';
    document.querySelector('#text-size-decrease')?.setAttribute('aria-label', 'Decrease text size');
    document.querySelector('#text-size-increase')?.setAttribute('aria-label', 'Increase text size');
    const reset = document.querySelector('#text-size-reset'); if (reset) reset.textContent = 'Reset';
  }
}
function render() {
  const isProgress = location.hash === '#progress';
  if (isProgress) progressPage(); else languagePicker();
  document.querySelector('#app')?.classList.toggle('language-picker-active', !isProgress);
  const lang = isProgress ? progressStore.getLanguage() : 'en';
  setInterfaceLanguage(lang, isProgress);
  document.querySelectorAll('[data-nav]').forEach(link => link.classList.toggle('active', link.dataset.nav === (isProgress ? 'progress' : 'home')));
  window.applyBrandLanguage?.();
  window.scrollTo(0, 0);
}
window.addEventListener('hashchange', render);
render();

document.querySelector('#install-float-btn')?.addEventListener('click', () => window.startInstallFlow?.());
