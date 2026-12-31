---
layout: null
permalink: /assets/js/risk-rules.js
sitemap: false
---
window.YOP = window.YOP || {};
YOP.riskRules = {{ site.data.risk_rules | jsonify }};
YOP.riskFindings = (function () {
  var compiled = YOP.riskRules.map(function (rule) {
    return {
      id: rule.id,
      label: rule.label,
      level: rule.level,
      note: rule.note,
      regex: new RegExp(rule.pattern, rule.flags || '')
    };
  });
  return function (text) {
    text = String(text || '');
    return compiled.filter(function (rule) {
      rule.regex.lastIndex = 0;
      return rule.regex.test(text);
    }).map(function (rule) {
      return { id: rule.id, label: rule.label, level: rule.level, note: rule.note };
    });
  };
})();
