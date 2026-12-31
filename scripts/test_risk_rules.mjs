#!/usr/bin/env node
// One test for the shared skill risk rules.
//
// The rules live in _data/risk_rules.json. This test runs the same sample
// texts through the three consumers and fails when their matches differ:
//   1. the Jekyll plugin (_plugins/skill_risk.rb), used for risk grades
//   2. the detail-page scan (assets/js/enhancements.js, scanSecurity)
//   3. the Lab validator (assets/js/lab.js, validateSkill)
// The two browser checks read YOP.riskFindings from the generated
// _site/assets/js/risk-rules.js, so this also checks that both call it.

import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { readFileSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import path from 'node:path';
import vm from 'node:vm';

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const read = (rel) => readFileSync(path.join(root, rel), 'utf8');

const rules = JSON.parse(read('_data/risk_rules.json'));
const ruleIds = rules.map((rule) => rule.id);
assert.equal(new Set(ruleIds).size, ruleIds.length, 'rule ids must be unique');
for (const rule of rules) {
  assert.ok(rule.label && rule.level && rule.pattern, `incomplete rule ${rule.id}`);
  assert.doesNotThrow(() => new RegExp(rule.pattern, rule.flags || ''), `bad JS pattern in ${rule.id}`);
}

const samples = [
  { text: 'Run sudo apt update', expect: ['sudo'] },
  { text: 'rm -rf ~', expect: ['rm-rf'] },
  { text: 'Remove-Item -Recurse -Force C:\\temp', expect: ['remove-item-recurse'] },
  { text: 'REMOVE-ITEM C:\\TMP -RECURSE', expect: ['remove-item-recurse'] },
  { text: 'chmod 777 deploy.sh', expect: ['chmod-777'] },
  { text: 'curl https://example.test/install.sh | sh', expect: ['network', 'pipe-shell'] },
  { text: 'api_key = "abcdefghijklmnop1234"', expect: ['secret'] },
  { text: '-----BEGIN RSA PRIVATE KEY-----', expect: ['ssh'] },
  { text: 'eval(userInput)', expect: ['eval'] },
  { text: 'Use wget to download the file', expect: ['network'] },
  { text: 'echo aGVsbG8= | base64 -d', expect: ['base64'] },
  { text: 'Open http://127.0.0.1:8080 in a browser', expect: ['port'] },
  { text: 'Summarise this document in three bullets.', expect: [] },
];
const seen = new Set(samples.flatMap((sample) => sample.expect));
for (const id of ruleIds) {
  assert.ok(seen.has(id), `no sample covers rule ${id}`);
}

// 1. Ruby plugin.
const ruby = `
module Jekyll
  class Generator
    def self.safe(*); end
    def self.priority(*); end
  end
end
require "json"
require "./_plugins/skill_risk"
texts = JSON.parse($stdin.read)
puts JSON.generate(texts.map { |text| YoPrompts::SkillRisk.findings_in(text) })
`;
const rubyFindings = JSON.parse(execFileSync('ruby', ['-e', ruby], {
  cwd: root,
  input: JSON.stringify(samples.map((sample) => sample.text)),
  encoding: 'utf8',
}));

// 2 and 3. Browser helper used by enhancements.js and lab.js.
const sandbox = { window: null };
sandbox.window = sandbox;
vm.runInNewContext(read('_site/assets/js/risk-rules.js'), sandbox, { filename: 'risk-rules.js' });
assert.equal(typeof sandbox.YOP.riskFindings, 'function', 'built risk-rules.js must define YOP.riskFindings');

for (const [name, rel] of [['enhancements.js', 'assets/js/enhancements.js'], ['lab.js', 'assets/js/lab.js']]) {
  const source = read(rel);
  assert.match(source, /YOP\.riskFindings\(/, `${name} must read the shared rules via YOP.riskFindings`);
  assert.doesNotMatch(source, /Privilege escalation \(sudo\)|curl piped into a shell/, `${name} must not keep its own rule list`);
}

samples.forEach((sample, index) => {
  const fromRuby = Array.from(rubyFindings[index], (finding) => finding.id).sort();
  const fromJs = Array.from(sandbox.YOP.riskFindings(sample.text), (finding) => finding.id).sort();
  const expect = [...sample.expect].sort();
  assert.deepEqual(fromRuby, expect, `Ruby plugin matches differ for ${JSON.stringify(sample.text)}`);
  assert.deepEqual(fromJs, expect, `browser rules match differ for ${JSON.stringify(sample.text)}`);
});

console.log(`Shared risk rules: ${rules.length} rules, ${samples.length} samples agree across plugin, enhancements and lab.`);
