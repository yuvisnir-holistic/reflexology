#!/usr/bin/env python3
# מכין את הקבצים לעותק הפרטי של כתר בתוך Claude:  python3 make-keter-private.py <תיקיית יעד> [תיקיית מסמכי המקור]
# מסמכי המקור (mevasrei, course, organs, symbolism) לא נמצאים במאגר, כי הוא ציבורי. לוקחים אותם מתיקיית kb של הקליניקה.
# אחרי כל שינוי בכתר מריצים ומעלים את כל הקבצים לעותק הפרטי.
import os, re, shutil, sys
here = os.path.dirname(os.path.abspath(__file__)); out = sys.argv[1]; kb = sys.argv[2] if len(sys.argv) > 2 else None
os.makedirs(out, exist_ok=True)
t = open(os.path.join(here, 'keter.html'), encoding='utf-8').read()
t = re.sub(r'<link rel="(?:manifest|apple-touch-icon|icon)"[^>]*>\n?', '', t)
t = t.replace('</title>', '</title>\n<meta name="claude:search" content="אתר עיון ועבודה למטפל ברפלקסולוגיה: מפת גוף ומפת כף רגל, איברים, מצבים, ארבעת היסודות, ספירות, תרשימי טיפול, תרגילים, נשימה ושעון. במסך הבית אילן הספירות. אפשר לחפש בחומר ולשאול את קלוד שאלה פתוחה.">', 1)
open(os.path.join(out, 'index.html'), 'w', encoding='utf-8').write(t)
fs = ['keter-data.js', 'exercises.js', 'ask.js'] + re.findall(r'<script src="([\w-]+\.js)"', t)
fs += sorted(set(re.findall(r'img/[\w/-]+\.(?:jpg|png|webp|svg)', open(os.path.join(here, 'keter-data.js'), encoding='utf-8').read())))
# קבצים שנטענים מתוך הקוד עצמו, כמו הלוגו ו־ulfade.js
for f in ['keter.html'] + [x for x in fs if x.endswith('.js') and x not in ('keter-data.js', 'exercises.js')]:
    fs += [x for x in re.findall(r'[\w-]+\.(?:js|png|jpg|svg)\b', open(os.path.join(here, f), encoding='utf-8').read()) if os.path.exists(os.path.join(here, x)) and not x.startswith(('keter-icon', 'make-'))]
for f in dict.fromkeys(fs): os.makedirs(os.path.dirname(os.path.join(out, f)) or '.', exist_ok=True); shutil.copy(os.path.join(here, f), os.path.join(out, f))
if kb:
    os.makedirs(os.path.join(out, 'kb'), exist_ok=True)
    for f in ('mevasrei', 'course', 'organs', 'symbolism'): shutil.copy(os.path.join(kb, f + '.txt'), os.path.join(out, 'kb', f + '.txt'))
for d, _, x in os.walk(out):
    for f in sorted(x): print(os.path.relpath(os.path.join(d, f), out))
