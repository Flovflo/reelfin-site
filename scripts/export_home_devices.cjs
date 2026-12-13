// Optional offline export. Use the licensed Apple PNGs only in finished ReelFin mockups.
// node scripts/export_home_devices.cjs <iPhone 18 volume> <iPhone Duo volume> <app .artifacts>
const assert = require('node:assert/strict');
const path = require('node:path');
const sharp = require('sharp');

const [iphone, duo, captures] = process.argv.slice(2);
const output = path.join(__dirname, '../assets/media/home');
const pro = 'PNG/iPhone 18 Pro Max/iPhone 18 Pro Max - Silver - ';

async function render(name, artwork, [left, top, right, bottom], widths, source) {
  const {data: frame, info: {width, height}} =
    await sharp(artwork).ensureAlpha().raw().toBuffer({resolveWithObject: true});
  for (const [lang, locale] of [['fr', 'fr-FR'], ['en', 'en-US']]) {
    const {data, info: screen} = await sharp(source(lang, locale))
      .autoOrient().ensureAlpha().raw().toBuffer({resolveWithObject: true});
    // Native capture, including status bar. Never stretch it or paint over the camera.
    assert.equal(screen.width, width - left - right);
    assert.equal(screen.height, height - top - bottom);
    // Clip the corners outside the housing. The original PNG supplies the
    // antialiased inner edge, cutouts, buttons and hinge over the screen.
    for (let y = 0; y < screen.height; y++) {
      const row = (y + top) * width;
      for (const side of [1, -1]) {
        let x = side === 1 ? 0 : width - 1;
        while (frame[4 * (row + x) + 3] !== 255) {
          assert(x >= 0 && x < width, 'Missing opaque device rim');
          if (x >= left && x < left + screen.width)
            data[4 * (y * screen.width + x - left) + 3] = 0;
          x += side;
        }
      }
    }
    const composite = await sharp({create: {width, height, channels: 4, background: '#0000'}})
      .composite([{input: data, raw: screen, left, top}, {input: frame, raw: {width, height, channels: 4}}])
      .raw().toBuffer();
    for (const size of widths) {
      const file = name + '-' + lang + '-' + size + '.webp';
      const result = await sharp(composite, {raw: {width, height, channels: 4}})
        .resize(size).webp({quality: 90, smartSubsample: true, effort: 5}).toFile(path.join(output, file));
      console.log(file, result.width, result.height, result.size);
    }
  }
}

async function main() {
  await render('player', path.join(iphone, pro + 'Landscape.png'), [66, 76, 66, 74], [900, 1800],
    lang => path.join(captures, 'notes39/phone1', 'notes-' + lang + '-menu.png'));
  await render('pro-max', path.join(iphone, pro + 'Portrait.png'), [75, 66, 75, 66], [420, 840],
    (_, locale) => path.join(captures, 'store/raw/phone', locale, 'home.png'));
  await render('duo-closed', path.join(duo, 'PNG/iPhone Duo - Star White - Outer Closed Portrait.png'),
    [88, 80, 88, 80], [540, 1080], (_, locale) => path.join(captures, 'store/raw/duo', locale, 'series.png'));
}

main().catch(error => { console.error(error); process.exitCode = 1; });
