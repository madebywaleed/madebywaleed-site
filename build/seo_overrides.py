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


OVERRIDES = {
    'gallons-to-liters': dict(
        seo='Gallons to Liters (US vs UK Gallon) + Chart',
        metadesc='Convert gallons to liters with US and UK gallon results side by side. 1 US gallon = 3.785 L, 1 UK gallon = 4.546 L. Charts included. Free.',
        extra_html=_gallons_extra(),
    ),
}
