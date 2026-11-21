(function () {
  'use strict';

  var YOP = window.YOP || {};

  function on(target, type, handler) {
    if (target) { target.addEventListener(type, handler); }
  }

  function each(list, fn) { Array.prototype.forEach.call(list || [], fn); }

  function escapeHtml(value) {
    return String(value || '').replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;').replace(/'/g, '&#39;');
  }

  /* Tabs */
  var labTabs = Array.prototype.slice.call(document.querySelectorAll('[data-lab-tab]'));
  var labPanels = Array.prototype.slice.call(document.querySelectorAll('[data-lab-panel]'));

  function activateLabTab(tab, moveFocus) {
    var name = tab.getAttribute('data-lab-tab');

    labTabs.forEach(function (other) {
      var active = other === tab;
      other.classList.toggle('is-active', active);
      other.setAttribute('aria-selected', active ? 'true' : 'false');
      other.setAttribute('tabindex', active ? '0' : '-1');
    });

    labPanels.forEach(function (panel) {
      panel.hidden = panel.getAttribute('data-lab-panel') !== name;
    });

    if (moveFocus) { tab.focus(); }

    /* The active tool is reflected in the URL so a tool can be linked to
       from elsewhere on the site, e.g. /lab/?tool=validator. */
    if (window.history && window.history.replaceState) {
      try {
        var url = new URL(window.location.href);
        url.searchParams.set('tool', name);
        window.history.replaceState({}, '', url.pathname + url.search + url.hash);
      } catch (error) {}
    }
  }

  labTabs.forEach(function (tab, index) {
    var name = tab.getAttribute('data-lab-tab');
    var panel = document.querySelector('[data-lab-panel="' + name + '"]');

    if (!tab.id) { tab.id = 'lab-tab-' + name; }
    tab.setAttribute('tabindex', tab.classList.contains('is-active') ? '0' : '-1');

    if (panel) {
      if (!panel.id) { panel.id = 'lab-panel-' + name; }
      tab.setAttribute('aria-controls', panel.id);
      panel.setAttribute('role', 'tabpanel');
      panel.setAttribute('aria-labelledby', tab.id);
    }

    on(tab, 'click', function () { activateLabTab(tab, false); });

    on(tab, 'keydown', function (event) {
      var next = null;

      if (event.key === 'ArrowRight') { next = labTabs[(index + 1) % labTabs.length]; }
      else if (event.key === 'ArrowLeft') { next = labTabs[(index - 1 + labTabs.length) % labTabs.length]; }
      else if (event.key === 'Home') { next = labTabs[0]; }
      else if (event.key === 'End') { next = labTabs[labTabs.length - 1]; }

      if (next) {
        event.preventDefault();
        activateLabTab(next, true);
      }
    });
  });

  /* Deep link: ?tool=<name> or #<name> picks the starting tab. */
  (function () {
    var requested = '';
    try {
      var params = new URL(window.location.href).searchParams;
      requested = (params.get('tool') || '').toLowerCase();
    } catch (error) { requested = ''; }
    if (!requested && window.location.hash) {
      requested = window.location.hash.replace('#', '').toLowerCase();
    }
    if (!requested) { return; }
    var target = labTabs.filter(function (tab) {
      return tab.getAttribute('data-lab-tab') === requested;
    })[0];
    if (target) { activateLabTab(target, false); }
  })();

  /* Validator -----------------------------------------------------------
     Runs on input (debounced) as well as on demand, and reports three
     severities instead of a pass/fail. The checks mirror what the directory
     applies to a submitted skill: front matter, required fields, length
     limits, declared tools, body structure and risky shell commands. */
  var valInput = document.getElementById('val-input');
  var valResult = document.getElementById('val-result');
  var valMeter = document.getElementById('val-meter');
  var valReport = '';
  var valTimer = null;

  var SAMPLE_SKILL = '---\nname: seo-audit-helper\ndescription: Audits a page for on-page SEO issues and returns a prioritised fix list with evidence for every finding.\nlicense: MIT\nallowed-tools:\n  - Read\n  - Grep\n---\n\n# SEO audit helper\n\n## Goal\n\nReview one page and report what is blocking it from ranking.\n\n## Workflow\n\n1. Read the page HTML.\n2. Check title, meta description, a single h1, and heading order.\n3. List findings with the element and the line that proves it.\n4. Rank findings by impact.\n\n## Rules\n\n- Quote the evidence for every finding.\n- Never invent a metric you did not measure.\n';

  function countLines(text) {
    return text ? text.split(/\r?\n/).length : 0;
  }

  function updateMeter() {
    if (!valMeter || !valInput) { return; }
    var text = valInput.value || '';
    valMeter.textContent = text.length.toLocaleString() + ' characters \u00b7 ' +
      countLines(text).toLocaleString() + ' lines';
  }

  function validateSkill(text) {
    var errors = [];
    var warns = [];
    var passed = [];
    var stats = {};
    var match = text.match(/^---\s*\r?\n([\s\S]*?)\r?\n---/);

    if (!match) {
      errors.push('Missing front matter block. A SKILL.md starts with --- and closes with ---.');
      return { errors: errors, warns: warns, passed: passed, stats: stats };
    }

    passed.push('Front matter block is closed correctly.');

    var fm = match[1];
    var body = text.slice(match[0].length).trim();
    var nameMatch = fm.match(/^name\s*:\s*(.+?)\s*$/m);
    var descMatch = fm.match(/^description\s*:\s*([\s\S]*?)(?=\r?\n[a-zA-Z0-9_-]+\s*:|$)/m);
    var name = nameMatch ? nameMatch[1].replace(/^["']|["']$/g, '') : '';
    var desc = descMatch ? descMatch[1].replace(/^[|>]\s*/, '').replace(/^["']|["']$/g, '').replace(/\s+/g, ' ').trim() : '';

    stats.name = name.length;
    stats.description = desc.length;

    if (!nameMatch) {
      errors.push('Missing required field: name.');
    } else if (!name) {
      errors.push('The name field is empty.');
    } else {
      if (name.length > 64) { errors.push('name is ' + name.length + ' characters; the limit is 64.'); }
      if (!/^[a-z0-9]+(-[a-z0-9]+)*$/.test(name)) { warns.push('name should be lowercase letters, numbers and single hyphens.'); }
      if (name.length <= 64 && /^[a-z0-9]+(-[a-z0-9]+)*$/.test(name)) { passed.push('name is present and within the 64 character limit.'); }
    }

    if (!descMatch) {
      errors.push('Missing required field: description.');
    } else if (!desc) {
      errors.push('The description field is empty.');
    } else {
      if (desc.length > 1024) { errors.push('description is ' + desc.length + ' characters; the limit is 1024.'); }
      if (desc.length < 40) { warns.push('description is short (' + desc.length + ' characters). Say what the skill does and when to use it.'); }
      if (desc.length >= 40 && desc.length <= 1024) { passed.push('description explains the job and stays within 1024 characters.'); }
    }

    var fmKeys = {};
    fm.replace(/^([a-zA-Z0-9_-]+)\s*:/gm, function (_, key) {
      fmKeys[key.toLowerCase()] = (fmKeys[key.toLowerCase()] || 0) + 1;
      return _;
    });
    Object.keys(fmKeys).forEach(function (key) {
      if (fmKeys[key] > 1) { warns.push('Duplicate front matter key: ' + key + '.'); }
    });

    var toolsMatch = fm.match(/^allowed-tools\s*:\s*([\s\S]*?)(?=\r?\n[a-zA-Z0-9_-]+\s*:|$)/m);
    if (toolsMatch) {
      var toolsBody = toolsMatch[1];
      var toolItems = toolsBody.split(/\r?\n/).map(function (line) {
        return line.replace(/^\s*-\s*/, '').replace(/^\s*/, '').trim();
      }).filter(Boolean);
      var inlineTools = toolsBody.replace(/^\s*\[/, '').replace(/\]\s*$/, '').split(',').map(function (item) {
        return item.replace(/["']/g, '').trim();
      }).filter(Boolean);
      var toolCount = /^\s*\[/.test(toolsBody) ? inlineTools.length : toolItems.length;
      stats.tools = toolCount;
      if (!toolCount) { warns.push('allowed-tools is declared but lists no tools.'); }
      else { passed.push(toolCount + ' allowed tool' + (toolCount === 1 ? '' : 's') + ' declared.'); }
    } else {
      stats.tools = 0;
      warns.push('No allowed-tools field. Declaring the minimum tools keeps the skill reviewable.');
    }

    if (!body) {
      errors.push('No instruction body after the front matter.');
    } else {
      if (!/^#{1,3}\s/m.test(body)) { warns.push('Body has no Markdown heading. A heading or two makes the skill easier to scan.'); }
      else { passed.push('Instruction body has a Markdown heading.'); }
      if (body.split(/\s+/).filter(Boolean).length < 30) { warns.push('Body is very short. Skills usually need a goal, a workflow and rules.'); }
    }

    var risky = [
      { pattern: /\bsudo\b/, label: 'sudo' },
      { pattern: /rm\s+-rf\s+[\/\~\*]/, label: 'rm -rf' },
      { pattern: /chmod\s+777/, label: 'chmod 777' },
      { pattern: /curl[^\n|]*\|\s*(ba)?sh/, label: 'curl piped into a shell' },
      { pattern: /wget[^\n|]*\|\s*(ba)?sh/, label: 'wget piped into a shell' }
    ];
    risky.forEach(function (rule) {
      if (rule.pattern.test(text)) { warns.push('Possible risky command: ' + rule.label + '.'); }
    });

    return { errors: errors, warns: warns, passed: passed, stats: stats };
  }

  function renderReport(report, text) {
    if (!valResult) { return; }
    if (!text.trim()) {
      valResult.innerHTML = '';
      valReport = '';
      return;
    }

    var checks = report.errors.length + report.warns.length + report.passed.length;
    var score = checks ? Math.round((report.passed.length / checks) * 100) : 0;
    var state = report.errors.length ? 'is-error' : (report.warns.length ? 'is-warn' : 'is-good');
    var verdict = report.errors.length
      ? report.errors.length + ' error' + (report.errors.length === 1 ? '' : 's') + ' to fix'
      : (report.warns.length ? 'Valid, with ' + report.warns.length + ' suggestion' + (report.warns.length === 1 ? '' : 's') : 'Valid SKILL.md');

    var html = '<div class="lab-verdict ' + state + '">' +
      '<span class="lab-verdict__label">' + (report.errors.length ? 'Needs work' : (report.warns.length ? 'Passes with notes' : 'Passes')) + '</span>' +
      '<span class="lab-verdict__text">' + escapeHtml(verdict) + '</span>' +
      '<span class="lab-verdict__score">' + score + '%</span>' +
    '</div>';

    html += '<div class="lab-counts">' +
      '<span class="lab-count lab-count--bad">' + report.errors.length + ' errors</span>' +
      '<span class="lab-count lab-count--warn">' + report.warns.length + ' warnings</span>' +
      '<span class="lab-count lab-count--ok">' + report.passed.length + ' passed</span>' +
      '<span class="lab-count">' + (report.stats.name || 0) + '/64 name</span>' +
      '<span class="lab-count">' + (report.stats.description || 0) + '/1024 description</span>' +
      '<span class="lab-count">' + (report.stats.tools || 0) + ' tools</span>' +
    '</div>';

    if (report.errors.length) {
      html += '<h3>Errors</h3><ul class="lab-issues lab-issues--bad">' + report.errors.map(function (item) {
        return '<li>' + escapeHtml(item) + '</li>';
      }).join('') + '</ul>';
    }
    if (report.warns.length) {
      html += '<h3>Warnings</h3><ul class="lab-issues lab-issues--warn">' + report.warns.map(function (item) {
        return '<li>' + escapeHtml(item) + '</li>';
      }).join('') + '</ul>';
    }
    if (report.passed.length) {
      html += '<h3>Passed</h3><ul class="lab-issues lab-issues--ok">' + report.passed.map(function (item) {
        return '<li>' + escapeHtml(item) + '</li>';
      }).join('') + '</ul>';
    }

    valResult.innerHTML = html;

    valReport = [
      'SKILL.md validation report',
      'Score: ' + score + '%',
      'Errors: ' + report.errors.length,
      'Warnings: ' + report.warns.length,
      'Passed: ' + report.passed.length,
      '',
      'ERRORS',
      report.errors.length ? report.errors.map(function (item) { return '- ' + item; }).join('\n') : '- none',
      '',
      'WARNINGS',
      report.warns.length ? report.warns.map(function (item) { return '- ' + item; }).join('\n') : '- none',
      '',
      'PASSED',
      report.passed.length ? report.passed.map(function (item) { return '- ' + item; }).join('\n') : '- none',
      ''
    ].join('\n');
  }

  function runValidator() {
    if (!valInput) { return; }
    var text = valInput.value || '';
    updateMeter();
    if (!text.trim()) {
      if (valResult) { valResult.innerHTML = '<span class="profiler-output">Paste a SKILL.md file to validate it.</span>'; }
      valReport = '';
      return;
    }
    renderReport(validateSkill(text), text);
  }

  if (valInput) {
    on(valInput, 'input', function () {
      updateMeter();
      window.clearTimeout(valTimer);
      valTimer = window.setTimeout(runValidator, 300);
    });
    on(valInput, 'paste', function () { window.setTimeout(runValidator, 60); });
    on(valInput, 'keydown', function (event) {
      if ((event.ctrlKey || event.metaKey) && event.key === 'Enter') {
        event.preventDefault();
        runValidator();
      }
    });
  }

  on(document.getElementById('val-run'), 'click', runValidator);
  on(document.getElementById('val-sample'), 'click', function () {
    if (!valInput) { return; }
    valInput.value = SAMPLE_SKILL;
    runValidator();
    valInput.focus();
  });
  on(document.getElementById('val-copy'), 'click', function () {
    if (valReport && YOP.copyAndFlash) { YOP.copyAndFlash(this, valReport); }
    else if (valResult && YOP.copyAndFlash) { YOP.copyAndFlash(this, valResult.textContent); }
  });
  on(document.getElementById('val-download'), 'click', function () {
    if (valReport && YOP.download) { YOP.download('skill-md-report.txt', valReport); }
  });
  on(document.getElementById('val-clear'), 'click', function () {
    if (valInput) { valInput.value = ''; }
    if (valResult) { valResult.innerHTML = ''; }
    valReport = '';
    updateMeter();
    if (valInput) { valInput.focus(); }
  });
  updateMeter();

  /* Generator */
  on(document.getElementById('gen-run'), 'click', function () {
    var name = document.getElementById('gen-name').value.trim();
    var desc = document.getElementById('gen-desc').value.trim();
    var license = document.getElementById('gen-license').value.trim() || 'MIT';
    var tools = document.getElementById('gen-tools').value.trim();
    var body = document.getElementById('gen-body').value;
    var result = document.getElementById('gen-result');
    var out = '---\nname: ' + (name || 'my-skill') + '\ndescription: ' + (desc || 'Describe what this skill does.') + '\nlicense: ' + license + '\n';
    if (tools) {
      var arr = tools.split(',').map(function (t) { return t.trim(); }).filter(Boolean);
      out += 'allowed-tools:\n' + arr.map(function (t) { return '  - ' + t; }).join('\n') + '\n';
    }
    out += '---\n\n' + (body || '# Instructions\n\nDescribe the goal, workflow, constraints and output format.\n');
    if (result) { result.textContent = out; }
  });
  on(document.getElementById('gen-copy'), 'click', function () {
    var result = document.getElementById('gen-result');
    if (result && result.textContent && YOP.copyAndFlash) {
      YOP.copyAndFlash(this, result.textContent);
    }
  });
  on(document.getElementById('gen-download'), 'click', function () {
    var result = document.getElementById('gen-result');
    if (result && result.textContent && YOP.download) {
      YOP.download('SKILL.md', result.textContent);
    }
  });

  /* CLI builder */
  on(document.getElementById('cli-build'), 'click', function () {
    var repo = document.getElementById('cli-repo').value.trim();
    var skill = document.getElementById('cli-skill').value.trim();
    var ref = document.getElementById('cli-ref').value.trim();
    var result = document.getElementById('cli-result');
    if (!repo) { if (result) { result.textContent = 'Enter owner/repo.'; } return; }
    var cmd = 'npx skills add ' + repo;
    if (skill) { cmd += '@' + skill; }
    if (ref && ref !== 'main') { cmd += '#' + ref; }
    if (result) { result.innerHTML = '<code>' + escapeHtml(cmd) + '</code><div class="lab-actions"><button class="button button--sm" type="button" data-copy-install="' + escapeHtml(cmd) + '">Copy install</button></div>'; }
  });

  /* MCP scaffold - uses attributes */
  on(document, 'click', function (event) {
    var button = event.target.closest ? event.target.closest('[data-mcp-export]') : null;
    if (!button) { return; }
    var lang = button.getAttribute('data-mcp-export');
    var slugId = button.getAttribute('data-slug-input');
    var titleId = button.getAttribute('data-title-input');
    var repoId = button.getAttribute('data-repo-input');
    var slug = (slugId && document.getElementById(slugId) ? document.getElementById(slugId).value.trim() : button.getAttribute('data-slug')) || 'skill';
    var title = (titleId && document.getElementById(titleId) ? document.getElementById(titleId).value.trim() : button.getAttribute('data-title')) || slug;
    var repo = (repoId && document.getElementById(repoId) ? document.getElementById(repoId).value.trim() : button.getAttribute('data-repo')) || '';
    var safe = slug.replace(/[^a-z0-9]+/gi, '_');
    var template = lang === 'python'
      ? 'from mcp.server.fastmcp import FastMCP\n\nmcp = FastMCP("' + slug + '")\n\n@mcp.tool()\ndef run_' + safe + '(input: str) -> str:\n    """Run the ' + title + ' skill workflow."""\n    return "Replace with skill logic. Source: ' + repo + '"\n\nif __name__ == "__main__":\n    mcp.run()\n'
      : 'import { McpServer } from "@modelcontextprotocol/sdk/server/mcp.js";\nimport { StdioServerTransport } from "@modelcontextprotocol/sdk/server/stdio.js";\nimport { z } from "zod";\n\nconst server = new McpServer({ name: "' + slug + '", version: "0.1.0" });\n\nserver.tool("run_' + safe + '", { input: z.string() }, async ({ input }) => ({ content: [{ type: "text", text: `Run ${input} with the ' + title + ' workflow.` }] }));\n\nawait server.connect(new StdioServerTransport());\n';
    if (YOP.download) { YOP.download(slug + '-mcp.' + (lang === 'python' ? 'py' : 'js'), template); }
    if (YOP.beep) { YOP.beep('success'); }
  });

  /* Diff */
  on(document.getElementById('diff-run'), 'click', function () {
    var a = document.getElementById('diff-a').value || '';
    var b = document.getElementById('diff-b').value || '';
    var result = document.getElementById('diff-result');
    if (!result) { return; }
    if (typeof window.Diff === 'undefined') {
      result.textContent = 'diff library failed to load. Check network.';
      return;
    }
    var diff = window.Diff.diffLines(a, b);
    result.innerHTML = diff.map(function (part) {
      var cls = part.added ? 'diff-add' : (part.removed ? 'diff-del' : 'diff-same');
      var prefix = part.added ? '+ ' : (part.removed ? '- ' : '  ');
      return '<div class="' + cls + '">' + prefix + escapeHtml(part.value).replace(/\n/g, '\n' + prefix).replace(/\n $/, '') + '</div>';
    }).join('');
  });

  /* README to SKILL */
  on(document.getElementById('readme-run'), 'click', function () {
    var input = document.getElementById('readme-input').value || '';
    var result = document.getElementById('readme-result');
    if (!result) { return; }
    var title = (input.match(/^#\s+(.+)$/m) || [])[1] || 'New Skill';
    var out = '---\nname: ' + title.toLowerCase().replace(/[^a-z0-9]+/g,'-').replace(/^-|-$/g,'') + '\ndescription: ' + title + '. See README for details.\nlicense: MIT\n---\n\n# ' + title + '\n\n## Goal\n\nDescribe the purpose of this skill.\n\n## Usage\n\n```\nUse this skill to ...\n```\n\n## Notes\n\nPaste key instructions from the README here.\n';
    result.textContent = out;
  });
  on(document.getElementById('readme-copy'), 'click', function () {
    var result = document.getElementById('readme-result');
    if (result && result.textContent && YOP.copyAndFlash) { YOP.copyAndFlash(this, result.textContent); }
  });

  /* Auditor */
  var drop = document.getElementById('folder-drop');
  var input = document.getElementById('folder-input');
  var auditor = document.getElementById('auditor-result');
  function scanFile(file) {
    return file.text().then(function (text) {
      var issues = [];
      if (file.name === 'SKILL.md' || file.name.endsWith('.md')) {
        if (!/^---/.test(text)) { issues.push('No front matter'); }
        if (/allowed-tools/i.test(text)) {
          if (/(curl|wget|rm -rf|sudo)/i.test(text)) { issues.push('Possible risky command in file'); }
        }
      }
      return { path: file.webkitRelativePath || file.name, size: file.size, issues: issues };
    });
  }
  function handleFiles(files) {
    if (!auditor) { return; }
    auditor.innerHTML = '<span class="profiler-output">Scanning...</span>';
    Promise.all(Array.prototype.slice.call(files).map(scanFile)).then(function (results) {
      auditor.innerHTML = results.map(function (r) {
        return '<div><strong>' + escapeHtml(r.path) + '</strong> (' + Math.round(r.size/1024) + 'KB)' + (r.issues.length ? ' - <span class="bad">' + r.issues.join(', ') + '</span>' : ' - <span class="ok">ok</span>') + '</div>';
      }).join('') || '<span class="profiler-output">No files found.</span>';
    });
  }
  if (drop) {
    on(drop, 'click', function () { if (input) { input.click(); } });
    on(drop, 'dragover', function (event) { event.preventDefault(); drop.classList.add('is-over'); });
    on(drop, 'dragleave', function () { drop.classList.remove('is-over'); });
    on(drop, 'drop', function (event) {
      event.preventDefault(); drop.classList.remove('is-over');
      if (event.dataTransfer.files) { handleFiles(event.dataTransfer.files); }
    });
  }
  if (input) {
    on(input, 'change', function () { if (input.files) { handleFiles(input.files); } });
  }

  /* Cost calculator */
  on(document.getElementById('cost-calc'), 'click', function () {
    var inp = Number(document.getElementById('cost-input').value) || 0;
    var out = Number(document.getElementById('cost-output').value) || 0;
    var provider = document.getElementById('cost-provider').value;
    var model = document.getElementById('cost-model').value;
    var rates = { cheap: { in: 0.0000001, out: 0.0000004 }, mid: { in: 0.000001, out: 0.000003 }, pro: { in: 0.000003, out: 0.000015 } };
    var r = rates[model] || rates.mid;
    var cost = inp * r.in + out * r.out;
    var result = document.getElementById('cost-result');
    if (result) { result.innerHTML = '<strong>$' + cost.toFixed(6) + '</strong> (example rates for ' + provider + ' / ' + model + '). Multiply by requests for a monthly estimate.'; }
  });

  /* Context gauge */
  var ctxInput = document.getElementById('ctx-input');
  if (ctxInput) {
    on(ctxInput, 'input', function () {
      var text = ctxInput.value || '';
      var tokens = Math.ceil(text.length / 4);
      var limit = 128000;
      var pct = Math.min(100, (tokens / limit) * 100);
      var fill = document.querySelector('[data-gauge-fill]');
      var label = document.querySelector('[data-gauge-label]');
      if (fill) { fill.style.width = pct.toFixed(1) + '%'; }
      if (label) { label.textContent = pct.toFixed(pct < 1 ? 2 : 1) + '% of 128k'; }
      each(document.querySelectorAll('[data-metric="tokens"]'), function (n) { n.textContent = tokens.toLocaleString(); });
      each(document.querySelectorAll('[data-metric="words"]'), function (n) { n.textContent = text.trim() ? text.trim().split(/\s+/).length.toLocaleString() : '0'; });
      each(document.querySelectorAll('[data-metric="chars"]'), function (n) { n.textContent = text.length.toLocaleString(); });
      each(document.querySelectorAll('[data-metric="bytes"]'), function (n) { n.textContent = (new Blob([text]).size < 1024) ? (new Blob([text]).size + ' B') : (new Blob([text]).size/1024).toFixed(1) + ' KB'; });
    });
  }

  /* Profiler */
  on(document.getElementById('prof-run'), 'click', function () {
    var result = document.getElementById('prof-result');
    if (!result) { return; }
    var start = performance.now();
    var items = document.querySelectorAll('[data-filter-item], [data-skill-card]').length;
    var images = document.images.length;
    var scripts = document.scripts.length;
    var styles = document.styleSheets.length;
    var elapsed = (performance.now() - start).toFixed(2);
    var nav = performance.getEntriesByType ? performance.getEntriesByType('navigation')[0] : null;
    result.textContent = 'DOM query time: ' + elapsed + 'ms\nFilterable items: ' + items + '\nImages: ' + images + '\nScripts: ' + scripts + '\nStylesheets: ' + styles + (nav ? '\nDOMContentLoaded: ' + Math.round(nav.domContentLoadedEventEnd) + 'ms\nLoad: ' + Math.round(nav.loadEventEnd) + 'ms' : '');
  });

  /* WebLLM playground (best effort). The library is megabytes, so it is
     fetched the first time a model is requested rather than on page load. */
  var webllmPromise = null;

  function loadWebLLM() {
    if (window.webllm) { return Promise.resolve(window.webllm); }
    if (webllmPromise) { return webllmPromise; }

    webllmPromise = new Promise(function (resolve, reject) {
      var script = document.createElement('script');
      script.src = 'https://cdn.jsdelivr.net/npm/@mlc-ai/web-llm@0.2.79/lib/index.js';
      script.integrity = 'sha384-Q87isGB7ZT92VY/3jVjbljfb+jCqppV/NzJNhkw8CZ6Z5xLc00P13EpAfPpco3Cv';
      script.crossOrigin = 'anonymous';
      script.onload = function () { resolve(window.webllm); };
      script.onerror = function () { reject(new Error('webllm-unavailable')); };
      document.head.appendChild(script);
    });

    return webllmPromise;
  }
  var playLoad = document.getElementById('play-load');
  var playRun = document.getElementById('play-run');
  var playStatus = document.getElementById('play-status');
  var playResult = document.getElementById('play-result');
  var engine = null;
  on(playLoad, 'click', async function () {
    if (playStatus) { playStatus.textContent = 'Loading WebLLM...'; }

    try {
      await loadWebLLM();
    } catch (error) {
      if (playStatus) { playStatus.textContent = 'WebLLM could not be loaded. Check your network.'; }
      return;
    }

    if (typeof window.webllm === 'undefined') {
      if (playStatus) { playStatus.textContent = 'WebLLM not loaded or WebGPU unavailable.'; }
      return;
    }
    var model = document.getElementById('play-model').value;
    if (playStatus) { playStatus.textContent = 'Loading ' + model + '...'; }
    try {
      engine = await window.webllm.CreateMLCEngine(model, { initProgressCallback: function (p) { if (playStatus) { playStatus.textContent = p.text || Math.round(p.progress*100) + '%'; } } });
      if (playStatus) { playStatus.textContent = 'Model ready.'; }
    } catch (error) {
      if (playStatus) { playStatus.textContent = 'Failed: ' + error.message; }
    }
  });
  on(playRun, 'click', async function () {
    if (!engine) {
      if (playStatus) { playStatus.textContent = 'Load a model first.'; }
      return;
    }
    var skill = document.getElementById('play-skill').value || '';
    var query = document.getElementById('play-query').value || '';
    if (playResult) { playResult.textContent = 'Thinking...'; }
    try {
      var messages = [
        { role: 'system', content: 'You are following the SKILL.md instructions exactly.\n\n' + skill },
        { role: 'user', content: query }
      ];
      var reply = await engine.chat.completions.create({ messages: messages, temperature: 0.4, max_tokens: 512 });
      if (playResult) { playResult.textContent = reply.choices[0].message.content; }
      if (playStatus) { playStatus.textContent = 'Done.'; }
    } catch (error) {
      if (playResult) { playResult.textContent = 'Error: ' + error.message; }
    }
  });
})();
