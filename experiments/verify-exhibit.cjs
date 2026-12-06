const fs = require('node:fs');
const vm = require('node:vm');
const assert = require('node:assert/strict');
const html = fs.readFileSync('experiments/exhibit.html', 'utf8');
const bundle = html.match(/const docs=(.+?);const names=/s);
assert.ok(bundle, 'The approved exhibit bundle is missing');
const pages = JSON.parse(bundle[1]);
const reference = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
assert.equal(pages.length, 6);
for (const [index, page] of pages.entries()) {
  const content = page.match(/<script>([\s\S]*?)<\/script>/)[1];
  const data = content.match(/^const DATA=(.+?);const fmt=/s);
  assert.ok(data, 'Missing archived dataset for exhibit ' + index);
  assert.deepEqual(JSON.parse(data[1]), reference[index], 'Refresh the approved exhibit data after model changes');
  const elements = new Map();
  const document = {
    getElementById(id) {
      if (!elements.has(id)) elements.set(id, { style: {}, addEventListener() {} });
      return elements.get(id);
    },
    querySelectorAll() { return []; },
  };
  vm.runInNewContext(content, { document }, { timeout: 5000 });
  assert.match(page, /Source ↗/);
}
console.log('PASS: six independent semiconductor exhibits match regenerated model datasets');
