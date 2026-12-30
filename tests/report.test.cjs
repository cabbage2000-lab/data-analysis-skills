const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const test = require('node:test');
const vm = require('node:vm');

test('render decimal amounts as prose and keep numbered lists', () => {
  const template = fs.readFileSync(path.join(__dirname,
    '../skills/data-analysis-skills/assets/report_template.html'), 'utf8');
  const script = template.match(/<script type="module">([\s\S]*?)<\/script>/)[1];
  const steps = Array.from({length: 11}, (_, i) => `Step ${i + 1}`);
  const list = steps.map((step, i) => `${i + 1}${i === 10 ? '、' : '. '}${step}`).join('\n');
  const report = {
    meta: {title: 'Sales'},
    background: {narrative: '12.4% of sales were returned.\n\n1. First\n2. Second\n3、第三'},
    data_overview: {narrative: '0.85 元为单位成本。'},
    sections: [{id: 'sales', title: 'Sales', narrative: `3.5K orders\n\n123.45% 同比\n${list}\n987.65 元`}],
    conclusions: {narrative: '15.6% increase\n\n2025. Record sales'},
  };
  // Run the template's real initialization with only the DOM calls needed for text.
  const nodes = new Map();
  function getElementById(id) {
    if (!nodes.has(id)) nodes.set(id, {
      style: {}, closest() { return this; }, querySelector() { return this; },
      addEventListener() {},
    });
    return nodes.get(id);
  }
  vm.runInNewContext(script.replace('__REPORT_DATA_JSON__', JSON.stringify(report)), {
    document: {getElementById, querySelectorAll: () => []}, window: {},
  });
  const html = id => nodes.get(id).innerHTML;
  assert.equal(html('bg-narrative'),
    '<p>12.4% of sales were returned.</p><ol><li>First</li><li>Second</li><li>第三</li></ol>');
  assert.equal(html('ov-narrative'), '<p>0.85 元为单位成本。</p>');
  const items = steps.map(step => `<li>${step}</li>`).join('');
  assert.ok(html('analysis-sections').includes(
    `<p>3.5K orders</p><p>123.45% 同比</p><ol>${items}</ol><p>987.65 元</p>`));
  assert.equal(html('cc-narrative'), '<p>15.6% increase</p><p>2025. Record sales</p>');
});
