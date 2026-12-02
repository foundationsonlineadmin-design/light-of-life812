// Set an explicit Apple Web Clip icon for the selected app language.
// iOS may fall back to a letter tile when a home-screen icon is not declared.
(() => {
  const manifestHref = document.querySelector('link[rel="manifest"]')?.getAttribute('href') || '';
  const manifestLanguage = manifestHref.match(/manifest-(en|hi|ne)\.webmanifest/)?.[1];
  const language = manifestLanguage || (['en', 'hi', 'ne'].includes(document.documentElement.lang)
    ? document.documentElement.lang
    : 'en');
  const iconUrl = `assets/${language === 'hi' ? 'hindi' : language === 'ne' ? 'nepali' : 'english'}-logo.png?home-icon-v1`;

  let touchIcon = document.querySelector('link[rel="apple-touch-icon"]');
  if (!touchIcon) {
    touchIcon = document.createElement('link');
    touchIcon.rel = 'apple-touch-icon';
    document.head.append(touchIcon);
  }
  touchIcon.href = iconUrl;

  const favicon = document.querySelector('link[rel="icon"]');
  if (favicon) favicon.href = iconUrl;
})();
