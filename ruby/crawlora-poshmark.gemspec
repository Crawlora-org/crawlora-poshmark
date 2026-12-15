require_relative "lib/crawlora/poshmark/version"

Gem::Specification.new do |spec|
  spec.name = "crawlora-poshmark"
  spec.version = Crawlora::Poshmark::VERSION
  spec.summary = "Poshmark API client for Crawlora (8 endpoints)"
  spec.description = "Ruby client for Crawlora's hosted Poshmark API. Access fashion listing search, listing details, categories, and public closets. Requires a Crawlora API key."
  spec.authors = ["Crawlora"]
  spec.license = "MIT"
  spec.required_ruby_version = ">= 2.6"
  spec.files = Dir["lib/**/*.rb", "README.md", "CHANGELOG.md", "LICENSE"]
  spec.require_paths = ["lib"]
  spec.homepage = "https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=poshmark-ruby-homepage"
  spec.metadata = { "source_code_uri" => "https://github.com/Crawlora-org/crawlora-poshmark", "documentation_uri" => "https://github.com/Crawlora-org/crawlora-poshmark/blob/main/ruby/README.md", "rubygems_mfa_required" => "true" }

end
