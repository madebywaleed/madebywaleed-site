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


OVERRIDES = {
    'gallons-to-liters': dict(
        seo='Gallons to Liters (US vs UK Gallon) + Chart',
        metadesc='Convert gallons to liters with US and UK gallon results side by side. 1 US gallon = 3.785 L, 1 UK gallon = 4.546 L. Charts included. Free.',
        extra_html=_gallons_extra(),
    ),
    'stone-to-kg': dict(
        full=(1, 100),
        seo='Stone to Kg & Lbs Converter + Body Weight Chart',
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
}
