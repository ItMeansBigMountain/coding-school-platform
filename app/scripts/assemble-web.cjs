const { copyFile, readFile, writeFile } = require('node:fs/promises');
const path = require('node:path');

async function assemble() {
  const app = path.resolve(__dirname, '..');
  const dist = path.join(app, 'dist');
  const entry = path.join(dist, 'index.html');
  const expo = await readFile(entry, 'utf8');
  if (!expo.includes('<div id="root"></div>') || !expo.includes('<script src="/_expo/')) {
    throw new Error('Expected Expo web entry with root-relative assets; check the Expo export template');
  }
  const classroom = expo.replace('<title>Algorithm Academy</title>', '<title>Classroom demo | Algorithm Academy</title>')
    .replace('</head>', '<link rel="stylesheet" href="/school.css" /></head>')
    .replace('<div id="root"></div>', '<header class="demo-strip"><a href="/">Back to school website</a><span>Local demo · Use sample answers only</span></header><div id="root"></div>');
  await writeFile(path.join(dist, 'classroom.html'), classroom);
  for (const file of ['index.html', 'school.css', 'school-icon.svg']) {
    await copyFile(path.join(app, 'site', file), path.join(dist, file));
  }
}

assemble().catch(error => { console.error(error); process.exitCode = 1; });
