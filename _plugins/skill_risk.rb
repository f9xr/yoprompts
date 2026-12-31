# frozen_string_literal: true

# A risk grade for every skill, computed when the site is built.
#
# The Lab validator (assets/js/lab.js, validateSkill) already flags the command
# patterns that make a SKILL.md worth reading twice, and the detail-page scan
# (assets/js/enhancements.js, scanSecurity) checks the same file for network,
# secret and privilege access. Both run only after someone pastes or opens a
# file, which is too late to help a reader choosing between two cards. This
# generator runs the same rule set over every skill document at build time and
# writes the grade onto the document, so a card, the directory filter and the
# skill page all read the same verdict.
#
# The scan covers the text the build actually has: the inline skill_file when
# the entry ships one, otherwise the entry's own summary. The grade says which,
# because a summary can never be as conclusive as the instructions themselves.

module YoPrompts
  module SkillRisk
    # Same patterns as the Lab validator and the detail-page scan. The level is
    # what the finding costs the reader: high means the skill asks for
    # privilege, deletion or secrets; medium means outbound or generated code;
    # low is reported but does not move the grade on its own.
    RULES = [
      { "id" => "sudo",
        "label" => "sudo",
        "level" => "high",
        "pattern" => /\bsudo\b/,
        "note" => "asks for elevated privileges" },
      { "id" => "rm-rf",
        "label" => "rm -rf",
        "level" => "high",
        "pattern" => /rm\s+-rf\s+[\/\~\*]/,
        "note" => "deletes a path recursively" },
      { "id" => "remove-item-recurse",
        "label" => "Remove-Item -Recurse",
        "level" => "high",
        "pattern" => /Remove-Item[^\n]*-Recurse/i,
        "note" => "deletes a folder tree in PowerShell" },
      { "id" => "chmod-777",
        "label" => "chmod 777",
        "level" => "high",
        "pattern" => /chmod\s+777/,
        "note" => "opens a file or folder to every user" },
      { "id" => "pipe-shell",
        "label" => "curl or wget piped into a shell",
        "level" => "high",
        "pattern" => /(curl|wget)[^\n|]*\|\s*(ba)?sh/,
        "note" => "runs a downloaded script without review" },
      { "id" => "secret",
        "label" => "hardcoded secret",
        "level" => "high",
        "pattern" => /(api[_-]?key|token|secret|password)\s*[:=]\s*["']?[A-Za-z0-9_\-]{16,}/i,
        "note" => "makes a credential part of the instructions" },
      { "id" => "ssh",
        "label" => "SSH or private key material",
        "level" => "high",
        "pattern" => /ssh-rsa|BEGIN [A-Z ]*PRIVATE KEY/,
        "note" => "references key material" },
      { "id" => "eval",
        "label" => "eval or exec",
        "level" => "medium",
        "pattern" => /\b(eval|exec)\s*\(/,
        "note" => "builds code from a string at run time" },
      { "id" => "network",
        "label" => "network fetch (curl, wget, Invoke-WebRequest)",
        "level" => "medium",
        "pattern" => /\b(curl|wget|Invoke-WebRequest)\b/i,
        "note" => "reaches the network, so it can send whatever it reads" },
      { "id" => "base64",
        "label" => "base64 decode",
        "level" => "medium",
        "pattern" => /base64\s+(-d|--decode)|atob\(/i,
        "note" => "unpacks content a reader cannot see in the file" },
      { "id" => "port",
        "label" => "local server or port bind",
        "level" => "low",
        "pattern" => /\b(localhost|127\.0\.0\.1|0\.0\.0\.0):\d{2,5}\b/,
        "note" => "opens a local port" }
    ].freeze

    # Tools that widen what the agent can touch beyond reading. Same list the
    # detail-page tool check uses.
    BROAD_TOOL = /bash|shell|write|edit|network|webfetch|computer|terminal/i

    LABELS = {
      "low" => "Low risk",
      "medium" => "Medium risk",
      "high" => "High risk"
    }.freeze

    COVERAGE = {
      "full" => "Full SKILL.md",
      "summary" => "Published summary"
    }.freeze

    def self.scan(doc)
      text, coverage = source_text(doc)
      tools = declared_tools(text)
      broad = tools.select { |tool| tool =~ BROAD_TOOL }
      findings = findings_in(text)
      grade = grade_for(findings, broad)

      {
        "grade" => grade,
        "label" => LABELS[grade],
        "summary" => summary_for(grade, findings, broad, coverage),
        "coverage" => coverage,
        "coverage_note" => COVERAGE[coverage],
        "findings" => findings,
        "tools" => tools,
        "broad" => broad
      }
    end

    # The instructions when the entry carries them, the entry's summary
    # otherwise. Returns the text and which of the two it is.
    def self.source_text(doc)
      inline = doc.data["skill_file"]
      return [inline.to_s, "full"] if inline.is_a?(String) && !inline.strip.empty?

      summary = [doc.data["usage"], doc.content].compact.join("\n")
      [summary, "summary"]
    end

    def self.findings_in(text)
      RULES.map do |rule|
        next unless rule["pattern"].match?(text)

        {
          "id" => rule["id"],
          "label" => rule["label"],
          "level" => rule["level"],
          "note" => rule["note"]
        }
      end.compact
    end

    def self.grade_for(findings, broad)
      return "high" if findings.any? { |finding| finding["level"] == "high" }
      return "medium" if findings.any? { |finding| finding["level"] == "medium" }
      return "medium" if broad.any?

      "low"
    end

    def self.summary_for(grade, findings, broad, coverage)
      if grade == "low"
        base = "No privileged, destructive or outbound command patterns in this " +
               (coverage == "full" ? "file." : "summary.")
      else
        named = findings.reject { |finding| finding["level"] == "low" }
                         .map { |finding| finding["label"] }
        named += broad.map { |tool| tool.to_s }
        base = "Read it before installing: it mentions #{named.uniq.join(', ')}."
      end

      return base if coverage == "full"

      base + " The full SKILL.md is fetched in the browser, so this grade comes " \
             "from the published summary."
    end

    # allowed-tools can be a YAML list or an inline array. Both forms appear in
    # the skills already published.
    def self.declared_tools(text)
      front = text.to_s[/\A---\s*\n(.*?)\n---/m, 1]
      return [] unless front

      tools = []
      collecting = false

      front.each_line do |line|
        if line =~ /\Aallowed[-_]tools\s*:\s*(.*)$/
          inline = Regexp.last_match(1).strip
          collecting = true
          if inline.start_with?("[")
            tools.concat(inline.sub(/\A\[/, "").sub(/\]\z/, "").split(","))
          elsif !inline.empty?
            tools.concat(inline.split(","))
          end
          next
        end
        next unless collecting

        if line =~ /\A\s*-\s*(.+)$/
          tools << Regexp.last_match(1)
        elsif line.strip.empty?
          next
        else
          collecting = false
        end
      end

      tools.map { |tool| tool.to_s.strip.gsub(/\A["']|["']\z/, "") }
           .reject(&:empty?).uniq
    end

    class Generator < Jekyll::Generator
      safe true
      priority :low

      def generate(site)
        collection = site.collections["skills"]
        return unless collection

        collection.docs.each do |doc|
          result = SkillRisk.scan(doc)
          doc.data["risk"] = result
          doc.data["risk_grade"] = result["grade"]
        end
      end
    end
  end
end
