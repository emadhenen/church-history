S = []
def sec(id, group, title, sub, slides, ar, en):
    S.append(dict(id=id, group=group, title=title, sub=sub, slides=slides, html=dict(ar=ar, en=en)))

G_START = dict(ar="البداية", en="Beginnings")
G_EARLY = dict(ar="الكنيسة الأولى", en="The Early Church")

# ---------------------------------------------------------------- origins
sec("origins", G_START, dict(ar="نشأة الكنيسة", en="How the Church Began"),
    dict(ar="من يوم الخمسين إلى الكراسي الرسولية", en="From Pentecost to the apostolic sees"),
    ["early-01","early-03","early-04","early-05","early-06","early-07","early-08","early-09","early-10","early-11","early-12","early-13","whyorth-03","whyorth-04","whyorth-05","whyorth-06"],
"""
<h1>يوم الخمسين: ميلاد الكنيسة</h1>
<p>بدأت الكنيسة رسميًا يوم <strong>عيد العنصرة (الخمسين) سنة ٢٩/٣٠م</strong> عندما حلّ الروح القدس على التلاميذ في العلية بأورشليم، ووعظ القديس بطرس فآمن في ذلك اليوم نحو ثلاثة آلاف نفس (أع ٢). من أورشليم خرج الرسل يكرزون «في أورشليم وفي كل اليهودية والسامرة وإلى أقصى الأرض» (أع ١: ٨).</p>
<blockquote>«أَنَا هُوَ الطَّرِيقُ وَالْحَقُّ وَالْحَيَاةُ. لَيْسَ أَحَدٌ يَأْتِي إِلَى الآبِ إِلاَّ بِي» (يو ١٤: ٦). وكان المسيحيون الأوائل يُسمَّون «أهل الطريق» (أع ١٩: ٢٣).</blockquote>
{{F:early-03}}
<h2>العالم الذي وُلدت فيه الكنيسة</h2>
<ul>
<li><strong>الإمبراطورية الرومانية</strong>: طرق ممهدة، سلام روماني، ولغة يونانية مشتركة ساعدت على سرعة الانتشار.</li>
<li><strong>الشتات اليهودي</strong>: مجامع يهودية في كل مدن الإمبراطورية كانت أول محطات الكرازة.</li>
<li><strong>الترجمة السبعينية</strong> للعهد القديم باليونانية جعلت النبوات في متناول الأمم.</li>
</ul>
<h1>أين كرز الآباء الرسل؟</h1>
<p>توزّع الرسل على العالم المعروف وقتها، وأسسوا كنائس ما زالت تحمل أسماءهم حتى اليوم:</p>
<div class="scroll"><table>
<thead><tr><th>الرسول</th><th>مناطق الكرازة</th><th>النياحة/الاستشهاد (تقريبًا)</th></tr></thead>
<tbody>
<tr><td>بطرس</td><td>اليهودية، أنطاكية، آسيا الصغرى (بنطس وغلاطية وكبادوكية وبيثينية)، روما</td><td>٦٧م في روما</td></tr>
<tr><td>أندراوس</td><td>آسيا الصغرى، اليونان (أخائية)، بلاد السكيثيين (جنوب روسيا)</td><td>٦٠م</td></tr>
<tr><td>يعقوب بن زبدي</td><td>اليهودية</td><td>٤٤م في أورشليم (أع ١٢)</td></tr>
<tr><td>يوحنا</td><td>أورشليم، آسيا الصغرى (أفسس)، منفاه في بطمس</td><td>~١٠٠م</td></tr>
<tr><td>فيلبس</td><td>آسيا الصغرى (فريجية)</td><td>~٨٠م</td></tr>
<tr><td>برثولماوس</td><td>أرمينيا، الهند، بلاد العرب</td><td>~٧٠م</td></tr>
<tr><td>توما</td><td>فارس (العراق)، الهند</td><td>~٧٢م في الهند</td></tr>
<tr><td>متى</td><td>اليهودية، فارس، الحبشة</td><td>~٦٥م</td></tr>
<tr><td>يعقوب بن حلفى</td><td>أسقف أورشليم</td><td>٦٢م</td></tr>
<tr><td>تداوس (يهوذا)</td><td>سوريا، العراق، أرمينيا</td><td>~٦٥م</td></tr>
<tr><td>سمعان القانوي</td><td>مصر وشمال أفريقيا، فارس</td><td>~٦٥م</td></tr>
<tr><td>متياس</td><td>اليهودية، ثم إثيوبيا (حسب التقليد)</td><td>~٨٠م</td></tr>
<tr><td>بولس</td><td>سوريا، آسيا الصغرى، اليونان، روما (٣ رحلات تبشيرية + رحلة روما)</td><td>٦٧م في روما</td></tr>
<tr><td>مرقس</td><td>مصر وليبيا والخمس مدن الغربية — مؤسس كنيسة الإسكندرية</td><td>٦٨م في الإسكندرية</td></tr>
</tbody></table></div>
<p class="note">التواريخ تقريبية بحسب التقليد الكنسي كما وردت في خرائط المحاضرة.</p>
{{F:early-13}}
<h1>تأسيس الكنائس الرسولية الكبرى</h1>
<p>كل الكنائس القديمة (التقليدية) كنائس رسولية، أي أن لها خط تسليم متصل بأحد الرسل:</p>
<ul>
<li><strong>كنيسة أورشليم</strong>: الآباء الرسل جميعًا، وأول أسقف لها يعقوب الرسول.</li>
<li><strong>كنيسة أنطاكية</strong>: بطرس وبولس، وفيها «دُعي التلاميذ مسيحيين أولًا» (أع ١١: ٢٦).</li>
<li><strong>كنيسة الإسكندرية</strong>: القديس مارمرقس الرسول (حوالي ٤٩–٦٨م).</li>
<li><strong>كنيسة روما</strong>: بطرس وبولس الرسولان.</li>
<li><strong>كنائس آسيا الصغرى (ومنها القسطنطينية لاحقًا)</strong>: يوحنا الرسول وأندراوس.</li>
<li><strong>كنيسة أرمينيا</strong>: برثولماوس وتداوس — وأصبحت أرمينيا أول دولة مسيحية سنة ٣٠١م.</li>
<li><strong>كنيسة الهند</strong>: توما الرسول (٥٢م).</li>
<li><strong>كنيسة روسيا</strong>: ترجع تقليديًا إلى أندراوس، ثم معمودية الأمير فلاديمير سنة ٩٨٨م.</li>
</ul>
{{F:whyorth-05}}
<h2>معنى كلمة «أرثوذكسية»</h2>
<p>تعني «الرأي المستقيم» أو «التمجيد المستقيم» (كما في اللغات السلافية). بدأ استخدامها مع ظهور الهرطقات لوصف الإيمان المستقيم، ثم بعد مجمع خلقيدونية (٤٥١م) صارت تصف جماعة من الكنائس، أما تعبير «الأرثوذكس المشرقيين» فبدأ استخدامه في القرن العشرين. وكلمة «كاثوليكية» أي «الجامعة» استُخدمت منذ القرن الثاني لوصف الكنيسة كلها، قبل أن تصير اسمًا لكنيسة روما بعد انشقاق ١٠٥٤م.</p>
{{F:whyorth-07}}
<h1>كتّاب العهد الجديد</h1>
<p>حُفظ التعليم أولًا شفاهةً، ثم ظهرت الحاجة لتدوينه وشهود العيان ما زالوا أحياء:</p>
<div class="scroll"><table>
<thead><tr><th>الكاتب</th><th>التاريخ التقريبي</th><th>ملاحظات</th></tr></thead>
<tbody>
<tr><td>متى</td><td>~٧٠م</td><td>كُتب لليهود، مليء بنبوات العهد القديم</td></tr>
<tr><td>مرقس</td><td>~٥٥م</td><td>كُتب للرومان، كلمة «للوقت» تكررت ٣١ مرة</td></tr>
<tr><td>لوقا</td><td>~٦٢م والأعمال ~٦٣م</td><td>يركز على يسوع «ابن الإنسان»، يهتم بالتفاصيل؛ الأعمال تغطي ٣٠ عامًا</td></tr>
<tr><td>بولس</td><td>٤٩–٦٧م</td><td>١٤ رسالة، كلمة «الكنيسة» ذُكرت ٦٣ مرة؛ اعتُمدت العبرانيين في القرن الرابع</td></tr>
<tr><td>يوحنا</td><td>~٩٦م</td><td>يذكر أحداثًا لم تُذكر من قبل، وكُتب للرد على الغنوسية</td></tr>
</tbody></table></div>
{{F:early-15}}
""",
"""
<h1>Pentecost: the birth of the Church</h1>
<p>The Church formally began on <strong>the Day of Pentecost, AD 29/30</strong>, when the Holy Spirit descended on the disciples in the Upper Room in Jerusalem. St Peter preached and about three thousand souls believed that day (Acts 2). From Jerusalem the apostles went out to preach “in Jerusalem, and in all Judea and Samaria, and to the end of the earth” (Acts 1:8).</p>
<blockquote>“I am the way, the truth, and the life. No one comes to the Father except through Me” (John 14:6). The first Christians were called “people of the Way” (Acts 19:23).</blockquote>
{{F:early-03}}
<h2>The world the Church was born into</h2>
<ul>
<li><strong>The Roman Empire</strong>: paved roads, the Pax Romana and a common Greek language helped the Gospel spread fast.</li>
<li><strong>The Jewish diaspora</strong>: synagogues in every city of the Empire were the first stops of the preachers.</li>
<li><strong>The Septuagint</strong> (Greek Old Testament) put the prophecies in the hands of the Gentiles.</li>
</ul>
<h1>Where did the apostles preach?</h1>
<p>The apostles spread over the known world and founded churches that still bear their names today:</p>
<div class="scroll"><table>
<thead><tr><th>Apostle</th><th>Mission field</th><th>Repose / martyrdom (approx.)</th></tr></thead>
<tbody>
<tr><td>Peter</td><td>Judea, Antioch, Asia Minor (Pontus, Galatia, Cappadocia, Bithynia), Rome</td><td>AD 67 in Rome</td></tr>
<tr><td>Andrew</td><td>Asia Minor, Greece (Achaia), Scythia (southern Russia)</td><td>AD 60</td></tr>
<tr><td>James son of Zebedee</td><td>Judea</td><td>AD 44 in Jerusalem (Acts 12)</td></tr>
<tr><td>John</td><td>Jerusalem, Asia Minor (Ephesus), exile on Patmos</td><td>c. AD 100</td></tr>
<tr><td>Philip</td><td>Asia Minor (Phrygia)</td><td>c. AD 80</td></tr>
<tr><td>Bartholomew</td><td>Armenia, India, Arabia</td><td>c. AD 70</td></tr>
<tr><td>Thomas</td><td>Persia (Iraq), India</td><td>c. AD 72 in India</td></tr>
<tr><td>Matthew</td><td>Judea, Persia, Ethiopia</td><td>c. AD 65</td></tr>
<tr><td>James son of Alphaeus</td><td>Bishop of Jerusalem</td><td>AD 62</td></tr>
<tr><td>Thaddeus (Jude)</td><td>Syria, Iraq, Armenia</td><td>c. AD 65</td></tr>
<tr><td>Simon the Zealot</td><td>Egypt and North Africa, Persia</td><td>c. AD 65</td></tr>
<tr><td>Matthias</td><td>Judea, then Ethiopia (by tradition)</td><td>c. AD 80</td></tr>
<tr><td>Paul</td><td>Syria, Asia Minor, Greece, Rome (3 missionary journeys + voyage to Rome)</td><td>AD 67 in Rome</td></tr>
<tr><td>Mark</td><td>Egypt, Libya and the Pentapolis — founder of the Church of Alexandria</td><td>AD 68 in Alexandria</td></tr>
</tbody></table></div>
<p class="note">Dates are approximate, following church tradition as shown on the lecture maps.</p>
{{F:early-13}}
<h1>The founding of the great apostolic churches</h1>
<p>All the ancient (traditional) churches are apostolic: each has an unbroken line of handing-down going back to an apostle.</p>
<ul>
<li><strong>Jerusalem</strong>: all the apostles; its first bishop was James.</li>
<li><strong>Antioch</strong>: Peter and Paul — “the disciples were first called Christians in Antioch” (Acts 11:26).</li>
<li><strong>Alexandria</strong>: St Mark the Apostle (c. AD 49–68).</li>
<li><strong>Rome</strong>: the Apostles Peter and Paul.</li>
<li><strong>Asia Minor (later Constantinople)</strong>: St John and St Andrew.</li>
<li><strong>Armenia</strong>: Bartholomew and Thaddeus — Armenia became the first Christian nation in AD 301.</li>
<li><strong>India</strong>: St Thomas (AD 52).</li>
<li><strong>Russia</strong>: traditionally St Andrew, then the baptism of Prince Vladimir in AD 988.</li>
</ul>
{{F:whyorth-05}}
<h2>What does “Orthodox” mean?</h2>
<p>It means “right opinion” or “right glory” (as in the Slavic languages). It was first used, as heresies appeared, to describe the right faith. After the Council of Chalcedon (451) it came to describe a group of churches, and the term “Oriental Orthodox” only came into use in the 20th century. “Catholic” (universal) was used from the 2nd century for the whole Church, before it became the name of the Church of Rome after the schism of 1054.</p>
{{F:whyorth-07}}
<h1>The writers of the New Testament</h1>
<p>The teaching was first kept orally; the need to write it down appeared while eyewitnesses were still alive:</p>
<div class="scroll"><table>
<thead><tr><th>Writer</th><th>Approx. date</th><th>Notes</th></tr></thead>
<tbody>
<tr><td>Matthew</td><td>c. AD 70</td><td>Written for Jews, full of Old Testament prophecies</td></tr>
<tr><td>Mark</td><td>c. AD 55</td><td>Written for Romans; the word “immediately” occurs 31 times</td></tr>
<tr><td>Luke</td><td>c. AD 62, Acts c. 63</td><td>Focuses on Jesus as “Son of Man”, rich in detail; Acts covers 30 years</td></tr>
<tr><td>Paul</td><td>AD 49–67</td><td>14 epistles; “church” appears 63 times; Hebrews accepted in the 4th century</td></tr>
<tr><td>John</td><td>c. AD 96</td><td>Records events not told before; written to answer Gnosticism</td></tr>
</tbody></table></div>
{{F:early-15}}
""")

# ---------------------------------------------------------------- early centuries
sec("early", G_EARLY, dict(ar="القرون الثلاثة الأولى", en="The First Three Centuries"),
    dict(ar="الأحداث والهرطقات والقديسون ٣٠–٣٠٠م", en="Events, heresies and saints, AD 30–300"),
    ["early-02","early-14","early-16","early-17","early-18","early-19","early-20","early-21","early-22","early-23","early-24","early-25"],
"""
<h1>القرن الأول الميلادي</h1>
<h2>أهم الأحداث</h2>
<div class="scroll"><table><thead><tr><th>السنة</th><th>الحدث</th></tr></thead><tbody>
<tr><td>٢٩/٣٠م</td><td>يوم الخمسين وحلول الروح القدس</td></tr>
<tr><td>٣٦/٣٧م</td><td>استشهاد القديس إسطفانوس أول الشهداء</td></tr>
<tr><td>٤٣/٤٤م</td><td>استشهاد القديس يعقوب بن زبدي</td></tr>
<tr><td>٤٩م</td><td>مجمع أورشليم — والقديس مارمرقس في الإسكندرية</td></tr>
<tr><td>٦٢م</td><td>استشهاد القديس يعقوب أسقف أورشليم</td></tr>
<tr><td>٦٤م</td><td>الاضطهاد الأول في عهد نيرون</td></tr>
<tr><td>٦٦م</td><td>الثورة اليهودية الأولى</td></tr>
<tr><td>٦٧م</td><td>استشهاد بطرس وبولس الرسولين</td></tr>
<tr><td>٧٠م</td><td>تدمير أورشليم والهيكل على يد تيطس</td></tr>
<tr><td>٨١م</td><td>الاضطهاد الثاني في عهد دوميتيان</td></tr>
<tr><td>١٠٠م</td><td>نياحة القديس يوحنا الرسول — نهاية العصر الرسولي</td></tr>
</tbody></table></div>
{{F:early-14}}
<h2>هرطقات القرن الأول</h2>
<ul>
<li><strong>التهوّد (ختان الأمم)</strong>: «إن لم تختتنوا حسب عادة موسى لا يمكنكم أن تخلصوا» (أع ١٥: ١). حسمها <strong>مجمع أورشليم ٤٩م</strong> — أول مجمع في تاريخ الكنيسة.</li>
<li><strong>الغنوسية</strong> (استمرت في القرن الثاني): الله يسكن عالم النور الروحي والمادة شر، لذلك أنكروا التجسد وقالوا إن ناسوت المسيح خيال. الخلاص عندهم بالانتقال إلى العالم الروحي عن طريق «المعرفة» (غنوسيس). انتشرت في اليهودية واليونان ومصر. يُعتقد أن سيمون الساحر (أع ٨: ٩–٢٤) أولهم، وتلميذه منياندر السامري.</li>
</ul>
{{F:early-16}}
<h1>القرن الثاني الميلادي</h1>
<div class="scroll"><table><thead><tr><th>السنة</th><th>الحدث</th></tr></thead><tbody>
<tr><td>١٠٨م</td><td>الاضطهاد الثالث في عهد تراجان</td></tr>
<tr><td>١٣٠–١٣٥م</td><td>ثورة باركوخبا في أورشليم</td></tr>
<tr><td>١٣٨–١٥٠م</td><td>محاولات مبكرة للرهبنة (فرونتونيوس المصري)</td></tr>
<tr><td>١٥٥م</td><td>استشهاد القديس بوليكاربوس أسقف سميرنا</td></tr>
<tr><td>١٦٢م</td><td>الاضطهاد الرابع في عهد ماركوس أوريليوس</td></tr>
<tr><td>١٧٥/١٧٧م</td><td>القديس إيريناؤس أسقفًا لليون</td></tr>
<tr><td>~١٧٠م</td><td>القانون الموراتوري: أقدم قائمة معروفة لأسفار العهد الجديد</td></tr>
<tr><td>١٨٩م</td><td>البابا ديمتريوس الكرام أسقفًا للإسكندرية</td></tr>
<tr><td>١٨٩–١٩٠م</td><td>مناقشة موعد عيد الفصح (حساب الأبقطي)</td></tr>
<tr><td>١٩٠م</td><td>إحياء مدرسة الإسكندرية اللاهوتية (بنتينوس)</td></tr>
<tr><td>١٩٢–٢٠٢م</td><td>الاضطهاد الخامس في عهد سبتيموس ساويرس</td></tr>
</tbody></table></div>
{{F:early-18}}
<h2>ICHTHUS: علامة السمكة</h2>
<p>كلمة «سمكة» باليونانية (ΙΧΘΥΣ) هي الحروف الأولى من «يسوع المسيح ابن الله المخلّص»، وكانت علامة سرية يتعارف بها المسيحيون وقت الاضطهاد.</p>
{{F:early-19}}
<h2>هرطقات القرن الثاني</h2>
<ul>
<li><strong>المارسيونية</strong>: مارسيون ابن أسقف، انتقل لروما ~١٣٥م. رأى تناقضًا بين إله العهد القديم وإله يسوع، فرفض العهد القديم كله، ولم يقبل إلا إنجيل لوقا و١٠ رسائل لبولس.</li>
<li><strong>الدوسيتية</strong> (من «يظهر»): المسيح لم يأخذ جسدًا حقيقيًا بل «ظهر» كأن له جسد؛ وبعضهم قال إن سمعان القيرواني صُلب بدلًا منه. حاربها القديس إغناطيوس الأنطاكي والعلامة ترتليان.</li>
<li><strong>المونتانية</strong>: ادّعى مونتانوس ومعه امرأتان (ماكسيميلا وبريسكيلا) أنهم يتكلمون بنبوات من الباراكليت، وبشّروا بقرب نهاية العالم وملك المسيح ١٠٠٠ سنة على الأرض.</li>
</ul>
{{F:early-20}}
<h2>من قديسي القرن الثاني</h2>
<ul>
<li><strong>القديس بوليكاربوس</strong> (استشهد ١٥٥م): تلميذ يوحنا الرسول وأسقف سميرنا، حارب مارسيون، ويُعتقد أنه «ملاك كنيسة سميرنا» (رؤ ٢: ٨)، ورسالته إلى فيلبي من أهم مصادر التقليد.</li>
<li><strong>البابا ديمتريوس الكرام</strong> (تنيح ٢٣٢م): البطريرك الـ١٢، فلاح بسيط من آخر الأساقفة المتزوجين، أحيا مدرسة الإسكندرية، وله الفضل في حساب عيد القيامة (الأبقطي).</li>
</ul>
{{F:early-21}}
<h1>القرن الثالث الميلادي</h1>
<div class="scroll"><table><thead><tr><th>السنة</th><th>الحدث</th></tr></thead><tbody>
<tr><td>٢٣٥م</td><td>الاضطهاد السادس في عهد مكسيميانوس</td></tr>
<tr><td>٢٤٩م</td><td>الاضطهاد السابع في عهد داكيوس</td></tr>
<tr><td>٢٤٩–٢٥٩م</td><td>الأنبا بولا أول السواح يدخل الصحراء</td></tr>
<tr><td>٢٥٧م</td><td>الاضطهاد الثامن في عهد فاليريان</td></tr>
<tr><td>٢٦٩م</td><td>مجمع أنطاكية المكاني (ضد بولس الساموساطي)</td></tr>
<tr><td>٢٧١م</td><td>الأنبا أنطونيوس أب الرهبان يدخل الصحراء</td></tr>
<tr><td>٢٧٤م</td><td>الاضطهاد التاسع في عهد أوريليان</td></tr>
<tr><td>٢٨٤م</td><td>دقلديانوس إمبراطورًا (بداية تقويم الشهداء القبطي)</td></tr>
<tr><td>٢٨٥م</td><td>تقسيم الإمبراطورية إلى شرقية وغربية</td></tr>
</tbody></table></div>
{{F:early-23}}
<h2>هرطقات القرن الثالث</h2>
<ul>
<li><strong>سابليوس (~٢٢٠م)</strong>: كاهن ليبي رفض الأقانيم الثلاثة؛ الآب والابن والروح عنده مجرد «مظاهر» لإله واحد (مثل الماء: ثلج وسائل وبخار). حاربه البابا ديونيسيوس وهيبوليتوس.</li>
<li><strong>المانية (~٢٤٠م)</strong>: دين جديد أسسه ماني الفارسي مزيج من الغنوسية والمسيحية والمجوسية؛ مملكتا النور والظلام، وتناسخ الأرواح، وقائمة أنبياء تضم زرادشت وبوذا ويسوع وماني.</li>
<li><strong>النوفاتيون (~٢٥٠م)</strong>: رفضوا قبول من أنكروا الإيمان وقت الاضطهاد حتى بعد توبتهم. عُزل نوفاتيوس بمجمع في قرطاجنة، وتطورت أفكاره إلى «الدوناتيين» في القرن الرابع.</li>
<li><strong>بولس الساموساطي (~٢٦٠م)</strong>: أسقف أنطاكية بدعم زنوبيا ملكة تدمر، قال إن يسوع إنسان عادي «تبنّاه» الله في المعمودية، وأنكر لاهوت الروح القدس. حُرم في مجمع أنطاكية.</li>
</ul>
{{F:early-24}}
<h2>من شخصيات القرن الثالث</h2>
<ul>
<li><strong>العلامة أوريجانوس</strong> (تنيح ٢٥٥م): تلميذ القديس أكليمنضس السكندري، ترأس مدرسة الإسكندرية في سن ١٨، من كتبه «الهكسابلا» و«المبادئ»، وكتب مئات الكتب، لكنه شخصية مثيرة للجدل.</li>
<li><strong>القديس كبريانوس</strong> (استشهد ٢٥٨م): تلميذ ترتليان وأسقف قرطاجنة، رأس مجمعها الذي ناقش إعادة معمودية الهراطقة، وحارب بدعة نوفاتيوس.</li>
</ul>
{{F:early-25}}
""",
"""
<h1>The First Century</h1>
<h2>Main events</h2>
<div class="scroll"><table><thead><tr><th>Year</th><th>Event</th></tr></thead><tbody>
<tr><td>AD 29/30</td><td>Pentecost — descent of the Holy Spirit</td></tr>
<tr><td>AD 36/37</td><td>Martyrdom of St Stephen, the first martyr</td></tr>
<tr><td>AD 43/44</td><td>Martyrdom of St James son of Zebedee</td></tr>
<tr><td>AD 49</td><td>Council of Jerusalem — St Mark in Alexandria</td></tr>
<tr><td>AD 62</td><td>Martyrdom of St James, Bishop of Jerusalem</td></tr>
<tr><td>AD 64</td><td>First persecution under Nero</td></tr>
<tr><td>AD 66</td><td>First Jewish revolt</td></tr>
<tr><td>AD 67</td><td>Martyrdom of the Apostles Peter and Paul</td></tr>
<tr><td>AD 70</td><td>Destruction of Jerusalem and the Temple by Titus</td></tr>
<tr><td>AD 81</td><td>Second persecution under Domitian</td></tr>
<tr><td>AD 100</td><td>Repose of St John — end of the Apostolic Age</td></tr>
</tbody></table></div>
{{F:early-14}}
<h2>First-century heresies</h2>
<ul>
<li><strong>Judaizers (circumcising the Gentiles)</strong>: “Unless you are circumcised according to the custom of Moses, you cannot be saved” (Acts 15:1). Settled by the <strong>Council of Jerusalem, AD 49</strong> — the first council in church history.</li>
<li><strong>Gnosticism</strong> (continued into the 2nd century): God lives in a world of spiritual light and matter is evil, so many denied the Incarnation and said Christ’s humanity was an illusion. Salvation comes by escaping to the spiritual world through “knowledge” (gnosis). It spread in Judea, Greece and Egypt. Simon Magus (Acts 8:9–24) is thought to be the first Christian Gnostic, followed by his disciple Menander the Samaritan.</li>
</ul>
{{F:early-16}}
<h1>The Second Century</h1>
<div class="scroll"><table><thead><tr><th>Year</th><th>Event</th></tr></thead><tbody>
<tr><td>AD 108</td><td>Third persecution under Trajan</td></tr>
<tr><td>130–135</td><td>Bar Kokhba revolt in Jerusalem</td></tr>
<tr><td>138–150</td><td>Early attempts at monasticism (Frontonius the Egyptian)</td></tr>
<tr><td>155</td><td>Martyrdom of St Polycarp, Bishop of Smyrna</td></tr>
<tr><td>162</td><td>Fourth persecution under Marcus Aurelius</td></tr>
<tr><td>175/177</td><td>St Irenaeus becomes Bishop of Lyon</td></tr>
<tr><td>c. 170</td><td>Muratorian Fragment: oldest known list of New Testament books</td></tr>
<tr><td>189</td><td>Pope Demetrius the Vinedresser, Bishop of Alexandria</td></tr>
<tr><td>189–190</td><td>Debate over the date of Easter (the Epact calculation)</td></tr>
<tr><td>190</td><td>Revival of the Catechetical School of Alexandria (Pantaenus)</td></tr>
<tr><td>192–202</td><td>Fifth persecution under Septimius Severus</td></tr>
</tbody></table></div>
{{F:early-18}}
<h2>ICHTHUS: the sign of the fish</h2>
<p>The Greek word for “fish” (ΙΧΘΥΣ) is an acrostic of “Jesus Christ, God’s Son, Saviour” — a secret sign by which Christians recognized each other in times of persecution.</p>
{{F:early-19}}
<h2>Second-century heresies</h2>
<ul>
<li><strong>Marcionism</strong>: Marcion, a bishop’s son, moved to Rome c. 135. Seeing a contrast between the God of the Old Testament and the God of Jesus, he rejected the whole Old Testament and accepted only Luke’s Gospel and 10 Pauline epistles.</li>
<li><strong>Docetism</strong> (from “to seem”): Christ did not truly take a body but only “seemed” to have one; some said Simon of Cyrene was crucified in His place. Fought by St Ignatius of Antioch and Tertullian.</li>
<li><strong>Montanism</strong>: Montanus, with two women (Maximilla and Priscilla), claimed prophetic messages from the Paraclete, preaching the imminent end of the world and a 1000-year reign of Christ on earth.</li>
</ul>
{{F:early-20}}
<h2>Second-century saints</h2>
<ul>
<li><strong>St Polycarp</strong> (martyred 155): disciple of St John and Bishop of Smyrna; fought Marcion; thought to be the “angel of the church in Smyrna” (Rev 2:8). His letter to the Philippians is a key source of Tradition.</li>
<li><strong>Pope Demetrius the Vinedresser</strong> (reposed 232): 12th Patriarch of Alexandria, a simple farmer and one of the last married bishops; he revived the School of Alexandria and is credited with the Easter calculation (Epact).</li>
</ul>
{{F:early-21}}
<h1>The Third Century</h1>
<div class="scroll"><table><thead><tr><th>Year</th><th>Event</th></tr></thead><tbody>
<tr><td>235</td><td>Sixth persecution under Maximinus</td></tr>
<tr><td>249</td><td>Seventh persecution under Decius</td></tr>
<tr><td>249–259</td><td>St Paul the first hermit enters the desert</td></tr>
<tr><td>257</td><td>Eighth persecution under Valerian</td></tr>
<tr><td>269</td><td>Local Council of Antioch (against Paul of Samosata)</td></tr>
<tr><td>271</td><td>St Antony, father of monks, enters the desert</td></tr>
<tr><td>274</td><td>Ninth persecution under Aurelian</td></tr>
<tr><td>284</td><td>Diocletian becomes emperor (start of the Coptic Era of the Martyrs)</td></tr>
<tr><td>285</td><td>The Empire divided into East and West</td></tr>
</tbody></table></div>
{{F:early-23}}
<h2>Third-century heresies</h2>
<ul>
<li><strong>Sabellius (c. 220)</strong>: a Libyan priest who rejected three Persons in God; Father, Son and Spirit were only “modes” of one God (like water as ice, liquid and steam). Opposed by Pope Dionysius and Hippolytus.</li>
<li><strong>Manichaeism (c. 240)</strong>: a new religion founded by Mani the Persian, mixing Gnosticism, Christianity and Zoroastrianism — two kingdoms of light and darkness, reincarnation, and a line of prophets including Zoroaster, Buddha, Jesus and Mani.</li>
<li><strong>Novatianists (c. 250)</strong>: refused to readmit those who denied the faith under persecution even after repentance. Novatian was deposed by a council in Carthage; his ideas grew into the Donatists of the 4th century.</li>
<li><strong>Paul of Samosata (c. 260)</strong>: Bishop of Antioch supported by Queen Zenobia of Palmyra; taught that Jesus was an ordinary man “adopted” by God at His baptism, and denied the divinity of the Holy Spirit. Condemned at the Council of Antioch.</li>
</ul>
{{F:early-24}}
<h2>Third-century figures</h2>
<ul>
<li><strong>Origen</strong> (reposed 255): disciple of St Clement of Alexandria, head of the School of Alexandria at 18; author of the “Hexapla”, “On First Principles” and hundreds of works — but a controversial figure.</li>
<li><strong>St Cyprian</strong> (martyred 258): disciple of Tertullian and Bishop of Carthage; presided over the council that discussed re-baptising heretics, and fought Novatian.</li>
</ul>
{{F:early-25}}
""")

# ---------------------------------------------------------------- tradition & canon
sec("tradition", G_EARLY, dict(ar="التقليد والرتب وقانون العهد الجديد", en="Tradition, Clergy & the NT Canon"),
    dict(ar="كيف تسلّمنا الإيمان والكتاب", en="How the faith and the Scriptures were handed down"),
    ["early-26","early-27","early-28","early-29","early-30","early-31","early-32","early-33","early-34","whyorth-09"],
"""
<h1>التقليد المقدس</h1>
<p>كلمة «التقليد» في يونانية العهد الجديد تعني «تسليم شيء باليد»، أي «تقديم وديعة واستلامها»: جيل يسلّم الإيمان وجيل يتسلّمه. ويوجد تقليد شفهي وتقليد مكتوب.</p>
<blockquote>«فَإِنَّنِي سَلَّمْتُ إِلَيْكُمْ فِي الأَوَّلِ مَا قَبِلْتُهُ أَنَا أَيْضًا» (١كو ١٥: ٣) — «فَاثْبُتُوا إِذًا أَيُّهَا الإِخْوَةُ وَتَمَسَّكُوا بِالتَّعَالِيمِ (التقاليد) الَّتِي تَعَلَّمْتُمُوهَا، سَوَاءٌ كَانَ بِالْكَلاَمِ أَمْ بِرِسَالَتِنَا» (٢تس ٢: ١٥).</blockquote>
<h2>لماذا التقليد مهم؟</h2>
<ul>
<li>من خلاله عرفنا الأسفار الصحيحة للكتاب المقدس.</li>
<li>من خلاله نفهم الكتاب المقدس فهمًا صحيحًا.</li>
<li>من خلاله تسلّمنا تراث الكنيسة وطقوسها.</li>
<li>من خلاله حُفظت العقيدة الأرثوذكسية.</li>
<li>من خلاله تسلّمنا النظام الكنسي وهيكله.</li>
</ul>
<p><em>«التقليد هو الإيمان الحي للأموات، أما التقليدية فهي الإيمان الميت للأحياء».</em> ومبدأ <strong>«إجماع الآباء»</strong>: لا نعتمد على أب واحد ولا على اقتباس واحد، بل ندرس مفردات كل أب في سياقه.</p>
{{F:early-27}}
<h2>مصادر التقليد المكتوب</h2>
<div class="scroll"><table><thead><tr><th>مصادر ترجع للآباء الرسل</th><th>مصادر ترجع للآباء الرسوليين</th><th>المعتمدة في الكنيسة القبطية</th></tr></thead><tbody>
<tr><td>الديداكية (~١٠٠م)</td><td>رسائل أكليمنضس الروماني (~٩٧م)</td><td>الدسقولية السريانية (~٢٥٠م)</td></tr>
<tr><td>التقليد الرسولي لهيبوليتس (~٢١٥م)</td><td>رسائل إغناطيوس الأنطاكي (~١٠٠م)</td><td>التقليد الرسولي لهيبوليتس (~٣٤٠م)</td></tr>
<tr><td>الدسقولية السريانية (~٢٥٠م)</td><td>رسائل بوليكاربوس (~١١٠م)</td><td>كتب «عهد ربنا» (~٤٥٠–٥٠٠م)</td></tr>
<tr><td>النظام الرسولي (~٣٠٠–٣٥٠م)</td><td>رسالة برنابا (~١٣٠م)، الراعي هرماس (١٤٠–١٥٥م)</td><td>١٢٧ قانونًا للرسل (~٣٢٥–٣٤١م)</td></tr>
<tr><td>القوانين الرسولية (~٣٨٠م)</td><td>وغيرها</td><td></td></tr>
</tbody></table></div>
{{F:early-28}}
<h1>الرتب الكنسية</h1>
<div class="scroll"><table><thead><tr><th>الرتبة</th><th>الأساس الكتابي والتاريخي</th></tr></thead><tbody>
<tr><td>الشمامسة</td><td>أع ٦؛ ١تي ٣: ١–١٣؛ في ١: ١</td></tr>
<tr><td>القسوس / الشيوخ</td><td>أع ٢٠: ١٧–٣٨؛ ١بط ٥: ١؛ ١تي ٥: ١٧؛ تي ١: ٥</td></tr>
<tr><td>الأساقفة</td><td>١تي ٣: ٢؛ في ١: ١؛ تي ١: ٧ — وفي الديداكية ورسائل أكليمنضس وإغناطيوس</td></tr>
<tr><td>البابا / البطريرك</td><td>أول من استخدم لقب «بابا» هو ياروكلاس، الأسقف الـ١٣ للإسكندرية (٢٣٢–٢٤٩م)؛ ولقب «بطريرك» شاع غالبًا بعد ٤٥١م</td></tr>
<tr><td>المعترفون</td><td>ظهرت بسبب اضطهاد القرنين الأول والثاني؛ المعترف يمكنه أداء أدوار كهنوتية دون وضع يد، لكن إن صار أسقفًا يجب أن يُرسم (التقليد الرسولي لهيبوليتس)</td></tr>
<tr><td>الأنبياء</td><td>أع ١١: ٢٨ و٢١: ١٠؛ ١كو ١٢: ٢٨؛ الديداكية فصل ١١ — انتهت بنهاية العصر الرسولي</td></tr>
</tbody></table></div>
{{F:early-30}}
<p>يقول القديس إغناطيوس الأنطاكي: «يليق بكم أن تسلكوا باتفاق مع فكر أسقفكم … أما لفيف كهنتكم فهو في انسجام مع الأسقف انسجام الأوتار والقيثارة».</p>
<h1>تجميع العهد الجديد (القانون)</h1>
<blockquote>«كُلُّ الْكِتَابِ هُوَ مُوحًى بِهِ مِنَ اللهِ، وَنَافِعٌ لِلتَّعْلِيمِ وَالتَّوْبِيخِ، لِلتَّقْوِيمِ وَالتَّأْدِيبِ الَّذِي فِي الْبِرِّ» (٢تي ٣: ١٦)</blockquote>
<h2>المعايير التي وضعها الآباء لقبول السفر</h2>
<ol>
<li>أن يكون الكاتب أحد الرسل أو من المقربين لهم.</li>
<li>ألا يتعارض مع كتابات الوحي الأخرى في التعليم العقائدي.</li>
<li>أن يكون له نفس «الروح» والطابع العام لكتابات الوحي.</li>
<li>أن يكون قد استشهد به الكتّاب المسيحيون الأوائل وقبلته غالبية الكنائس.</li>
</ol>
{{F:early-33}}
<h2>تطور تجميع العهد الجديد</h2>
<div class="scroll"><table><thead><tr><th>التاريخ</th><th>المرحلة</th></tr></thead><tbody>
<tr><td>٥٠–١٠٠م</td><td>كتابة أسفار العهد الجديد؛ نياحة يوحنا آخر الرسل ~١٠١م</td></tr>
<tr><td>~١٧٠م</td><td><strong>القانون الموراتوري</strong>: أقدم قائمة معروفة — يذكر كل الأسفار تقريبًا ما عدا ٤ منها</td></tr>
<tr><td>~١٨٠م</td><td>القديس إيريناؤس يستشهد بكل الأسفار تقريبًا ما عدا ٤</td></tr>
<tr><td>٣٦٧م</td><td><strong>الرسالة الفصحية الـ٣٩ للبابا أثناسيوس</strong> تذكر الـ٢٧ سفرًا كاملة لأول مرة</td></tr>
<tr><td>٣٩٣م و٣٩٧م</td><td>مجمع هيبو ومجمع قرطاجنة الثالث يؤكدان الـ٢٧ سفرًا</td></tr>
</tbody></table></div>
{{F:early-34}}
<h2>القانون الموراتوري (~١٧٠م)</h2>
<p>اكتشفه لودوفيكو أنطونيو موراتوري في مخطوطة بمكتبة أمبروزيانا بميلانو، ونشره عام ١٧٤٠م. أهم ما فيه:</p>
<ul>
<li>يذكر لوقا «الإنجيل الثالث» ويوحنا «الإنجيل الرابع» (بداية النص مفقودة، والأرجح أنها تكلمت عن متى ومرقس).</li>
<li>يقبل أعمال الرسل، و١٣ رسالة لبولس (للكنائس السبع ثم فليمون وتيطس وتيموثاوس)، ويهوذا، ورسالتين ليوحنا، ورؤيا يوحنا.</li>
<li>يرفض رسالتين مزورتين باسم بولس «إلى اللاودكيين» و«إلى السكندريين» كُتبتا لخدمة بدعة مارسيون: «لأنه لا يليق أن يُخلط المرّ بالعسل».</li>
<li>يقول عن «الراعي» لهرماس إنه كُتب حديثًا في روما، فيمكن قراءته لكن لا يُقرأ علنًا في الكنيسة.</li>
</ul>
""",
"""
<h1>Holy Tradition</h1>
<p>In New Testament Greek, “tradition” means “handing something over” — “giving a deposit and receiving it”: one generation hands down the faith and the next receives it. There is oral Tradition and written Tradition.</p>
<blockquote>“For I delivered to you first of all that which I also received” (1 Cor 15:3) — “Stand fast and hold the traditions which you were taught, whether by word or our epistle” (2 Thess 2:15).</blockquote>
<h2>Why Tradition matters</h2>
<ul>
<li>Through it we know the true books of the Bible.</li>
<li>Through it we understand the Bible rightly.</li>
<li>Through it we received the Church’s heritage and liturgy.</li>
<li>Through it Orthodox doctrine was protected.</li>
<li>Through it we received church order and structure.</li>
</ul>
<p><em>“Tradition is the living faith of the dead; traditionalism is the dead faith of the living.”</em> The principle of <strong>“consensus of the Fathers”</strong>: we do not rely on a single father or a single quotation, but study each father’s vocabulary in its own context.</p>
{{F:early-27}}
<h2>Written sources of Tradition</h2>
<div class="scroll"><table><thead><tr><th>Attributed to the apostles</th><th>From the Apostolic Fathers</th><th>Accepted in the Coptic Church</th></tr></thead><tbody>
<tr><td>The Didache (c. 100)</td><td>Letters of St Clement of Rome (c. 97)</td><td>Syriac Didascalia (c. 250)</td></tr>
<tr><td>Apostolic Tradition of Hippolytus (c. 215)</td><td>Letters of St Ignatius of Antioch (c. 100)</td><td>Apostolic Tradition of Hippolytus (c. 340)</td></tr>
<tr><td>Syriac Didascalia (c. 250)</td><td>Letters of St Polycarp (c. 110)</td><td>Testament of Our Lord (c. 450–500)</td></tr>
<tr><td>Apostolic Order (c. 300–350)</td><td>Epistle of Barnabas (c. 130), Shepherd of Hermas (140–155)</td><td>127 Canons of the Apostles (c. 325–341)</td></tr>
<tr><td>Apostolic Constitutions (c. 380)</td><td>and others</td><td></td></tr>
</tbody></table></div>
{{F:early-28}}
<h1>Church orders (ranks)</h1>
<div class="scroll"><table><thead><tr><th>Order</th><th>Biblical and historical basis</th></tr></thead><tbody>
<tr><td>Deacons</td><td>Acts 6; 1 Tim 3:1–13; Phil 1:1</td></tr>
<tr><td>Priests / presbyters</td><td>Acts 20:17–38; 1 Pet 5:1; 1 Tim 5:17; Titus 1:5</td></tr>
<tr><td>Bishops</td><td>1 Tim 3:2; Phil 1:1; Titus 1:7 — and in the Didache and the letters of Clement and Ignatius</td></tr>
<tr><td>Pope / Patriarch</td><td>“Pope” was first used by Heraclas, 13th Bishop of Alexandria (232–249); “Patriarch” became common mostly after 451</td></tr>
<tr><td>Confessors</td><td>Arose from the persecutions of the 1st–2nd centuries; a confessor could fulfil priestly roles without laying-on of hands, but had to be ordained to become a bishop (Apostolic Tradition of Hippolytus)</td></tr>
<tr><td>Prophets</td><td>Acts 11:28, 21:10; 1 Cor 12:28; Didache ch. 11 — ended with the Apostolic Age</td></tr>
</tbody></table></div>
{{F:early-30}}
<p>St Ignatius of Antioch: “It is fitting that you should run together in accordance with the mind of your bishop … your justly renowned presbytery is attuned to the bishop as strings to a harp.”</p>
<h1>Gathering the New Testament (the Canon)</h1>
<blockquote>“All Scripture is given by inspiration of God, and is profitable for doctrine, for reproof, for correction, for instruction in righteousness” (2 Tim 3:16)</blockquote>
<h2>The Fathers’ criteria for accepting a book</h2>
<ol>
<li>The writer must be an apostle or a close associate of the apostles.</li>
<li>It must not contradict other inspired writings in doctrine.</li>
<li>It must have the same “feel” and character as the other inspired writings.</li>
<li>It must have been quoted by early Christian writers and accepted by most churches.</li>
</ol>
{{F:early-33}}
<h2>How the New Testament canon developed</h2>
<div class="scroll"><table><thead><tr><th>Date</th><th>Stage</th></tr></thead><tbody>
<tr><td>AD 50–100</td><td>New Testament books written; John, the last apostle, reposes c. 101</td></tr>
<tr><td>c. 170</td><td><strong>Muratorian Fragment</strong>: oldest known list — names almost all books except 4</td></tr>
<tr><td>c. 180</td><td>St Irenaeus cites almost all the books except 4</td></tr>
<tr><td>367</td><td><strong>39th Festal Letter of Pope Athanasius</strong> lists the full 27 books for the first time</td></tr>
<tr><td>393 & 397</td><td>Councils of Hippo and Third Carthage confirm the 27 books</td></tr>
</tbody></table></div>
{{F:early-34}}
<h2>The Muratorian Fragment (c. 170)</h2>
<p>Discovered by Ludovico Antonio Muratori in a manuscript in the Ambrosian Library, Milan, and published in 1740 (translation: Metzger). Key points:</p>
<ul>
<li>Names Luke as “the third Gospel” and John as “the fourth” (the opening is lost and most likely spoke of Matthew and Mark).</li>
<li>Accepts Acts, 13 Pauline epistles (to seven churches, then Philemon, Titus and Timothy), Jude, two epistles of John and the Apocalypse of John.</li>
<li>Rejects two epistles forged in Paul’s name “to the Laodiceans” and “to the Alexandrians” to further Marcion’s heresy — “for it is not fitting that gall be mixed with honey.”</li>
<li>Says the Shepherd of Hermas was written “very recently, in our times, in the city of Rome”: it may be read privately but not publicly in church.</li>
</ul>
""")
