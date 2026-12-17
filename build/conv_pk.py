"""SEO extras for the Pakistan / South Asia conversion pages (applied by gen_conversions.py)."""
S = 0.933105      # kg per seer (maund 37.3242 / 40)
T = 11.6638       # grams per tola
def f(x, d=3):
    s = ('%.*f' % (d, x)).rstrip('0').rstrip('.')
    ip, _, fp = s.partition('.')
    return '{:,}'.format(int(ip)) + ('.' + fp if fp else '')
SEER_FRAC = ("What do sawa, sada, dera, dhai and pauna ser mean in kg?",
  "These are the common spoken fractions. Pauna ser (0.75) is %s kg, sawa ser (1.25) is %s kg, dera ser (1.5) is %s kg, dhai ser (2.5) is %s kg. Sada means add a half: sada char ser (4.5) is %s kg, and sawa char ser (4.25) is %s kg. These use 1 seer = 0.9331 kg." %
  (f(.75*S,4), f(1.25*S,4), f(1.5*S,4), f(2.5*S,4), f(4.5*S,3), f(4.25*S,3)))
PK = {
 'tola-to-grams': dict(seo='Tola to Grams – 1 Tola = 11.66 g', metadesc='Tola to grams converter: 1 tola = 11.6638 g. Check 1, 5, 10 or 100 tola in grams, or grams to tola. Free, no sign-up, works in your browser.',
   kw='People also search this as "tola in gram", "1 tola in gm" or "tola to gram". The answers are the same.',
   samples=[0.5,1,2,2.5,5,7,10,20,50,100], rsamples=[1,5,10,50,100,250,500,1000],
   faqs_extra=[("How many grams is 10 tola?","10 tola is %s grams." % f(10*T,2)),("How many grams is 1 tola of gold?","1 tola of gold is 11.6638 grams, usually rounded to 11.66 grams. Gold is weighed by the tola in Pakistan and India.")]),
 'tola-to-ounces': dict(seo='Tola to Ounces – 1 Tola = 0.411 oz', metadesc='Tola to ounces converter: 1 tola = 0.4114 oz (11.6638 g). Convert tola to ounces or ounces to tola instantly. Free, no sign-up.',
   samples=[0.5,1,2,5,10,20,50,100], rsamples=[1,2,5,10,20,50],
   faqs_extra=[("How many ounces is 10 tola?","10 tola is %s ounces (116.638 grams)." % f(10*T/28.349523125,3))]),
 'seer-to-kg': dict(seo='Seer to Kg – 1 Seer = 0.933 kg', metadesc='Seer to kg converter: 1 seer = 0.9331 kg. Works for ser, sher and fractions like sawa or sada char ser. Free, no sign-up, works in your browser.',
   kw='In Urdu and Roman Urdu it is written "ser", "sher" or "seer", and you may also see "seru" or "sair". This page uses the Pakistani standard seer of 0.9331 kg, so check locally if a trader uses an older or regional seer. People also say sawa (1.25), dera (1.5), dhai (2.5) and pauna (0.75), and sada for a half, so "sada char ser" is 4.5 seer.',
   samples=[0.5,0.75,1,1.25,1.5,2,2.5,4.25,4.5,5,10,40], rsamples=[1,2,5,10,25,50,100],
   faqs_extra=[SEER_FRAC,("How many kg is 5 seer?","5 seer is %s kg." % f(5*S,3))]),
 'maund-to-kg': dict(seo='Maund to Kg – 1 Maund = 37.32 kg', metadesc='Maund to kg converter: 1 maund = 37.3242 kg (40 seer). Convert maund (man) to kilograms or kilograms to maund. Free, no sign-up.',
   kw='The maund is also written "man" or "mann". People often say it for wheat, rice and cotton quantities.',
   samples=[0.5,1,2,5,10,20,25,50,100], rsamples=[10,25,50,100,250,500,1000],
   faqs_extra=[("How many kg is 10 maund?","10 maund is 373.242 kilograms.")]),
 'maund-to-seer': dict(seo='Maund to Seer – 1 Maund = 40 Seer', metadesc='Maund to seer converter: 1 maund = 40 seer (37.3242 kg). Convert maund to seer or seer to maund instantly. Free, no sign-up.',
   samples=[0.25,0.5,1,2,5,10,20,50,100], rsamples=[10,20,40,80,100,200,400]),
 'kanal-to-square-feet': dict(seo='Kanal to Square Feet – 1 Kanal = 5,445 sq ft', metadesc='Kanal to square feet converter: 1 kanal = 5,445 sq ft (20 marla, 605 square yards). Convert 1, 2, 4 or 8 kanal to square feet. Free, no sign-up.',
   kw='People also search this as "kanal in sq ft", "kanal to sqft" or "1 kanal in square feet in Pakistan".',
   samples=[0.5,1,2,3,4,5,8,10,16,20,50], rsamples=[1000,2722.5,5445,10890,27225,54450],
   faqs_extra=[("How many square feet are in 1 kanal in Pakistan?","1 kanal is 5,445 square feet. That is 20 marla, 605 square yards (gaz) or about 505.86 square metres."),("How many square feet are in 2 kanal?","2 kanal is 10,890 square feet."),("How many square feet are in 4 kanal?","4 kanal is 21,780 square feet.")]),
 'kanal-to-marla': dict(seo='Kanal to Marla – 1 Kanal = 20 Marla', metadesc='Kanal to marla converter: 1 kanal = 20 marla (5,445 sq ft). Convert kanal to marla or marla to kanal instantly. Free, no sign-up.',
   samples=[0.25,0.5,1,2,3,4,5,8,10,20], rsamples=[1,5,10,20,40,100],
   faqs_extra=[("How many marla are in 1 kanal?","1 kanal is 20 marla. Half a kanal is 10 marla and a quarter kanal is 5 marla.")]),
 'marla-to-square-feet': dict(seo='Marla to Square Feet – 1 Marla = 272.25 sq ft', metadesc='Marla to square feet converter: 1 marla = 272.25 sq ft (30.25 square yards). Convert 3, 5, 7 or 10 marla to square feet. Free, no sign-up.',
   samples=[1,2,3,5,7,10,12,20,40,100], rsamples=[225,272.25,500,1000,2722.5,5445],
   faqs_extra=[("Is a marla always 272.25 square feet?","This page uses the standard (revenue) marla of 272.25 square feet, which is 30.25 square yards. Some housing societies and cities use a smaller marla, so check with your society if the exact size matters.")]),
 'marla-to-square-meters': dict(seo='Marla to Square Metres – 1 Marla = 25.29 m²', metadesc='Marla to square metres converter: 1 marla = 25.2929 m² (272.25 sq ft). Convert 3, 5, 10 or 20 marla to square metres. Free, no sign-up.',
   samples=[1,2,3,5,7,10,20,40], rsamples=[25,50,100,250,500,1000]),
 'gaz-to-square-feet': dict(seo='Gaz to Square Feet – 1 Gaz = 9 sq ft', metadesc='Gaz to square feet converter: 1 gaz (square yard) = 9 sq ft. Convert plot sizes in gaz to square feet or square metres. Free, no sign-up.',
   kw='Plot sizes in Karachi and elsewhere are often quoted in "gaz" or "square yards". A 120 gaz plot is 1,080 square feet.',
   samples=[1,2,5,10,50,80,120,200,240,400,500], rsamples=[9,90,450,900,1080,2160]),
 'acre-to-kanal': dict(seo='Acre to Kanal – 1 Acre = 8 Kanal', metadesc='Acre to kanal converter: 1 acre = 8 kanal (160 marla, 43,560 sq ft). Convert acres to kanal or kanal to acres instantly. Free, no sign-up.',
   samples=[0.25,0.5,1,2,4,5,10,20,50], rsamples=[1,2,4,8,16,40]),
}

ST, LB = 6.35029318, 0.45359237
def kg_to_stlb(kg):
    base=kg; big=int(base/ST+1e-9); small=round((base-big*ST)/LB,1)
    if small>=14: big+=1; small=round(small-14,1)
    return '%d st %s lb' % (big, ('%g' % small))
PK.update({
 'stone-to-kg': dict(seo='Stone to Kg – 1 Stone = 6.35 kg',
   kw='People also search this as "10st 7lb in kg", "12 stone 8 in kg" or "stones and pounds to kg". Use the stones and pounds box on this page for any weight.',
   compound=dict(kind='sum', title='Stones and pounds to kg', fields=[('Stone',ST,10),('Pounds',LB,7)], outs=[('kg',1,2),('lb',LB,1)]),
   metadesc='Stone to kg converter: 1 stone = 6.35 kg. Includes a stones and pounds box (10 st 7 lb = 66.7 kg). Free, no sign-up, works in your browser.',
   faqs_extra=[("How many kg is 10 stone 7 pounds?","10 st 7 lb is %s kg. Use the stones and pounds box on this page for any weight." % f(10*ST+7*LB,2))]),
 'kg-to-stone': dict(seo='Kg to Stone and Pounds – 70 kg = %s' % kg_to_stlb(70),
   compound=dict(kind='split', title='Kg to stones and pounds', field=('Kilograms',1,70), big=('st',ST), small=('lb',LB), ratio=14),
   metadesc='Kg to stone converter: 1 kg = 0.1575 st. Also shows stones and pounds (70 kg = %s). Free, no sign-up, works in your browser.' % kg_to_stlb(70),
   faqs_extra=[("How do I convert kg to stones and pounds?","Divide the kilograms by 6.35 to get stones. Multiply the leftover part by 14 to get pounds. Or use the box on this page: 70 kg is %s, and 80 kg is %s." % (kg_to_stlb(70), kg_to_stlb(80)))]),
 'feet-inches-to-cm': dict(seo='Feet and Inches to Cm – 5 ft 10 in = 177.8 cm',
   compound=dict(kind='sum', title='Feet and inches to cm', fields=[('Feet',30.48,5),('Inches',2.54,10)], outs=[('cm',1,1),('m',100,3)]),
   how='multiply the feet by 30.48 and the inches by 2.54, then add them', back='divide the centimetres by 30.48 for feet',
   metadesc='Feet and inches to cm converter: 5 ft 10 in = 177.8 cm. Type your height in feet and inches and get cm and metres. Free, no sign-up.',
   faqs_extra=[("How tall is 6 ft 2 in in cm?","6 ft 2 in is %s cm." % f(6*30.48+2*2.54,1)),("How tall is 5 ft 7 in in cm?","5 ft 7 in is %s cm." % f(5*30.48+7*2.54,1))]),
 'feet-to-meters': dict(seo='Feet to Metres – 1 Foot = 0.3048 m',
   compound=dict(kind='sum', title='Feet and inches to metres', fields=[('Feet',30.48,6),('Inches',2.54,0)], outs=[('m',100,3),('cm',1,1)])),
 'cm-to-inches': dict(seo='Cm to Inches – 1 cm = 0.394 in',
   compound=dict(kind='split', title='Cm to feet and inches', field=('Centimetres',1,170), big=('ft',30.48), small=('in',2.54), ratio=12)),
 'uk-gallons-to-litres': dict(seo='UK Gallons to Litres – 1 UK Gallon = 4.546 L', metadesc='UK gallons to litres converter: 1 UK (imperial) gallon = 4.54609 litres. Not the same as a US gallon. Free, no sign-up, works in your browser.'),
 'litres-to-uk-gallons': dict(seo='Litres to UK Gallons – 1 Litre = 0.22 UK Gal', metadesc='Litres to UK gallons converter: 1 litre = 0.21997 UK (imperial) gallons. Free, no sign-up, works in your browser.'),
 'us-gallons-to-uk-gallons': dict(seo='US Gallons to UK Gallons – 1 US Gal = 0.833 UK Gal', metadesc='US gallons to UK gallons converter: 1 US gallon = 0.83267 UK (imperial) gallons. Free, no sign-up, works in your browser.'),
 'uk-pints-to-ml': dict(seo='UK Pints to ml – 1 UK Pint = 568 ml', metadesc='UK pints to ml converter: 1 UK (imperial) pint = 568.26 ml. Free, no sign-up, works in your browser.'),
 'metric-cups-to-ml': dict(seo='Metric Cups to ml – 1 Cup = 250 ml', metadesc='Metric cups to ml converter: 1 metric cup = 250 ml (a US cup is 236.59 ml). Free, no sign-up, works in your browser.'),
})
