# frozen_string_literal: true

# A risk grade for every skill, computed when the site is built.
#
# The rules live in _data/risk_rules.json, one shared source for this plugin,
# the Lab validator (assets/js/lab.js, validateSkill) and the detail-page scan
# (assets/js/enhancements.js, scanSecurity). The browser reads the same rules
# through /assets/js/risk-rules.js, generated from that file. Both browser
# checks run only after someone pastes or opens a file, which is too late to
# help a reader choosing between two cards. This generator runs the shared rule
# set over every skill document at build time and writes the grade onto the
# document, so a card, the directory filter and the skill page all read the
# same verdict.
#
# The scan covers the text the build actually has: the inline skill_file when
# the entry ships one, otherwise the entry's own summary. The grade says which,
# because a summary can never be as conclusive as the instructions themselves.

require "json"

module YoPrompts
  module SkillRisk
    # One shared source for the build, the Lab validator and the detail-page
    # scan. The level is what the finding costs the reader: high means the skill
    # asks for privilege, deletion or secrets; medium means outbound or
    # generated code; low is reported but does not move the grade on its own.
    RULES_PATH = File.expand_path("../_data/risk_rules.json", __dir__)
    RULES = JSON.parse(File.read(RULES_PATH)).map do |rule|
      flags = rule["flags"].to_s.include?("i") ? Regexp::IGNORECASE : 0
      rule.merge("regexp" => Regexp.new(rule["pattern"], flags)).freeze
    end.freeze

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
        next unless rule["regexp"].match?(text)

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
