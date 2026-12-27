SUPPORT = """
<main class="faq">
<h1><span class="hl">תמיכה</span> ושאלות נפוצות</h1>
<p class="lead">לא מצאתם תשובה? כתבו לנו, ואנחנו עונים לכל פנייה.</p>
<nav class="faq-cats" aria-label="נושאים">
<a href="#writing">כתיבה ועמודים</a><a href="#backup">גיבויים ואחסון</a>
<a href="#plans">מנויים ורכישות</a><a href="#convert">המרת כתב יד</a><a href="#contact">יצירת קשר</a>
</nav>

<h2 id="writing">כתיבה ועמודים</h2>
<details><summary>איך מוסיפים עמוד חדש?</summary><div class="ans">
<p>כשכותבים בעט על העמוד האחרון במחברת, נוסף אחריו אוטומטית עמוד ריק באותו עיצוב.</p>
<p>אפשר גם להוסיף עמוד בכל רגע: לוחצים על כפתור העמודים בסרגל העליון (ארבעה ריבועים קטנים) ואז על "הוסף עמוד".</p>
</div></details>
<details><summary>אני משתמשת בעט שאינו Apple Pencil, והכתיבה לא עובדת</summary><div class="ans">
<p>במסך ההגדרות של Notey יש אפשרות "תמיכה בעט תואם". הפעילו אותה, וחזרו למחברת.</p>
</div></details>
<details><summary>מחקתי מחברת או עמוד בטעות. אפשר לשחזר?</summary><div class="ans">
<p>כן. מחברות ועמודים שנמחקו עוברים למסך "נמחקו לאחרונה", ואפשר לשחזר אותם משם לזמן מוגבל.</p>
</div></details>
<details><summary>הטקסט שאני מקלידה לא יושב בדיוק על השורות</summary><div class="ans">
<p>תיבת טקסט עדיין לא נצמדת לשורות של הדף. בינתיים אפשר להתאים את גודל הגופן כדי שהטקסט ישב על הקווים. אנחנו עובדים על שיפור.</p>
</div></details>
<details><summary>ההקלטה לא עובדת</summary><div class="ans">
<p>צריך לאשר ל־Notey גישה למיקרופון: הגדרות האייפד ← Notey ← מיקרופון.</p>
</div></details>

<h2 id="backup">גיבויים ואחסון</h2>
<details><summary>האם המחברות שלי מגובות?</summary><div class="ans">
<p>כן. Notey מגבה את המחברות אוטומטית, במכשיר וב־iCloud שלכם, ושומרת שני גיבויים: העדכני ביותר, וגיבוי מלפני כשבוע.</p>
<p>כדי לשחזר: הגדרות ← גיבויים ← הגיבויים שלי.</p>
</div></details>
<details><summary>האם המחברות מסתנכרנות בין האייפד למכשירים אחרים?</summary><div class="ans">
<p>כרגע לא. iCloud משמש לגיבוי המחברות ולא לסנכרון בין מכשירים. סנכרון נמצא אצלנו בתכנון.</p>
</div></details>
<details><summary>Notey תופסת הרבה מקום באייפד</summary><div class="ans">
<p>עדכנו לגרסה האחרונה מה־App Store. בגרסאות החדשות גיבויים ישנים נמחקים אוטומטית, והמקום מתפנה תוך זמן קצר אחרי פתיחת האפליקציה. המחברות עצמן לא נמחקות.</p>
</div></details>

<h2 id="plans">מנויים ורכישות</h2>
<details><summary>איך מבטלים מנוי?</summary><div class="ans">
<p>המנויים מנוהלים על ידי Apple: הגדרות האייפד ← השם שלכם ← מינויים ← Notey. יש לבטל לפחות 24 שעות לפני מועד החידוש.</p>
</div></details>
<details><summary>החלפתי מכשיר, ואני לא רואה את המנוי או את הפלאנר שקניתי</summary><div class="ans">
<p>ודאו שאתם מחוברים לאותו Apple ID שבו בוצעה הרכישה, והשתמשו באפשרות שחזור הרכישות במסך התוכניות או בחנות.</p>
</div></details>
<details><summary>איך מבקשים החזר כספי?</summary><div class="ans">
<p>החזרים מטופלים על ידי Apple בכתובת <a href="https://reportaproblem.apple.com">reportaproblem.apple.com</a>.</p>
</div></details>

<h2 id="convert">המרת כתב יד</h2>
<details><summary>איך ממירים כתב יד לטקסט?</summary><div class="ans">
<p>בוחרים את כלי ההמרה, מסמנים את הכתב, והטקסט המוקלד מופיע באותו מקום. ההמרה הבסיסית מתבצעת במכשיר. ההמרה המתקדמת נשלחת לעיבוד בשרת, ומספר ההמרות המתקדמות תלוי בתוכנית.</p>
</div></details>
<details><summary>ההמרה לא זיהתה את מה שכתבתי</summary><div class="ans">
<p>נסו לסמן שוב, עם קצת מרווח סביב הכתב, ולכתוב שורה אחת בכל פעם. כתב מחובר מאוד או צפוף קשה יותר לזיהוי.</p>
</div></details>

<section class="contact" id="contact">
<h2>יצירת קשר</h2>
<p>כתבו לנו במייל, או בהודעה ישירה באינסטגרם:</p>
<p><span class="mail" id="mail">{EMAIL}</span><button class="copy" id="copy" type="button">העתקה</button></p>
<p>אינסטגרם: <a href="{IG}">@notey.il</a></p>
<p>כדי שנוכל לעזור מהר, צרפו: דגם האייפד, גרסת iPadOS, גרסת Notey (מופיעה בהגדרות), ותיאור קצר עם צילום מסך או הקלטת מסך.</p>
</section>
</main>
<script>
{{const b=document.getElementById('copy');b.addEventListener('click',async()=>{{try{{await navigator.clipboard.writeText(document.getElementById('mail').textContent);b.textContent='הועתק'}}catch(e){{b.textContent='סמנו והעתיקו'}}}})}}
</script>
"""
