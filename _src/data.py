B="https://www.razore.co.il/"
L={
 "green":B+"%d7%91%d7%a0%d7%99%d7%99%d7%94-%d7%99%d7%a8%d7%95%d7%a7%d7%94/",
 "thermal":B+"%d7%99%d7%99%d7%a2%d7%95%d7%a5-%d7%aa%d7%a8%d7%9e%d7%99/",
 "env":B+"%d7%90%d7%99%d7%9b%d7%95%d7%aa-%d7%a1%d7%91%d7%99%d7%91%d7%94/",
 "soil":B+"%d7%99%d7%99%d7%a2%d7%95%d7%a5-%d7%91%d7%aa%d7%97%d7%95%d7%9d-%d7%94%d7%a7%d7%a8%d7%a7%d7%a2/",
 "hydro":B+"%d7%99%d7%99%d7%a2%d7%95%d7%a5-%d7%91%d7%aa%d7%97%d7%95%d7%9d-%d7%94%d7%94%d7%99%d7%93%d7%a8%d7%95%d7%9c%d7%95%d7%92%d7%99%d7%94/",
 "acoustic":B+"%d7%99%d7%99%d7%a2%d7%95%d7%a5-%d7%91%d7%aa%d7%97%d7%95%d7%9d-%d7%94%d7%90%d7%a7%d7%95%d7%a1%d7%98%d7%99%d7%a7%d7%94-%d7%95%d7%94%d7%a8%d7%a2%d7%a9/",
 "radiation":B+"%d7%99%d7%99%d7%a2%d7%95%d7%a5-%d7%91%d7%aa%d7%97%d7%95%d7%9d-%d7%94%d7%a7%d7%a8%d7%99%d7%a0%d7%94/",
 "contact":B+"%d7%a6%d7%95%d7%a8-%d7%a7%d7%a9%d7%a8-2/",
}
PAGE_TITLES={"green":"בנייה ירוקה","thermal":"ייעוץ תרמי","env":"איכות סביבה","soil":"ייעוץ בתחום הקרקע","hydro":"ייעוץ בתחום ההידרולוגיה","acoustic":"ייעוץ בתחום האקוסטיקה והרעש","radiation":"ייעוץ בתחום הקרינה","contact":"צור קשר"}
# A = accent element (class a). Paths on 48x48, stroke 2.
S=[
 dict(id="green-building",name="בנייה ירוקה",tag="ת״י 5281",desc="ליווי לתקן 5281 מההיתר ועד תעודת הגמר, LEED ו-WELL ושיפוץ ירוק",link="green",
  svg='<path d="M9 40V18l11-6v28"/><path d="M20 40V22h12v18"/><path d="M6 40h36"/><path d="M13 22h3M13 28h3M13 34h3M24 27h4M24 33h4"/><path class="a" d="M33 18c0-7 5-11 11-11 0 7-4 11-11 11z"/><path class="a" d="M33 18c2-3 5-5 8-7"/>'),
 dict(id="thermal-1045",name="דוח תרמי",tag="ת״י 1045",desc="חישוב בידוד תרמי למעטפת הבניין והגשה מתואמת לבקרת התכן",link="thermal",
  svg='<path d="M6 8v32M12 8v32M18 8v32"/><path d="M6 14h12M6 26h12M6 38h12" stroke-dasharray="2 3"/><path d="M33 9a4 4 0 0 1 8 0v19a7 7 0 1 1-8 0z"/><circle class="a" cx="37" cy="33" r="3.2"/><path class="a" d="M37 30V16"/><path d="M24 18h4M24 24h4M24 30h4"/>'),
 dict(id="energy-rating-5282",name="דירוג אנרגטי",tag="ת״י 5282",desc="סימולציה ודירוג אנרגטי למבנה, מגורים ושאינם מגורים",link="thermal",
  svg='<path class="a" d="M8 9h14l3 4-3 4H8z"/><path d="M8 19h20l3 4-3 4H8z"/><path d="M8 29h26l3 4-3 4H8z"/><path d="M8 39h32"/><path class="a" d="M36 10l2.2 2.2L42 8"/>'),
 dict(id="energy-survey",name="סקר אנרגיה",tag="אנרגיה מתחדשת",desc="סקרי אנרגיה ואיפוס אנרגטי, מערכות סולאריות, אגירה וטעינת רכב חשמלי",link="thermal",
  svg='<path d="M6 34l6-14h26l4 14z"/><path d="M8.5 28h31M16 20l-2.5 14M24 20v14M32 20l2.5 14"/><path d="M24 34v6M17 40h14"/><circle class="a" cx="38" cy="10" r="4"/><path class="a" d="M38 2v1.5M44 10h1.5M42.5 5.5l1-1M33.5 5.5l-1-1"/>'),
 dict(id="microclimate",name="מיקרו־אקלים",tag="רוחות והצללה",desc="ניתוח רוחות, הצללה ונוחות תרמית במרחב הציבורי ובין הבניינים",link="green",
  svg='<circle class="a" cx="15" cy="15" r="6"/><path class="a" d="M15 3v2M15 25v2M3 15h2M25 15h2M6.5 6.5l1.4 1.4M22.1 22.1l1.4 1.4M23.5 6.5l-1.4 1.4"/><path d="M6 32h24a5 5 0 1 0-5-5"/><path d="M6 39h30a4 4 0 1 1-4 4"/><path d="M30 25h10a4 4 0 1 0-4-4"/>'),
 dict(id="acoustics",name="אקוסטיקה ורעש",tag="dB",desc="חוות דעת אקוסטית להיתר, חיזוי רעש לתב״ע ומדידת סיום לטופס 4",link="acoustic",
  svg='<path d="M7 19h7l10-8v26l-10-8H7z"/><path class="a" d="M30 18a8 8 0 0 1 0 12"/><path class="a" d="M35 13a15 15 0 0 1 0 22"/><path d="M40 9a21 21 0 0 1 0 30"/>'),
 dict(id="radiation",name="קרינה בלתי מייננת",tag="ELF · RF",desc="חוות דעת קרינה לחדרי שנאים וקווי מתח, ובדיקות אנטנות מול התקן",link="radiation",
  svg='<path d="M24 20l-8 22M24 20l8 22M18.5 35h11M20.5 29h7"/><circle cx="24" cy="16" r="3"/><path class="a" d="M16.5 8.5a10.5 10.5 0 0 0 0 15M31.5 8.5a10.5 10.5 0 0 1 0 15"/><path d="M11 4a17 17 0 0 0 0 24M37 4a17 17 0 0 1 0 24"/>'),
 dict(id="hydrology",name="הידרולוגיה וניהול נגר",tag="H₂O",desc="מסמך ניהול מי נגר עילי, השהיה והחדרה, וייעוץ איטום",link="hydro",
  svg='<path d="M24 5c6 8 10 13 10 18a10 10 0 0 1-20 0c0-5 4-10 10-18z"/><path class="a" d="M19.5 24a4.5 4.5 0 0 0 4.5 4.5"/><path d="M4 40c4 0 4-3 8-3s4 3 8 3 4-3 8-3 4 3 8 3 4-3 8-3"/><path class="a" d="M4 45c4 0 4-3 8-3s4 3 8 3 4-3 8-3 4 3 8 3 4-3 8-3"/>'),
 dict(id="environmental",name="נספח וחוות דעת סביבתית",tag="ECO",desc="נספח סביבתי לתב״ע ולהיתר ותסקירי השפעה, לפי אוגדן הדרישות הסביבתיות",link="env",
  svg='<path d="M11 5h18l8 8v30H11z"/><path d="M29 5v8h8"/><path d="M16 15h8M16 21h6"/><path class="a" d="M17 38c0-8 6-13 14-13 0 9-6 13-14 13z"/><path class="a" d="M17 38c3-4 6-7 10-9"/>'),
 dict(id="soil-gas",name="קרקע, גז קרקע וראדון",tag="סקרים",desc="סקרי קרקע, גז קרקע, ראדון ואסבסט לפני תכנון ובנייה",link="soil",
  svg='<path d="M4 20h40"/><path d="M4 28h40M4 36h40" stroke-dasharray="3 3"/><path d="M4 44h40"/><path class="a" d="M24 4v30"/><path class="a" d="M20 30l4 6 4-6"/><path d="M10 20c2-4 4-4 6 0M32 20c2-5 5-5 7 0"/>'),
 dict(id="air-quality",name="איכות אוויר ורישוי",tag="היתר פליטה",desc="איכות אוויר, היתר פליטה, היתר רעלים, רישוי עסקים וסקרי ריח",link="env",
  svg='<path d="M5 43V27l9 5v-5l9 5v-5l9 5V12h8v31z"/><path d="M5 43h38"/><path class="a" d="M32 8c0-3 3-4 5-2 1-3 6-3 6 1 2 0 3 3 0 4h-9c-2 0-3-2-2-3z"/><path d="M12 38h3M20 38h3M28 38h3"/>'),
 dict(id="waste-recycling",name="פסולת ומחזור",tag="מחזור",desc="נספח אשפה ופסולת בתכנון, מחזור ופסולת בניין",link="env",
  svg='<path d="M11 16h26l-2.5 27h-21z"/><path d="M8 16h32M19 16v-4h10v4"/><path class="a" d="M24 23l3.5 6h-7z"/><path class="a" d="M18 35l3-1M30 35l-3-1M21 30l-3 5h12l-3-5"/>'),
]
