# frozen_string_literal: true

# Topic hub pages for the tags the four collections already carry.
#
# A tag used to be either plain text or a link to a client-side filter on a
# single index page, so "research" on a skill could never lead to the prompts or
# the MCP servers filed under the same word. One generated page per shared tag
# turns that word into a destination that lists every collection at once.
#
# The pages are generated rather than committed: they are a projection of front
# matter, and a few hundred hand-written files would drift the first time an
# entry was retagged. This generator is :highest priority so jekyll-sitemap
# (:lowest) sees the pages and lists them in sitemap.xml.

module YoPrompts
  module Tags
    # A tag used once is a label, not a shared topic worth a page of its own.
    MIN_ENTRIES = 2

    # Related topics shown at the foot of a hub.
    RELATED_LIMIT = 8

    # Order here is the order a hub renders its sections in.
    COLLECTIONS = %w[prompts skills mcp_servers agent_files].freeze

    # Entries per collection for one hub, in COLLECTIONS order.
    def self.counts_for(hub)
      COLLECTIONS.each_with_object({}) do |label, counts|
        counts[label] = hub[:docs][label].size
      end
    end

    class Generator < Jekyll::Generator
      safe true
      priority :highest

      def generate(site)
        groups = collect(site)
        hubs = build_hubs(groups)

        # Consumed by _includes/tag-link.html, which links a tag only when its
        # hub actually exists. A tag under MIN_ENTRIES stays plain text rather
        # than becoming a link to a page that was never generated.
        site.data["tag_index"] = hubs.map { |hub| index_entry(hub) }

        related = related_topics(site, hubs)
        hubs.each do |hub|
          site.pages << HubPage.new(site, hub, related[hub[:slug]] || [])
        end
      end

      private

      def collect(site)
        groups = {}

        COLLECTIONS.each do |label|
          collection = site.collections[label]
          next unless collection

          collection.docs.each do |doc|
            tags_for(doc).each do |raw|
              slug = Jekyll::Utils.slugify(raw)
              next if slug.nil? || slug.empty?

              group = groups[slug] ||= { :slug => slug, :names => Hash.new(0), :docs => {} }
              group[:names][raw] += 1
              (group[:docs][label] ||= {})[doc.url] = doc
            end
          end
        end

        groups
      end

      # `tags` is a list in every entry, but a comma-separated string in a new
      # one would still be read usefully here rather than silently ignored.
      def tags_for(doc)
        Array(doc.data["tags"])
          .flat_map { |value| value.to_s.split(",") }
          .map(&:strip)
          .reject(&:empty?)
          .uniq
      end

      def build_hubs(groups)
        groups.values.map do |group|
          next if group[:docs].values.map(&:size).inject(0, :+) < MIN_ENTRIES

          # Spelling varies between entries ("next.js" and "next js" slugify the
          # same). The most common spelling wins, alphabetically first on a tie.
          name = group[:names].min_by { |raw, seen| [-seen, raw] }.first
          hub = { :slug => group[:slug], :name => name, :docs => {} }

          COLLECTIONS.each do |label|
            docs = (group[:docs][label] || {}).values
            hub[:docs][label] = docs.sort_by { |doc| doc.data["title"].to_s.downcase }
          end

          hub
        end.compact.sort_by { |hub| [hub[:name].downcase, hub[:slug]] }
      end

      def index_entry(hub)
        counts = Tags.counts_for(hub)

        {
          "name" => hub[:name],
          "slug" => hub[:slug],
          "url" => "/tags/#{hub[:slug]}/",
          "count" => counts.values.inject(0, :+),
          "prompts" => counts["prompts"],
          "skills" => counts["skills"],
          "mcp_servers" => counts["mcp_servers"],
          "agent_files" => counts["agent_files"]
        }
      end

      # Tags that keep company: a topic appears next to another one whenever
      # both are on the same entry, so hubs offer the neighbours a reader is
      # most likely to want next.
      def related_topics(site, hubs)
        names = hubs.each_with_object({}) { |hub, map| map[hub[:slug]] = hub[:name] }
        pairs = Hash.new { |hash, key| hash[key] = Hash.new(0) }

        COLLECTIONS.each do |label|
          collection = site.collections[label]
          next unless collection

          collection.docs.each do |doc|
            slugs = tags_for(doc).map { |raw| Jekyll::Utils.slugify(raw) }
            slugs.select! { |slug| names.key?(slug) }
            slugs.uniq.combination(2) do |left, right|
              pairs[left][right] += 1
              pairs[right][left] += 1
            end
          end
        end

        pairs.each_with_object({}) do |(slug, counts), result|
          result[slug] = counts.sort_by { |other, shared| [-shared, names[other]] }
                              .first(RELATED_LIMIT)
                              .map do |other, shared|
            { "name" => names[other], "slug" => other,
              "url" => "/tags/#{other}/", "shared" => shared }
          end
        end
      end
    end

    class HubPage < Jekyll::Page
      def initialize(site, hub, related)
        super(site, site.source, File.join("tags", hub[:slug]), "index.html")

        counts = Tags.counts_for(hub)

        data.merge!(
          "layout" => "tag",
          "title" => "#{hub[:name]}: prompts, skills and MCP servers",
          "description" => description(hub[:name], counts),
          "seo" => { "type" => "CollectionPage" },
          "tag_name" => hub[:name],
          "tag_slug" => hub[:slug],
          "tag_count" => counts.values.inject(0, :+),
          "tag_prompts" => hub[:docs]["prompts"],
          "tag_skills" => hub[:docs]["skills"],
          "tag_servers" => hub[:docs]["mcp_servers"],
          "tag_agent_files" => hub[:docs]["agent_files"],
          "tag_related" => related
        )
      end

      # There is no file on disk. Page#initialize reads tags/<slug>/index.html
      # after calling this, so both the front matter hash and the body have to
      # exist before the parent sets up its default_proc.
      def read_yaml(*)
        self.data = {}
        self.content = ""
      end

      private

      def description(name, counts)
        parts = []
        parts << plural(counts["prompts"], "prompt", "prompts")
        parts << plural(counts["skills"], "AI agent skill", "AI agent skills")
        parts << plural(counts["mcp_servers"], "MCP server", "MCP servers")
        parts << plural(counts["agent_files"], "agent instruction file",
                        "agent instruction files")
        %(Everything on YoPrompts tagged "#{name}": #{parts.join(', ')}.)
      end

      def plural(count, singular, plural)
        "#{count} #{count == 1 ? singular : plural}"
      end
    end
  end
end
