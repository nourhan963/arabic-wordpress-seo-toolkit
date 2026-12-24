
# Arabic WordPress SEO Toolkit

An open-source, read-only SEO auditing toolkit designed for Arabic WordPress websites, SEO specialists, developers, and content managers.

## Project Overview

This project aims to simplify technical SEO auditing for Arabic websites and provide accessible tools for identifying common on-page SEO issues without modifying website content or WordPress settings.

## Current Features

- HTTP status code inspection.
- SEO title extraction and length checking.
- Meta description validation.
- Canonical URL detection.
- H1-H6 heading extraction.
- Missing and empty image ALT detection.
- Long image ALT text detection.
- HTML language attribute inspection.
- JSON reports with Arabic text support.

## Requirements

- Python 3
- Internet connection
- No external Python packages required.

## Usage

Run the following command:

```bash
python seo_audit.py https://example.com/
```

The tool retrieves the public HTML of the requested page and generates a JSON SEO audit report.

## Security and Privacy

The toolkit operates in read-only mode.

- No WordPress authentication required.
- No database access.
- No website content modification.
- No plugin or theme modification.
- No API credentials required.

## Development Roadmap

Planned features include:

- Internal linking analysis.
- Broken link detection.
- Structured data and schema validation.
- Duplicate metadata detection.
- Arabic content quality analysis.
- Sitemap auditing.
- Website-wide SEO reports.
- CSV report export.
- Automated tests.

## Project Status

Early-stage development.

The initial SEO auditing script is available but has not yet been fully tested. Additional features are planned and are not currently implemented.

## Limitations

The current version analyses one page at a time.
It does not execute JavaScript or access private content.
Metadata and ALT length thresholds are editorial guidelines, not mandatory search engine requirements.

## Contributing

Contributions, bug reports, documentation improvements, and feature suggestions are welcome through GitHub Issues and Pull Requests.

## License

This project is released under the MIT License.
