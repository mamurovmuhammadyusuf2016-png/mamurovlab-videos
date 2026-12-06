window.PSEG38 = ['wave','shrug','present','think','present','thumbs','shrug','point','point','present','thumbs','present','thumbs','present','thumbs','shrug','present','shrug','thumbs','think','thumbs','present','thumbs','thumbs','shrug','thumbs','laptop','point','wave'];
window.EV38 = (SS, SUB) => [[SS[0],'hook'],[SS[2],'cloud'],[SS[4],'local'],[SS[6],'sizes'],[SS[9],'stairs',0],[SS[11],'stairs',1],[SS[13],'stairs',2],[SS[15],'stairs',3],[SS[17],'cloudlock'],[SS[19],'why'],[SS[24],'compare'],[SS[26],'app'],[SS[27],'hook2']];
window.FL38 = (SS) => [SS[2], SS[4], SS[6], SS[9], SS[17], SS[19], SS[24], SS[26]];
const _T = 132.3, LOOP = _T - 1.25;
const b = (x, s = '') => `<b>${x}</b>${s ? `<small>${s}</small>` : ''}`, L = a => a.map(([n, s]) => `<b>${n} <i>${s}</i></b>`).join('');
window.CH38 = (SS, SUB) => [
  [SS[0], SS[2], 0, 452, 'big', `<span style="color:#e3242f">0 SO'M</span>`], [SS[0] + .6, SS[2], 70, 640, 'red', b('<s>$20/oy</s>', 'obuna kerak emas')], [SS[0] + 1.2, SS[2], 740, 640, 'green', b('INTERNETSIZ', "Wi-Fi o'chiq")],
  [SS[2] + .3, SS[4], 60, 480, '', b('SIZNING SAVOLINGIZ', 'uzoq serverga ketadi')], [SS[3] + .9, SS[4], 640, 480, 'red', b('BEGONA SERVER', 'hujjat · rasm · savol')],
  [SS[4] + .4, SS[6], 60, 480, 'green', b('LOKAL MODEL', 'kompyuteringizda ishlaydi')], [SS[5] + .2, SS[6], 290, 960, 'dark', b('HECH NARSA CHIQMAYDI')],
  [SS[7] + .3, SS[9], 60, 480, '', b('"B" = HAJM', 'milliard parametr')], [SS[7] + .4, SS[9], 150, 935, 'dark', b('4B')], [SS[7] + .75, SS[9], 400, 935, 'dark', b('8B')], [SS[7] + 1.1, SS[9], 690, 935, 'red', b('70B')],
  [SUB.kuchli + .8, SS[9], 640, 480, 'red', b('ESKI NOUTBUK', "70B ni ko'tarmaydi ✗")],
  [SS[9] + .3, SS[11], 60, 480, 'dark', b('1. ESKI NOUTBUK', "8 GB · videokarta yo'q")], [SS[9] + 2.2, SS[11], 640, 480, 'list', L([['Gemma 3', '4B'], ['Qwen 3', '4B'], ['Llama 3.2', '3B']])], [SS[10], SS[11], 330, 960, 'green', b("✓ TARJIMA · XAT · SAVOLLAR")],
  [SS[11] + .3, SS[13], 60, 480, 'dark', b('2. YANGI NOUTBUK', '16 GB xotira')], [SS[11] + 2.6, SS[13], 600, 480, 'list', L([['Llama 3.1', '8B'], ['Qwen 3', '8B'], ['DeepSeek R1', '8B']])], [SS[12], SS[13], 360, 960, 'green', b('✓ KUNDALIK YORDAMCHI')],
  [SS[13] + .3, SS[15], 60, 480, 'dark', b("3. O'YIN KOMPYUTERI", 'videokarta 16–24 GB')], [SS[13] + 2.4, SS[15], 600, 480, 'list', L([['Gemma 3', '27B'], ['Qwen 3', '32B'], ['Mistral Small', '24B']])], [SS[14], SS[15], 320, 960, 'green', b("✓ BEPUL ChatGPT'GA YAQIN")],
  [SS[15] + .3, SS[17], 60, 480, 'dark', b('4. SERVER', 'bir nechta videokarta')], [SS[15] + .9, SS[17], 600, 480, 'list', L([['Llama 3.3', '70B'], ['DeepSeek R1', '671B']])], [SS[16], SS[17], 300, 960, 'red', b("TO'LIQ DEEPSEEK — FAQAT SERVER")],
  [SS[17] + .5, SS[18], 300, 960, 'red', b("YUKLAB BO'LMAYDI", 'faqat bulutda ishlaydi')], [SS[18] + .3, SS[19], 270, 960, 'green', b('OCHIQ MODELLAR · BEPUL')],
  [SS[19] + .1, SS[20], 0, 600, 'big', `<span style="font-size:100px">NEGA O'TISH<br>KERAK?</span>`], [SS[24] + .5, SS[26], 110, 560, '', b('BULUT', 'eng kuchli')], [SS[24] + .8, SS[26], 660, 620, 'green', b('LOKAL', 'biroz zaifroq')], [SS[25] + .2, SS[26], 220, 960, 'dark', b('✓ KUNDALIK ISHLARGA YETADI')],
  [SS[27] + .2, LOOP, 0, 0, 'btns', ''], [SS[27] + .6, 130.2, 290, 960, 'dark', b('FAQAT RAQAM YOZING')], [130.2, LOOP, 250, 960, 'red', b("DO'STINGIZGA YUBORING")],
  [LOOP, _T + 1, 0, 452, 'big', `<span style="color:#e3242f">0 SO'M</span>`], [LOOP, _T + 1, 70, 640, 'red', b('<s>$20/oy</s>', 'obuna kerak emas')], [LOOP, _T + 1, 740, 640, 'green', b('INTERNETSIZ', "Wi-Fi o'chiq")]];
const sv = p => `<svg viewBox="0 0 96 96">${p}</svg>`;
window.WHY38 = [
  [sv('<circle cx="48" cy="48" r="40" fill="#f5b400"/><circle cx="48" cy="48" r="30" fill="#ffd34d"/><text x="48" y="62" font-size="40" font-weight="900" text-anchor="middle" fill="#9a6b00" font-family="Inter Display">$</text>'), '$240', 'YILIGA TEJASH'],
  [sv('<path d="M10 38a54 54 0 0 1 76 0M22 52a36 36 0 0 1 52 0M34 66a18 18 0 0 1 28 0" stroke="#2f7cf6" stroke-width="8" fill="none" stroke-linecap="round"/><circle cx="48" cy="78" r="6" fill="#2f7cf6"/><path d="M14 14l68 68" stroke="#e3242f" stroke-width="9" stroke-linecap="round"/>'), 'INTERNETSIZ', "O'CHSA HAM ISHLAYDI"],
  [sv('<path d="M30 48c0-12 16-12 18 0s18 12 18 0-16-12-18 0-18 12-18 0" stroke="#7c3aed" stroke-width="9" fill="none" stroke-linecap="round" transform="translate(-6 0) scale(1.12)"/>'), "LIMIT YO'Q", 'CHEKSIZ SAVOL'],
  [sv('<rect x="20" y="42" width="56" height="44" rx="10" fill="#111"/><path d="M32 42V30a16 16 0 0 1 32 0v12" stroke="#111" stroke-width="9" fill="none"/><circle cx="48" cy="62" r="7" fill="#18b04f"/>'), 'SIRLAR SIZDA', "HECH KIM KO'RMAYDI"]];
window.ROWS38 = [['Gemma 3 4B', '3.3 GB', 'MOS ✓', '#18b04f'], ['Llama 3.1 8B', '4.9 GB', 'MOS ✓', '#18b04f'], ['Gemma 3 27B', '17 GB', 'KATTA ✗', '#e3242f'], ['Llama 3.3 70B', '43 GB', 'KATTA ✗', '#e3242f']];
