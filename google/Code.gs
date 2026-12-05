/**
 * Rozliczenie delegacji – aplikacja internetowa Google Apps Script.
 * Cała aplikacja jest w pliku Index.html; ten kod tylko ją wyświetla.
 * Nic nie trafia na serwer: dane i pliki zostają w przeglądarce użytkownika.
 */
function doGet() {
  return HtmlService.createHtmlOutputFromFile('Index')
    .setTitle('Rozliczenie delegacji')
    .addMetaTag('viewport', 'width=device-width, initial-scale=1')
    // pozwala osadzić aplikację na stronie Google Sites
    .setXFrameOptionsMode(HtmlService.XFrameOptionsMode.ALLOWALL);
}
