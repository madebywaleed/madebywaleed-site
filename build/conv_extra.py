"""Extra single-conversion pages (global + South Asia). Imported by gen_conversions.py."""
# factor to the group's base unit (must match converter.js)
FACTORS = {
 'Foot (ft)':0.3048,'Metre (m)':1,'Yard (yd)':0.9144,
 'Ounce (oz)':0.028349523125,'Stone (st)':6.35029318,'Tonne (t)':1000,
 'Litre (l)':1,'UK gallon':4.54609,'UK pint':0.56826125,'Metric cup':0.25,'US gallon':3.785411784,'US cup':0.2365882365,'US tablespoon':0.01478676478,
 'Millilitre (ml)':0.001,'US fluid ounce':0.0295735296,
 'Acre':4046.8564224,'Hectare':10000,'Square metre (m²)':1,'Gaz (plot)':0.83612736,
 'Mile per hour':0.44704,'Kilometre per hour':1/3.6,'Hour':3600,'Minute':60,
}
# key: (singular, plural, short, description)
U = {
 'Foot (ft)':('foot','feet','ft','The foot is a unit of length used in the US and the UK for heights and short distances.'),
 'Metre (m)':('metre','metres','m','The metre is the base unit of length in the metric system.'),
 'Inch (in)':('inch','inches','in','The inch is used for everyday lengths in the US and the UK.'),
 'Centimetre (cm)':('centimetre','centimetres','cm','The centimetre is one hundredth of a metre.'),
 'Kilometre (km)':('kilometre','kilometres','km','The kilometre is used for road distances in most countries.'),
 'Mile (mi)':('mile','miles','mi','The mile is used for road distances in the US and the UK.'),
 'Yard (yd)':('yard','yards','yd','The yard is a unit of length equal to 3 feet.'),
 'Ounce (oz)':('ounce','ounces','oz','The ounce is a unit of weight used in the US and the UK for small amounts, such as food and jewellery.'),
 'Gram (g)':('gram','grams','g','The gram is a metric unit of weight, one thousandth of a kilogram.'),
 'Stone (st)':('stone','stone','st','The stone is a British unit of body weight equal to 14 pounds.'),
 'Pound (lb)':('pound','pounds','lb','The pound is a unit of weight used in the US and the UK. One pound is 0.4536 kilograms.'),
 'Kilogram (kg)':('kilogram','kilograms','kg','The kilogram is the base unit of weight in the metric system.'),
 'Tonne (t)':('ton (metric tonne)','tons','t','A metric ton (tonne) is 1,000 kilograms.'),
 'Tola':('tola','tola','tola','The tola is a traditional unit of weight in Pakistan, India and Bangladesh, used mostly for gold and silver.'),
 'Seer (South Asia)':('seer','seers','seer','The seer is a traditional South Asian unit of weight used for grain and groceries.'),
 'Maund (South Asia)':('maund','maunds','maund','The maund is a traditional South Asian unit of weight equal to 40 seers.'),
 'Litre (l)':('litre','litres','L','The litre is the metric unit of liquid volume.'),
 'US gallon':('gallon (US)','gallons','gal','The US gallon is the gallon used for fuel and liquids in the United States.'),
 'UK gallon':('gallon (UK)','gallons','UK gal','The UK (imperial) gallon is used in the UK and was long used in Canada and Australia. It is larger than the US gallon.'),
 'UK pint':('pint (UK)','pints','UK pint','The UK pint is 20 imperial fluid ounces and is used for milk and beer in the UK.'),
 'Metric cup':('metric cup','cups','cup','The metric cup is 250 millilitres and is used in the UK, Australia, New Zealand and Canada for cooking.'),
 'US cup':('cup (US)','cups','cup','The US cup is a cooking measure of about 236.6 millilitres.'),
 'US tablespoon':('tablespoon (US)','tablespoons','tbsp','The US tablespoon is a cooking measure of about 14.79 millilitres.'),
 'Millilitre (ml)':('millilitre','millilitres','ml','The millilitre is one thousandth of a litre.'),
 'US fluid ounce':('fluid ounce (US)','fluid ounces','fl oz','The US fluid ounce is a small unit of liquid volume used in the US.'),
 'Acre':('acre','acres','acre','The acre is a unit of land area used in Pakistan, India, the US and the UK. One acre is 43,560 square feet.'),
 'Hectare':('hectare','hectares','ha','The hectare is a metric unit of land area equal to 10,000 square metres.'),
 'Square foot':('square foot','square feet','sq ft','The square foot is the most common unit of floor and plot area in Pakistan, India and the US.'),
 'Square metre (m²)':('square metre','square metres','m²','The square metre is the metric unit of area.'),
 'Kanal':('kanal','kanal','kanal','The kanal is a unit of land area used in Pakistan and northern India. One kanal is 20 marla, or 5,445 square feet.'),
 'Marla':('marla','marla','marla','The marla is a unit of land area used in Pakistan and northern India. One marla is 272.25 square feet, though local usage can differ.'),
 'Gaz (plot)':('gaz (square yard)','gaz','gaz','The gaz is a traditional unit used for plot sizes in Pakistan, India and Bangladesh. As an area it is one square yard, which is 9 square feet.'),
 'Mile per hour':('mile per hour','miles per hour','mph','Miles per hour is the speed unit on roads in the US and the UK.'),
 'Kilometre per hour':('kilometre per hour','kilometres per hour','km/h','Kilometres per hour is the speed unit on roads in most countries.'),
 'Hour':('hour','hours','h','An hour is 60 minutes.'),
 'Minute':('minute','minutes','min','A minute is 60 seconds.'),
 'Celsius (°C)':('degree Celsius','degrees Celsius','°C','Celsius is used for temperature in most of the world.'),
 'Kelvin (K)':('kelvin','kelvin','K','Kelvin is the scientific temperature scale, where 0 K is absolute zero.'),
}
def sig(x):
    s = ('%.6g' % x)
    if 'e' in s: s = ('%.10f' % x).rstrip('0').rstrip('.')
    ip, _, fp = s.partition('.')
    return '{:,}'.format(int(ip)) + ('.' + fp if fp else '')

DEF = [1, 2, 5, 10, 20, 50, 100, 500]
# (slug, title, category, from, to, group, samples, rsamples, ex, extra_faq)
ROWS = [
 ('gaz-to-square-feet','Gaz to Square Feet','Area and land','Gaz (plot)','Square foot','land',[1,2,5,10,50,100,200,500],[9,18,45,90,450,900],(100,),("Is a gaz the same as a square yard?","As a land area, yes. One gaz (square yard) is 9 square feet. Plot sizes in Pakistan are often quoted in square yards or gaz.")),
 ('acre-to-kanal','Acre to Kanal','Area and land','Acre','Kanal','land',[0.25,0.5,1,2,5,10,20,50],[1,2,4,8,16,40],(2,),("How many marla are in an acre?","1 acre is about 160 marla (8 kanal), using the Pakistani kanal of 5,445 square feet.")),
 ('maund-to-seer','Maund to Seer','Weight and mass','Maund (South Asia)','Seer (South Asia)','weight',[0.5,1,2,5,10,20,50,100],[10,20,40,80,100,200,400],(5,),("How many kg is 1 maund?","1 maund is about 37.3242 kilograms, or 40 seers.")),
 ('tola-to-ounces','Tola to Ounces','Weight and mass','Tola','Ounce (oz)','weight',[0.5,1,2,5,10,20,50,100],[0.5,1,2,5,10,20,50],(10,),("How many tola are in a troy ounce of gold?","1 troy ounce of gold is 31.1035 grams, which is about 2.67 tola. This page uses the common (avoirdupois) ounce of 28.35 grams.")),
 ('acre-to-square-feet','Acre to Square Feet','Area and land','Acre','Square foot','land',[0.25,0.5,1,2,5,10,20,50],[1000,5445,10890,43560,100000,435600],(2,),("How many marla are in an acre?","1 acre is 43,560 square feet, which is about 160 marla (8 kanal) using the Pakistani marla of 272.25 square feet.")),
 ('marla-to-square-meters','Marla to Square Metres','Area and land','Marla','Square metre (m²)','land',[1,2,3,5,7,10,20,40],[25,50,100,250,500,1000],(5,),None),
 ('feet-to-meters','Feet to Metres','Length','Foot (ft)','Metre (m)','length',[1,2,3,5,6,10,50,100],[1,2,5,10,50,100,500],(6,),("How many metres is 6 feet?","6 feet is 1.8288 metres.")),
 ('meters-to-feet','Metres to Feet','Length','Metre (m)','Foot (ft)','length',[1,1.5,1.8,2,5,10,50,100],[1,3,6,10,50,100,500],(1.8,),None),
 ('cm-to-inches','Centimetres to Inches','Length','Centimetre (cm)','Inch (in)','length',[1,2.54,5,10,30,50,100,180],[1,2,5,10,12,24,36],(170,),("How do I convert height in cm to feet and inches?","Divide the centimetres by 30.48 to get feet. For example 170 cm is 5.58 feet, which is 5 feet 7 inches.")),
 ('km-to-miles','Kilometres to Miles','Length','Kilometre (km)','Mile (mi)','length',[1,5,10,21.1,42.195,50,100,500],[1,5,10,26.2,50,100,500],(10,),None),
 ('feet-to-inches','Feet to Inches','Length','Foot (ft)','Inch (in)','length',[1,2,3,5,6,10,50,100],[12,24,36,60,72,100,120],(5.5,),None),
 ('yards-to-meters','Yards to Metres','Length','Yard (yd)','Metre (m)','length',[1,2,5,10,50,100,200,500],[1,5,10,50,100,200,500],(100,),None),
 ('ounces-to-grams','Ounces to Grams','Weight and mass','Ounce (oz)','Gram (g)','weight',[0.5,1,2,4,8,12,16,32],[1,5,10,28,50,100,250,500],(8,),("How many grams are in a pound?","1 pound is 16 ounces, which is 453.59 grams.")),
 ('grams-to-ounces','Grams to Ounces','Weight and mass','Gram (g)','Ounce (oz)','weight',[1,5,10,28,50,100,250,500],[0.5,1,2,4,8,12,16],(100,),None),
 ('stone-to-kg','Stone to Kg','Weight and mass','Stone (st)','Kilogram (kg)','weight',[1,5,8,10,11,12,14,20],[10,25,50,60,70,80,100],(11,),("How do I convert stones and pounds to kg?","Convert the stone first (1 st = 6.35 kg), then add the pounds (1 lb = 0.4536 kg). For example 10 st 7 lb is 66.7 kg.")),
 ('tons-to-kg','Tons to Kg','Weight and mass','Tonne (t)','Kilogram (kg)','weight',[0.1,0.25,0.5,1,2,5,10,20],[100,500,1000,2500,5000,10000],(2.5,),("Is a US ton the same as a metric ton?","No. This page uses the metric ton (tonne) of 1,000 kg. The US (short) ton is 2,000 pounds, which is 907.18 kg, and the UK (long) ton is 1,016.05 kg.")),
 ('celsius-to-kelvin','Celsius to Kelvin','Temperature','Celsius (°C)','Kelvin (K)','temp',[-273.15,-40,0,20,25,37,100,1000],[0,100,273.15,293.15,300,373.15],(25,),("What is absolute zero?","Absolute zero is 0 K, which is −273.15 °C. Nothing can be colder.")),
 ('kelvin-to-celsius','Kelvin to Celsius','Temperature','Kelvin (K)','Celsius (°C)','temp',[0,100,273.15,293.15,300,310.15,373.15],[-273.15,-40,0,20,25,37,100],(300,),None),
 ('liters-to-gallons','Litres to Gallons','Volume and liquids','Litre (l)','US gallon','volume',[1,2,3.785,5,10,20,50,100],[1,2,5,10,15,20,50],(10,),("How many litres are in a UK gallon?","1 UK (imperial) gallon is 4.54609 litres. This page uses the US gallon of 3.7854 litres.")),
 ('gallons-to-liters','Gallons to Litres','Volume and liquids','US gallon','Litre (l)','volume',[1,2,5,10,15,20,50,100],[1,5,10,20,50,100],(10,),("Does this use the US or UK gallon?","This page uses the US gallon (3.7854 litres). The UK gallon is larger, at 4.54609 litres.")),
 ('cups-to-ml','Cups to ml','Volume and liquids','US cup','Millilitre (ml)','volume',[0.25,0.33,0.5,0.75,1,2,3,4],[50,100,125,200,250,500,1000],(1,),("How many ml is a metric cup?","A metric cup is 250 ml. This page uses the US cup of 236.59 ml, so the two differ by about 6 percent.")),
 ('tablespoons-to-ml','Tablespoons to ml','Volume and liquids','US tablespoon','Millilitre (ml)','volume',[0.5,1,2,3,4,5,8,16],[5,10,15,30,50,100,250],(2,),("How many ml is a metric tablespoon?","A metric tablespoon is 15 ml. This page uses the US tablespoon of 14.79 ml.")),
 ('ml-to-ounces','Millilitres to Ounces','Volume and liquids','Millilitre (ml)','US fluid ounce','volume',[5,10,30,50,100,250,500,1000],[1,2,4,8,12,16,32],(250,),("Is a fluid ounce the same as a weight ounce?","No. A fluid ounce measures volume and an ounce measures weight. For water they are close, but they differ for other liquids.")),
 ('acres-to-hectares','Acres to Hectares','Area and land','Acre','Hectare','land',[0.5,1,2,5,10,20,50,100],[0.5,1,2,5,10,20,50],(10,),None),
 ('square-meters-to-square-feet','Square Metres to Square Feet','Area and land','Square metre (m²)','Square foot','land',[1,5,10,20,50,100,200,500],[10,50,100,250,500,1000,5000],(100,),None),
 ('mph-to-kmh','Mph to km/h','Speed','Mile per hour','Kilometre per hour','speed',[5,10,20,30,40,60,70,100],[10,30,50,60,80,100,120],(60,),None),
 ('kmh-to-mph','km/h to Mph','Speed','Kilometre per hour','Mile per hour','speed',[10,30,50,60,80,100,120,200],[5,10,20,30,40,60,70],(100,),None),
 ('hours-to-minutes','Hours to Minutes','Time','Hour','Minute','time',[0.25,0.5,1,1.5,2,5,8,24],[15,30,45,60,90,120,480],(1.5,),None),

 ('kg-to-stone','Kg to Stone','Weight and mass','Kilogram (kg)','Stone (st)','weight',[1,5,10,50,60,70,80,100],[1,5,8,10,11,12,14],(70,),None),
 ('feet-inches-to-cm','Feet and Inches to Cm','Length','Foot (ft)','Centimetre (cm)','length',[4,5,5.5,6,6.5,7],[150,160,170,175,180,190],(5.5,),None),
 ('uk-gallons-to-litres','UK Gallons to Litres','Volume and liquids','UK gallon','Litre (l)','volume',[1,2,5,10,15,20,50,100],[5,10,20,50,100],(10,),("Is a UK gallon the same as a US gallon?","No. The UK (imperial) gallon is 4.54609 litres and the US gallon is 3.78541 litres, so the UK gallon is about 20 percent larger. Canada and Australia also used the imperial gallon before switching to litres.")),
 ('litres-to-uk-gallons','Litres to UK Gallons','Volume and liquids','Litre (l)','UK gallon','volume',[1,5,10,20,50,100,200],[1,2,5,10,20],(50,),None),
 ('us-gallons-to-uk-gallons','US Gallons to UK Gallons','Volume and liquids','US gallon','UK gallon','volume',[1,2,5,10,15,20,50,100],[1,2,5,10,20,50],(10,),None),
 ('uk-pints-to-ml','UK Pints to ml','Volume and liquids','UK pint','Millilitre (ml)','volume',[0.5,1,2,4,6,8,10],[250,500,568,1000,2000],(1,),("How many ml is a US pint?","A US pint is 473.18 ml. The UK pint on this page is 568.26 ml.")),
 ('metric-cups-to-ml','Metric Cups to ml','Volume and liquids','Metric cup','Millilitre (ml)','volume',[0.25,0.33,0.5,0.75,1,2,3,4],[125,250,500,750,1000],(1,),("Is a metric cup the same as a US cup?","No. A metric cup is 250 ml. A US cup is 236.59 ml. Recipes from the UK, Australia and New Zealand use the metric cup.")),
 ('seer-to-pounds','Seer to Pounds','Weight and mass','Seer (South Asia)','Pound (lb)','weight',[0.5,1,2,5,10,20,40,100],[1,2,5,10,20,50,100],(5,),("How many pounds is a maund?","1 maund is 40 seers, which is about 82.29 pounds (37.32 kg).")),
 ('maund-to-pounds','Maund to Pounds','Weight and mass','Maund (South Asia)','Pound (lb)','weight',[0.5,1,2,5,10,20,50,100],[50,100,200,500,1000],(5,),("How many pounds is half a maund?","Half a maund is 20 seers, which is about 41.15 pounds (18.66 kg).")),
 ('kg-to-seer','Kg to Seer','Weight and mass','Kilogram (kg)','Seer (South Asia)','weight',[1,2,5,10,20,50,100,500],[1,2,5,10,20,40],(10,),None),
 ('kg-to-maund','Kg to Maund','Weight and mass','Kilogram (kg)','Maund (South Asia)','weight',[10,25,50,100,250,500,1000],[1,2,5,10,25,50],(100,),("How many maunds are in a tonne?","1 tonne is 1,000 kilograms, which is about 26.79 maunds.")),
 ('kg-to-tola','Kg to Tola','Weight and mass','Kilogram (kg)','Tola','weight',[0.1,0.25,0.5,1,2,5,10],[1,5,10,20,50,100],(1,),("How many tola is 100 grams?","100 grams is about 8.57 tola.")),
 ('grams-to-tola','Grams to Tola','Weight and mass','Gram (g)','Tola','weight',[5,10,20,50,100,250,500,1000],[0.5,1,2,5,10,20,50],(100,),None),
 ('tola-to-kg','Tola to Kg','Weight and mass','Tola','Kilogram (kg)','weight',[1,2,5,10,20,50,100,500],[0.1,0.25,0.5,1,2,5],(10,),("How many kg is 100 tola?","100 tola is about 1.1664 kilograms.")),
 ('seer-to-grams','Seer to Grams','Weight and mass','Seer (South Asia)','Gram (g)','weight',[0.25,0.5,1,2,5,10,20,40],[100,250,500,1000,2000,5000],(2,),("How many grams is half a seer?","Half a seer is about 466.5 grams.")),
 ('square-feet-to-marla','Square Feet to Marla','Area and land','Square foot','Marla','land',[100,250,500,1000,1361,2723,5445,10890],[1,3,5,7,10,20],(2723,),("How many square feet is 1 marla?","On this page 1 marla is 272.25 square feet, the Pakistani standard where 20 marla make a kanal. Local marla sizes can differ, so confirm with your dealer or land office.")),
 ('marla-to-kanal','Marla to Kanal','Area and land','Marla','Kanal','land',[1,2,5,10,20,40,60,100],[1,2,3,4,5],(10,),("How many marla make a kanal?","20 marla make 1 kanal.")),
 ('kanal-to-square-meters','Kanal to Square Metres','Area and land','Kanal','Square metre (m²)','land',[0.5,1,2,4,5,8,10,20],[500,1000,2000,5000,10000],(1,),("How many square metres is 1 kanal?","1 kanal is about 505.86 square metres (5,445 square feet).")),
 ('square-feet-to-square-meters','Square Feet to Square Metres','Area and land','Square foot','Square metre (m²)','land',[1,10,50,100,250,500,1000,5000],[1,10,50,100,500,1000],(1000,),None),
 ('acre-to-marla','Acre to Marla','Area and land','Acre','Marla','land',[0.25,0.5,1,2,4,5,10,50],[8,16,40,80,160,320],(1,),("How many kanal is an acre?","1 acre is 8 kanal, which is 160 marla, using 272.25 square feet per marla.")),
]
GROUPS_NEW = {'volume':'Volume','speed':'Speed','time':'Time'}

def make_all(num, convf):
    out = []
    for slug, title, cat, fr, to, group, samples, rsamples, ex, extra in ROWS:
        a_s, a_p, a_sh, a_d = U[fr]; b_s, b_p, b_sh, b_d = U[to]
        if cat == 'Temperature':
            r1 = None
        else:
            r1 = FACTORS_ALL[fr] / FACTORS_ALL[to]
        one = convf({'cat':cat,'from':fr,'to':to}, 1)
        rule = '1 %s = %s %s' % (a_s, sig(one), b_p if one != 1 else b_s)
        if cat == 'Temperature':
            if fr.startswith('Celsius'):
                rule = 'K = °C + 273.15'; how = 'add 273.15 to the degrees Celsius'; back = 'subtract 273.15 from the kelvin value'
                desc = '0 °C is 273.15 K'
                about = 'Celsius is used for everyday temperature and Kelvin is used in science. The two scales have the same size of degree, but Kelvin starts at absolute zero. Water freezes at 0 °C (273.15 K) and boils at 100 °C (373.15 K).'
            else:
                rule = '°C = K − 273.15'; how = 'subtract 273.15 from the kelvin value'; back = 'add 273.15 to the degrees Celsius'
                desc = '273.15 K is 0 °C'
                about = 'Kelvin is used in science and Celsius for everyday temperature. The two scales have the same size of degree, but Kelvin starts at absolute zero. Water freezes at 273.15 K (0 °C) and boils at 373.15 K (100 °C).'
            faqs = [("How do I convert %s to %s?" % (title.split(' to ')[0].lower(), title.split(' to ')[1].lower()), "%s. For example %s %s = %s %s." % (how[0].upper() + how[1:], num(ex[0]), a_sh, num(convf({'cat':cat,'from':fr,'to':to}, ex[0])), b_sh))]
            if extra: faqs.append(extra)
            desc_ = desc; unit_pos = 'deg'
        else:
            how = 'multiply the %s by %s' % (a_p, sig(r1))
            back = 'divide the %s by %s' % (b_p, sig(r1))
            desc_ = '1 %s is %s %s' % (a_s, sig(r1), b_p if r1 != 1 else b_s)
            about = '%s %s One %s is %s %s.' % (a_d, b_d, a_s, sig(r1), b_p if r1 != 1 else b_s)
            exv = convf({'cat':cat,'from':fr,'to':to}, ex[0])
            faqs = [("How many %s are in 1 %s?" % (b_p, a_s), "1 %s is %s %s." % (a_s, sig(r1), b_p if r1 != 1 else b_s)),
                    ("How many %s are in 1 %s?" % (a_p, b_s), "1 %s is %s %s." % (b_s, sig(1 / r1), a_p if 1 / r1 != 1 else a_s)),
                    ("How do I convert %s to %s?" % (a_p, b_p), "%s. For example %s %s = %s %s." % (how[0].upper() + how[1:], num(ex[0]), a_sh, num(exv), b_sh))]
            if extra: faqs.append(extra)
            unit_pos = None
        d = dict(slug=slug, title=title, cat=cat, fs=a_sh, ts=b_sh, group=group, rule=rule, desc=desc_,
                 about=about, how=how, back=back, ex=ex, samples=samples, rsamples=rsamples, faqs=faqs)
        d['from'] = fr; d['to'] = to
        if unit_pos: d['unit_pos'] = unit_pos
        out.append(d)
    return out
FACTORS_ALL = {}
