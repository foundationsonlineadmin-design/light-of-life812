window.applyBrandLanguage = () => {
  const hindi=document.documentElement.lang==='hi',nepali=document.documentElement.lang==='ne';
  const brand=hindi?'जीवन की ज्योति':nepali?'जीवनको ज्योति':'LIGHT OF LIFE';
  const header=document.querySelector('.topbar .brand');
  const footer=document.querySelector('.site-footer b');
  const selectedLanguage=new URLSearchParams(location.search).get('lang');
  if((selectedLanguage==='hi'||selectedLanguage==='ne'||selectedLanguage==='en')&&window.progressStore)window.progressStore.setLanguage(selectedLanguage);
  document.querySelector('.tracking-shortcut')?.setAttribute('aria-label',hindi?'समूह की प्रगति':nepali?'समूहको प्रगति':'Group progress');
  if(header){header.setAttribute('aria-label',hindi?'मुखपृष्ठ':nepali?'गृहपृष्ठ':'Home');if(selectedLanguage==='hi'||selectedLanguage==='ne'||selectedLanguage==='en')header.href=`home.html?lang=${selectedLanguage}`;header.classList.toggle('hindi',hindi);header.classList.toggle('nepali',nepali)}
  if(footer){footer.textContent=brand;footer.classList.toggle('hindi',hindi);footer.classList.toggle('nepali',nepali)}
};
window.applyBrandLanguage();
