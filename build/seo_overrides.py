"""Per-page SEO overrides for the single-conversion pages.
Used by build/gen_conversions.py. Keys: seo (title tag), metadesc, extra_html."""

US_GAL = 3.785411784
UK_GAL = 4.54609


def _gallons_extra():
    rows = ''.join(
        '<tr><td>%s</td><td>%.2f L</td><td>%.2f L</td></tr>' % (g, g * US_GAL, g * UK_GAL)
        for g in (1, 2, 5, 10, 15, 20, 25, 50))
    return '''      <div class="glass content-card">
        <h2>US gallon vs UK gallon: which one do you need?</h2>
        <p>Litres (British spelling) and liters (US spelling) are the same unit. The gallon is the part that changes. The US liquid gallon is 3.7854 liters. The UK (imperial) gallon is 4.5461 liters, which is about 20 percent bigger. The converter above uses the US gallon.</p>
        <table class="quick-table">
          <thead><tr><th>Gallons</th><th>US gallons in liters</th><th>UK gallons in liters</th></tr></thead>
          <tbody>%s</tbody>
        </table>
        <p><strong>Which one to use:</strong> use the US gallon for American fuel, milk, paint and water figures. Use the UK gallon for miles per gallon in UK cars and for older British recipes and tank sizes. For example, a car rated 40 mpg (UK) is about 33.3 mpg (US).</p>
        <p><strong>Quick estimate:</strong> multiply US gallons by 3.8 to get liters in your head. A 12 gallon (US) fuel tank holds about 45.4 liters. There is also a US dry gallon of 4.4049 liters, used for grain and produce, but it is rarely needed.</p>
      </div>

''' % rows


ST_KG = 6.35029318


def _stone_extra():
    rows = ''.join(
        '<tr><td>%d st</td><td>%d lb</td><td>%.1f kg</td></tr>' % (st, st * 14, st * ST_KG)
        for st in range(6, 26))
    return '''      <div class="glass content-card">
        <h2>Body weight chart: 6 to 25 stone in kg and pounds</h2>
        <p>The stone is a British and Irish unit of body weight. One stone is exactly 14 pounds, which is 6.35 kg. People in the UK and Ireland usually give their weight in stones and pounds, for example "10 stone 7". The US uses pounds only, and most other countries use kilograms.</p>
        <table class="quick-table">
          <thead><tr><th>Stone</th><th>Pounds</th><th>Kilograms</th></tr></thead>
          <tbody>%s</tbody>
        </table>
        <p><strong>Stones and pounds to kg:</strong> change the stone to pounds first (stone x 14), add the extra pounds, then multiply by 0.4536. For example, 10 st 7 lb is 147 lb, which is 66.7 kg. To go back, divide the kilograms by 6.35 to get stones.</p>
        <p><strong>Quick estimate:</strong> kilograms are roughly stone x 6.35. So 12 stone is about 76 kg. The stone is a weight unit only, so it is not used for height or for liquids.</p>
      </div>

''' % rows


OZ_G = 28.349523125
TROY_G = 31.1034768


def _ounces_extra():
    rows = ''.join('<tr><td>%s oz</td><td>%.2f g</td><td>%.2f g</td></tr>' % (o, o * OZ_G, o * TROY_G)
                   for o in (0.25, 0.5, 1, 2, 3, 4, 5, 8, 10, 12, 16, 20, 32, 50))
    return '''      <div class="glass content-card">
        <h2>Ounces to grams chart: standard ounce vs troy ounce</h2>
        <p>There are two ounces you may need. The standard (avoirdupois) ounce is 28.35 grams and is used for food, post and everyday goods. The troy ounce is 31.10 grams and is used for gold, silver and other precious metals. The converter above uses the standard ounce.</p>
        <table class="quick-table">
          <thead><tr><th>Ounces</th><th>Standard ounce in grams</th><th>Troy ounce in grams</th></tr></thead>
          <tbody>%s</tbody>
        </table>
        <p><strong>Cooking:</strong> recipes often round 1 oz to 28 g or 30 g. 8 oz is about 227 g, and 16 oz (1 pound) is 453.59 g.</p>
        <p><strong>Gold and silver:</strong> prices are quoted per troy ounce. One troy ounce is 31.1035 grams, which is about 2.67 tola (1 tola is 11.6638 g). Use the tola converters on this site for local gold weights.</p>
        <p><strong>Fluid ounces are different:</strong> a fluid ounce measures volume, not weight, so it cannot be converted to grams without knowing the liquid. For water, 1 US fluid ounce weighs about 29.6 g.</p>
      </div>

''' % rows


def _kmh_extra():
    r1 = ''.join('<tr><td>%d km/h</td><td>%.1f mph</td></tr>' % (k, k * 0.621371)
                 for k in (10, 20, 30, 40, 50, 60, 70, 80, 90, 100, 110, 120, 130, 140, 160))
    r2 = ''.join('<tr><td>%d mph</td><td>%.1f km/h</td></tr>' % (m, m * 1.609344)
                 for m in (20, 25, 30, 35, 40, 45, 55, 60, 65, 70, 75, 80))
    return '''      <div class="glass content-card">
        <h2>Speed limit chart: km/h to mph</h2>
        <table class="quick-table">
          <thead><tr><th>Kilometres per hour</th><th>Miles per hour</th></tr></thead>
          <tbody>%s</tbody>
        </table>
        <p>A quick way to estimate: multiply km/h by 0.6 and add a little. For example 100 km/h is about 62 mph. To go the other way, multiply mph by 1.6, so 60 mph is about 97 km/h.</p>
      </div>

      <div class="glass content-card">
        <h2>Common US speed limits in km/h</h2>
        <p>The US, the UK and a few other countries show speed limits in miles per hour. Here is what typical signs mean in km/h:</p>
        <table class="quick-table">
          <thead><tr><th>Miles per hour</th><th>Kilometres per hour</th></tr></thead>
          <tbody>%s</tbody>
        </table>
        <p>If you are driving a car with a km/h speedometer in a country that uses mph, check the small inner mph scale on the dial or switch the display unit in the car settings.</p>
      </div>

''' % (r1, r2)


def _cm_extra():
    rows = ''
    for cm in range(140, 205, 5):
        inch = cm / 2.54
        ft = int(inch // 12)
        rem = round(inch - ft * 12, 1)
        if rem >= 12:
            ft += 1
            rem = 0.0
        rows += '<tr><td>%d cm</td><td>%.1f in</td><td>%d ft %s in</td></tr>' % (cm, inch, ft, ('%.1f' % rem).rstrip('0').rstrip('.'))
    return '''      <div class="glass content-card">
        <h2>Height chart: cm to inches and feet</h2>
        <p>Height is usually given in centimetres in most countries and in feet and inches in the US and UK. One inch is exactly 2.54 cm, and one foot is 12 inches (30.48 cm).</p>
        <table class="quick-table">
          <thead><tr><th>Centimetres</th><th>Inches</th><th>Feet and inches</th></tr></thead>
          <tbody>%s</tbody>
        </table>
        <p><strong>How to convert height:</strong> divide the centimetres by 2.54 to get inches, then divide by 12 for feet. The leftover inches are the second number. For example, 175 cm is 68.9 inches, which is 5 ft 8.9 in (about 5 ft 9 in).</p>
        <p><strong>Quick estimate:</strong> divide centimetres by 2.5. So 50 cm is about 20 inches. For small sizes such as screens, tyres or paper, inches are written with a quote mark, for example 6.5".</p>
      </div>

''' % rows


TOLA_G = 11.6638
OZ_G2 = 28.349523125
TROY_G2 = 31.1034768


def _tola_extra():
    rows = ''.join('<tr><td>%s tola</td><td>%.2f g</td><td>%.3f oz</td><td>%.3f troy oz</td></tr>'
                   % (t, t * TOLA_G, t * TOLA_G / OZ_G2, t * TOLA_G / TROY_G2)
                   for t in (0.5, 1, 2, 5, 10, 20, 50, 100))
    return '''      <div class="glass content-card">
        <h2>Tola weight chart: grams, ounces and troy ounces</h2>
        <p>Gold and silver in Pakistan and India are sold by the tola. One tola is 11.6638 grams. In ounces that is 0.4114 standard ounces, or 0.375 troy ounces. International gold prices are quoted per troy ounce, so the troy column is the one to use when you compare a local rate with the world price.</p>
        <table class="quick-table">
          <thead><tr><th>Tola</th><th>Grams</th><th>Standard ounces</th><th>Troy ounces</th></tr></thead>
          <tbody>%s</tbody>
        </table>
        <p><strong>Standard vs troy ounce:</strong> the standard (avoirdupois) ounce is 28.35 g and the troy ounce is 31.10 g. The converter above uses the standard ounce. One troy ounce is about 2.67 tola.</p>
        <p><strong>Gold bars and jewellery:</strong> a 10 tola bar weighs 116.64 g, which is 3.75 troy ounces. These weights are for the piece, not the pure gold in it. For example, 22 karat gold is about 91.7 percent pure, so a 10 tola piece of 22 karat gold holds about 106.9 g of pure gold.</p>
      </div>

''' % rows


SEER_KG = 0.9331
MAUND_KG = 37.3242


def _seer_extra():
    rows = ''.join('<tr><td>%s seer</td><td>%.2f kg</td><td>%.2f lb</td></tr>' % (x, x * SEER_KG, x * SEER_KG * 2.20462262)
                   for x in (0.5, 1, 2, 5, 10, 20, 40, 50, 100))
    return '''      <div class="glass content-card">
        <h2>Seer and maund weight chart in kg and pounds</h2>
        <p>The seer and the maund are traditional weights still used in Pakistani and Indian markets for flour, rice, sugar, wheat and other grains. One seer is about 0.9331 kg (933 grams), and one maund is 40 seers, which is 37.32 kg.</p>
        <table class="quick-table">
          <thead><tr><th>Seer</th><th>Kilograms</th><th>Pounds</th></tr></thead>
          <tbody>%s</tbody>
        </table>
        <p><strong>Quick estimate:</strong> a seer is a little less than 1 kg, about 7 percent less. So 10 seers is about 9.3 kg, and 40 seers (1 maund) is about 37.3 kg.</p>
        <p><strong>Buying in bulk:</strong> shops sometimes round a seer to a nearby weight, so on a large purchase ask for the exact weight in kilograms. To go from maund to kg, multiply by 37.3242. To go from kg to maund, divide by 37.3242.</p>
      </div>

''' % rows


def _cups_extra():
    from fractions import Fraction
    labels = [('1/4', 0.25), ('1/3', 1 / 3.0), ('1/2', 0.5), ('2/3', 2 / 3.0), ('3/4', 0.75), ('1', 1), ('1 1/2', 1.5), ('2', 2), ('3', 3), ('4', 4), ('6', 6), ('8', 8)]
    rows = ''.join('<tr><td>%s cup</td><td>%.0f ml</td><td>%.0f ml</td><td>%.0f ml</td></tr>'
                   % (lab, v * 236.588, v * 250, v * 284.131) for lab, v in labels)
    return '''      <div class="glass content-card">
        <h2>Cups to ml chart: US cup, metric cup and UK cup</h2>
        <p>A cup is not the same size everywhere. The US cup is 236.6 ml. The metric cup used in Australia, New Zealand and many UK and Canadian recipes is 250 ml. The old UK (imperial) cup is 284.1 ml, which is half an imperial pint. The converter above uses the US cup.</p>
        <table class="quick-table">
          <thead><tr><th>Cups</th><th>US cup in ml</th><th>Metric cup in ml</th><th>UK cup in ml</th></tr></thead>
          <tbody>%s</tbody>
        </table>
        <p><strong>Which cup should I use?</strong> Use the US cup for American recipes and the metric cup for recipes from Australia, New Zealand or a metric cookbook. If a recipe does not say, the US cup is the safe default, and the difference is only about 6 percent.</p>
        <p><strong>Dry ingredients:</strong> ml measures volume, not weight. A cup of flour weighs less than a cup of sugar, so use a kitchen scale for baking when the recipe gives grams. Spoon measures also differ: a US tablespoon is 14.8 ml and a metric tablespoon is 15 ml.</p>
      </div>

''' % rows


def _tbl(head, rows):
    return '<table class="quick-table"><thead><tr>%s</tr></thead><tbody>%s</tbody></table>' % (
        ''.join('<th>%s</th>' % h for h in head), ''.join('<tr>%s</tr>' % ''.join('<td>%s</td>' % c for c in r) for r in rows))


def _mph_extra():
    t1 = _tbl(['Miles per hour', 'Kilometres per hour', 'Metres per second', 'Knots'],
              [[m, '%.1f km/h' % (m * 1.609344), '%.1f m/s' % (m * 0.44704), '%.1f kn' % (m * 0.868976)]
               for m in (5, 10, 15, 20, 25, 30, 35, 40, 45, 50, 55, 60, 65, 70, 75, 80, 90, 100)])
    return """      <div class="glass content-card">
        <h2>Mph to km/h chart: 5 to 100 mph</h2>
        <p>One mile per hour is exactly 1.609344 km/h. The US and the UK show road speed limits in mph. Most other countries use km/h. Metres per second and knots are included for physics and sailing questions.</p>
        %s
        <p><strong>Quick estimate:</strong> multiply mph by 1.6. So 60 mph is about 96 km/h and 70 mph is about 112 km/h. For a closer figure, add half of mph and then add a tenth: 50 mph is 50 + 25 + 5 = 80 km/h (exact: 80.5).</p>
        <p><strong>Driving abroad:</strong> a US sign of 65 mph is about 105 km/h. A UK motorway limit of 70 mph is about 113 km/h. A speed of 100 km/h is about 62 mph.</p>
      </div>

""" % t1


def _ml_extra():
    rows = [[ml, '%.2f fl oz' % (ml / 29.5735295625), '%.2f fl oz' % (ml / 28.4130625), note] for ml, note in
            ((5, '1 teaspoon'), (15, '1 tablespoon'), (30, 'US label ounce'), (50, ''), (100, ''), (150, ''), (200, ''),
             (250, 'metric cup'), (330, 'soft drink can'), (355, 'US 12 oz can'), (500, 'bottle'), (750, 'wine bottle'), (1000, '1 litre'))]
    return """      <div class="glass content-card">
        <h2>Ml to ounces chart: US and UK fluid ounces</h2>
        <p>There are two fluid ounces. The US fluid ounce is 29.5735 ml. The UK (imperial) fluid ounce is 28.4131 ml. The converter above uses the US fluid ounce. A fluid ounce measures volume, so it is not the same as an ounce of weight.</p>
        %s
        <p><strong>Quick estimate:</strong> divide ml by 30 to get US fluid ounces. So 250 ml is about 8.3 fl oz and 500 ml is about 16.9 fl oz. Nutrition labels in the US round one fluid ounce to 30 ml.</p>
        <p><strong>Which one to use:</strong> use the US fluid ounce for American drinks, recipes and labels. Use the UK fluid ounce for British recipes and pub measures. The difference is about 4 percent.</p>
      </div>

""" % _tbl(['Millilitres', 'US fluid ounces', 'UK fluid ounces', 'Common size'], rows)


def _l_extra():
    r1 = [[l, '%.2f gal' % (l * 0.264172052), '%.2f gal' % (l * 0.219969248)] for l in (1, 2, 5, 10, 15, 20, 25, 30, 40, 50, 60, 75, 100)]
    r2 = [[x, '%.1f mpg' % (235.214583 / x), '%.1f mpg' % (282.480936 / x)] for x in (4, 5, 6, 7, 8, 9, 10, 12, 15)]
    return """      <div class="glass content-card">
        <h2>Litres to gallons chart: US and UK gallons</h2>
        <p>One litre is 0.2642 US gallons or 0.2200 UK (imperial) gallons. The converter above uses the US gallon. The UK gallon is about 20 percent bigger, so the same number of litres gives fewer UK gallons.</p>
        %s
        <p><strong>Quick estimate:</strong> divide litres by 3.8 for US gallons. So a 50 litre tank holds about 13.2 US gallons. For UK gallons, divide litres by 4.5.</p>
      </div>

      <div class="glass content-card">
        <h2>Litres per 100 km to miles per gallon</h2>
        <p>Fuel use is often given in litres per 100 km. This table turns it into miles per gallon.</p>
        %s
        <p>The formulas are 235.21 divided by L/100km for US mpg, and 282.48 divided by L/100km for UK mpg.</p>
      </div>

""" % (_tbl(['Litres', 'US gallons', 'UK gallons'], r1), _tbl(['L/100 km', 'US mpg', 'UK mpg'], r2))


def _acre_extra():
    rows = [[a, '%.4f ha' % (a * 0.40468564224), '{:,.0f} m&sup2;'.format(a * 4046.8564224), '%s' % ('%g' % (a * 160)), '%s' % ('%g' % (a * 8))]
            for a in (0.25, 0.5, 1, 2, 2.5, 5, 10, 20, 25, 50, 100)]
    return """      <div class="glass content-card">
        <h2>Acres to hectares chart, with square metres, marla and kanal</h2>
        <p>One acre is 0.4047 hectares, or 4,046.86 square metres. One hectare is 2.4711 acres. Land in Pakistan is often sold in marla and kanal, so those are included. This uses 1 marla = 272.25 square feet, which gives 1 acre = 160 marla = 8 kanal.</p>
        %s
        <p><strong>Quick estimate:</strong> multiply acres by 0.4 to get hectares, or divide hectares by 0.4 to get acres. So 10 acres is about 4 hectares (exact: 4.05). A hectare is a 100 m x 100 m square.</p>
        <p><strong>Check the local marla:</strong> the size of a marla can differ between areas and in government records, so confirm it in the land papers before a purchase.</p>
      </div>

""" % _tbl(['Acres', 'Hectares', 'Square metres', 'Marla', 'Kanal'], rows)


def _ft_extra():
    rows = []
    for ft in range(4, 8):
        for inch in (0, 3, 6, 9):
            if ft == 4 and inch < 6 or (ft == 7 and inch > 0):
                continue
            tot = ft * 12 + inch
            rows.append(["%d ft %d in" % (ft, inch), '%d in' % tot, '%.1f cm' % (tot * 2.54)])
    r2 = [[f, '%d in' % (f * 12), '%.2f m' % (f * 0.3048)] for f in (1, 2, 3, 4, 5, 6, 8, 10, 12, 15, 20)]
    return """      <div class="glass content-card">
        <h2>Feet and inches height chart</h2>
        <p>There are 12 inches in 1 foot. To change feet into inches, multiply by 12. To change a height like 5 ft 8 in into inches, multiply the feet by 12 and add the inches: 5 x 12 + 8 = 68 inches. That is 172.7 cm.</p>
        %s
        <p><strong>Inches to feet:</strong> divide by 12. The whole number is the feet and the remainder is the inches. So 70 inches is 5 ft 10 in.</p>
      </div>

      <div class="glass content-card">
        <h2>Whole feet in inches and metres</h2>
        %s
        <p>One foot is exactly 0.3048 metres, or 30.48 cm. One yard is 3 feet, which is 36 inches.</p>
      </div>

""" % (_tbl(['Height', 'Total inches', 'Centimetres'], rows), _tbl(['Feet', 'Inches', 'Metres'], r2))


def _g_extra():
    rows = [[g, '%.2f oz' % (g / 28.349523125), '%.2f troy oz' % (g / 31.1034768), '%.2f lb' % (g / 453.59237)]
            for g in (1, 5, 10, 25, 50, 100, 125, 150, 200, 250, 454, 500, 750, 1000)]
    return """      <div class="glass content-card">
        <h2>Grams to ounces chart: standard ounce, troy ounce and pounds</h2>
        <p>One ounce is 28.35 grams, so one gram is 0.0353 ounces. The troy ounce used for gold and silver is 31.10 grams. The converter above uses the standard ounce. There are 16 ounces in a pound, and one pound is 453.59 grams.</p>
        %s
        <p><strong>Quick estimate:</strong> divide grams by 28 to get ounces. So 100 g is about 3.5 oz and 250 g is about 8.8 oz. A kilogram is about 35.3 oz, or 2.2 pounds.</p>
        <p><strong>Baking tip:</strong> grams are more exact than ounces, so many recipes list grams. Round to the nearest quarter ounce only when the recipe is forgiving.</p>
      </div>

""" % _tbl(['Grams', 'Ounces', 'Troy ounces', 'Pounds'], rows)


def _gold_extra():
    import math
    def tm(g):
        t = g / 11.6638
        w = int(t)
        m = round((t - w) * 12, 1)
        if m >= 12:
            w += 1
            m = 0
        return '%d tola %s masha' % (w, ('%g' % m)) if w else '%s masha' % ('%g' % m)
    rows = [[g, '%.3f' % (g / 11.6638), tm(g)] for g in (1, 2, 5, 8, 10, 12, 15, 20, 25, 30, 35, 40, 50, 60, 70, 80, 100, 250, 500, 1000)]
    r2 = [[t, '%.2f g' % (t * 11.6638), '%.3f oz' % (t * 11.6638 / 28.349523125), '%.3f troy oz' % (t * 11.6638 / 31.1034768)]
          for t in (0.5, 1, 2, 2.5, 5, 10, 20, 50)]
    return """      <div class="glass content-card">
        <h2>Grams to tola chart for gold</h2>
        <p>Gold in Pakistan and India is sold by the tola. One tola is 11.6638 grams, and there are 12 masha in a tola. So 20 grams of gold is 1.715 tola. This chart covers the weights people ask about most. It converts weight only. The price depends on the gold rate that day and on the purity.</p>
        %s
        <p><strong>Quick estimate:</strong> divide grams by 11.66. For example 35 grams is about 3 tola, and 100 grams is about 8.6 tola.</p>
      </div>

      <div class="glass content-card">
        <h2>Tola to grams and ounces</h2>
        %s
        <p>Shops sometimes round a tola to 11.66 or 11.664 grams, so a small difference on the bill can be normal. Check the weight on the shop scale.</p>
      </div>

""" % (_tbl(['Grams', 'Tola', 'Tola and masha'], rows), _tbl(['Tola', 'Grams', 'Ounces', 'Troy ounces'], r2))


def _kgst_extra():
    from conv_pk import kg_to_stlb
    rows = [[kg, '%.1f lb' % (kg / 0.45359237), kg_to_stlb(kg)] for kg in (30, 40, 45, 50, 55, 60, 65, 70, 75, 80, 85, 90, 95, 100, 110, 120, 130, 150)]
    return """      <div class="glass content-card">
        <h2>Kg to stones and pounds chart</h2>
        <p>In the UK and Ireland, body weight is given in stones and pounds, for example "11 st 7 lb". One stone is 14 pounds, which is 6.35 kg. Use this chart for a quick answer, or the box above for any weight.</p>
        %s
        <p><strong>To do it by hand:</strong> divide the kilograms by 6.35 to get stones. Take the part after the decimal point and multiply it by 14 to get the pounds.</p>
      </div>

""" % _tbl(['Kilograms', 'Pounds', 'Stones and pounds'], rows)


OVERRIDES = {
    'gallons-to-liters': dict(
        seo='Gallons to Liters (US vs UK Gallon) + Chart',
        metadesc='Convert gallons to liters with US and UK gallon results side by side. 1 US gallon = 3.785 L, 1 UK gallon = 4.546 L. Charts included. Free.',
        extra_html=_gallons_extra(),
    ),
    'stone-to-kg': dict(
        full=(1, 100),
        seo='Stone to Kg &amp; Lbs Converter + Body Weight Chart',
        metadesc='Convert stone to kg and pounds instantly. 1 stone = 6.35 kg = 14 lb. Includes a body weight chart from 6 to 25 stone. Free.',
        extra_html=_stone_extra(),
    ),
    'ounces-to-grams': dict(
        seo='Ounces to Grams + Troy Ounce Chart (oz to g)',
        metadesc='Convert ounces to grams instantly. 1 oz = 28.35 g, 1 troy ounce = 31.10 g. Charts for cooking, gold and silver. Free, no sign-up.',
        extra_html=_ounces_extra(),
    ),
    'kmh-to-mph': dict(
        seo='km/h to mph + Speed Limit Chart (10-160 km/h)',
        metadesc='Convert km/h to mph instantly. 100 km/h = 62.1 mph. Includes a speed limit chart and common US mph limits in km/h. Free.',
        extra_html=_kmh_extra(),
    ),
    'cm-to-inches': dict(
        seo='Cm to Inches + Height Chart in Feet & Inches',
        metadesc='Convert cm to inches instantly. 1 inch = 2.54 cm. Includes a height chart from 140 to 200 cm in inches, feet and inches. Free.',
        extra_html=_cm_extra(),
    ),
    'tola-to-ounces': dict(
        seo='Tola to Ounces &amp; Troy Oz + Gold Weight Chart',
        metadesc='Convert tola to ounces instantly. 1 tola = 11.66 g = 0.411 oz = 0.375 troy oz. Gold weight chart for 10 tola bars. Free.',
        extra_html=_tola_extra(),
    ),
    'seer-to-kg': dict(
        seo='Seer to Kg + Maund Weight Chart (Pakistan)',
        metadesc='Convert seer to kg instantly. 1 seer = 0.9331 kg and 1 maund = 40 seers = 37.32 kg. Weight chart in kg and pounds. Free.',
        extra_html=_seer_extra(),
    ),
    'mph-to-kmh': dict(
        seo='Mph to Km/h + Speed Chart (5-100 mph)',
        metadesc='Convert mph to km/h instantly. 60 mph = 96.6 km/h, 70 mph = 112.7 km/h. Chart from 5 to 100 mph with m/s and knots. Free.',
        extra_html=_mph_extra(),
    ),
    'ml-to-ounces': dict(
        seo='Ml to Ounces: US and UK Fluid Oz Chart',
        metadesc='Convert ml to fluid ounces. 1 US fl oz = 29.57 ml, 1 UK fl oz = 28.41 ml. Chart for 250 ml, 330 ml, 500 ml and more. Free.',
        extra_html=_ml_extra(),
    ),
    'liters-to-gallons': dict(
        seo='Litres to Gallons (US &amp; UK) + L/100km to MPG Chart',
        metadesc='Convert litres to gallons. 1 litre = 0.2642 US gallons = 0.2200 UK gallons. Chart plus L/100km to mpg table. Free.',
        extra_html=_l_extra(),
    ),
    'acres-to-hectares': dict(
        seo='Acres to Hectares + Marla &amp; Kanal Chart',
        metadesc='Convert acres to hectares. 1 acre = 0.4047 ha = 4,047 m2 = 160 marla. Chart with square metres, marla and kanal. Free.',
        extra_html=_acre_extra(),
    ),
    'feet-to-inches': dict(
        seo='Feet to Inches + Height Chart (ft in to cm)',
        metadesc='Convert feet to inches. 1 foot = 12 inches. 5 ft 8 in = 68 in = 172.7 cm. Height chart and whole feet in metres. Free.',
        extra_html=_ft_extra(),
    ),
    'grams-to-ounces': dict(
        seo='Grams to Ounces + Troy Oz &amp; Pounds Chart',
        metadesc='Convert grams to ounces. 1 g = 0.0353 oz, 100 g = 3.53 oz, 1 kg = 35.27 oz. Chart with troy ounces and pounds. Free.',
        extra_html=_g_extra(),
    ),
    'grams-to-tola': dict(
        seo='Grams to Tola + Gold Weight Chart (20 g, 50 g, 100 g)',
        metadesc='Convert grams to tola. 1 tola = 11.6638 g, so 20 g = 1.715 tola. Gold weight chart for 1 to 1000 grams, with tola and masha. Free.',
        extra_html=_gold_extra(),
    ),
    'kg-to-stone': dict(
        seo='Kg to Stone and Pounds + Chart (70 kg = 11 st 0.3 lb)',
        extra_html=_kgst_extra(),
    ),
    'cups-to-ml': dict(
        seo='Cups to ml: US, UK & Metric Cup Chart',
        metadesc='Convert cups to ml. 1 US cup = 236.6 ml, 1 metric cup = 250 ml, 1 UK cup = 284.1 ml. Baking chart for all three. Free.',
        extra_html=_cups_extra(),
    ),
}


# New South Asia pages: add "+ Chart" to the title tag.
for _slug, _t in [('seer-to-pounds', 'Seer to Pounds'), ('maund-to-pounds', 'Maund to Pounds'), ('kg-to-seer', 'Kg to Seer'),
                  ('kg-to-maund', 'Kg to Maund'), ('kg-to-tola', 'Kg to Tola'), ('grams-to-tola', 'Grams to Tola'),
                  ('tola-to-kg', 'Tola to Kg'), ('seer-to-grams', 'Seer to Grams'), ('square-feet-to-marla', 'Square Feet to Marla'),
                  ('marla-to-kanal', 'Marla to Kanal'), ('kanal-to-square-meters', 'Kanal to Square Metres'),
                  ('square-feet-to-square-meters', 'Square Feet to Square Metres'), ('acre-to-marla', 'Acre to Marla')]:
    OVERRIDES.setdefault(_slug, {}).setdefault('seo', _t + ' Converter + Chart')
